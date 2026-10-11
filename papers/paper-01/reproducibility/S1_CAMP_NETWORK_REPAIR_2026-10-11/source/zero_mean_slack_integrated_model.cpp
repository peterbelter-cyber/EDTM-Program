#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <numeric>
#include <random>
#include <string>
#include <unordered_set>
#include <vector>

struct P {
    int W=224,H=224,horizon=12000,dt=20,gen_years=25;
    int initial_camps=1052;
    double camp0=19.0,target_camp=19.0,founders=19.0,min_camp=6.0;
    double n_slack=0.0,cost_ratio=20.0/19.0;
    bool no_penalty=false;
    bool stochastic_slack=false;
    double slack_low=-0.025,slack_high=0.025;
    int slack_regime_generations=40; // 1,000 years
    bool technology_switching_buffer=true;
    double game_total=1e6,fish_total=2e5,small_total=2.5e5,plant_total=1.5e5;
    double initial_density=3.0/10000.0,land_area=0,cell_km=0;
    double contact_R=50.0,decay_L=35.0,settle_R=100.0;
    double fert_elast=0.0035,ordinary_attrition=2e-5,rmax=0.004,rmin=-0.03;
    double fission_rate=0.00075;
    int candidate_samples=10,max_fissions=80;
    double w_productivity=1.0,w_bridge=0.10,w_distance=0.08;
    double mu=1e-4;
    std::array<double,3> success={3e-5,1.8e-5,1e-5};
    double scaffold=1.5;
    std::array<double,3> support={40000,120000,250000};
    std::array<double,3> retain={40000,100000,200000};
    std::array<double,3> diffuse={0.010,0.008,0.006};
    std::array<double,3> attrit={0.0030,0.0025,0.0020};
    double seed_coverage=0.03;
    double syn_fish_store=0.08,syn_proj_store=0.05,syn_all=0.05;
    bool technology_unlocks_resources=true;
    double storage_buffer=0.40;
    double deer_p=1.0/2000.0,winter_p=1.0/800.0,flood_p=1.0/3000.0,fire_p=1.0/1500.0;
    int deer_min=10,deer_max=30,winter_min=1,winter_max=3,flood_r=3,fire_r=1;
    double deer_loss_min=0.40,deer_loss_max=0.70,winter_loss_min=0.20,winter_loss_max=0.45;
    std::array<double,3> people_per_chain={12000,25000,40000};
    double chain_loss_multiplier=1.2;
    // Explicit specialist reproduction parameters from uploaded package.
    std::array<int,3> training_steps={2,3,4}; // 10, 15, 20 years in 5-year steps
    std::array<double,3> graduation={0.88,0.82,0.76};
    std::array<double,3> teacher_capacity={1.0,0.8,0.6};
    std::array<double,3> dropout_supported={0.03,0.04,0.05};
    std::array<double,3> dropout_no_teacher={0.45,0.55,0.65};
    std::array<double,3> people_per_target_master={5000,12000,25000};
    std::array<double,10> master_survival={0.975,0.970,0.960,0.945,0.925,0.890,0.820,0.700,0.520,0.180};
    double mu_5y=2e-5;
    std::array<double,3> explicit_success={4.5e-5,2.8e-5,1.8e-5};
    double seed_master_fraction=0.80;
    double specialist_clustering_multiplier=2.0;
    bool explicit_specialists=true,population_buffering=true,rediscovery=true,localized_specialist_loss=true;
    bool structural_discontinuity=true,population_scaled_mu=true;
    int specialist_substeps=100; // 500-year macro step / 5 years
    double structural_p=1.0/1000.0; // mean 25,000 years
    double structural_fraction_min=0.02,structural_fraction_max=0.08;

    P(){land_area=initial_camps/initial_density;cell_km=std::sqrt(land_area/(W*H));}
    double primeH()const{return 20.0/(1.0-n_slack);} // total land capacity stays fixed
    double primeN()const{return no_penalty?primeH():primeH()/cost_ratio;}
    double slackH()const{return 1.0-camp0/primeH();}
};
struct Off{int dx,dy;double w,d;};

struct Land{
    P p;int n;
    std::vector<double> game,fish,small,plant;
    std::vector<int> initial,prime;
    std::vector<Off> contact,settle;
    Land(const P&pp,uint64_t seed):p(pp),n(p.W*p.H),game(n),fish(n),small(n),plant(n){std::mt19937_64 r(seed);offsets();resources(r);}
    int id(int x,int y)const{return y*p.W+x;} bool in(int x,int y)const{return x>=0&&x<p.W&&y>=0&&y<p.H;}
    void offsets(){
        int rc=(int)std::ceil(p.contact_R/p.cell_km);double raw=0;
        for(int dy=-rc;dy<=rc;++dy)for(int dx=-rc;dx<=rc;++dx){if(dx==0&&dy==0)continue;double d=std::sqrt(double(dx*dx+dy*dy))*p.cell_km;if(d<=p.contact_R){double w=std::exp(-d/p.decay_L);contact.push_back({dx,dy,w,d});raw+=w;}}
        double scale=(M_PI*p.contact_R*p.contact_R)/(p.cell_km*p.cell_km*raw);for(auto&o:contact)o.w*=scale;
        int rs=(int)std::ceil(p.settle_R/p.cell_km);for(int dy=-rs;dy<=rs;++dy)for(int dx=-rs;dx<=rs;++dx){if(dx==0&&dy==0)continue;double d=std::sqrt(double(dx*dx+dy*dy))*p.cell_km;if(d<=p.settle_R)settle.push_back({dx,dy,0,d});}
    }
    static void scale(std::vector<double>&a,double target){double s=std::accumulate(a.begin(),a.end(),0.0);double k=target/std::max(1e-12,s);for(double&v:a)v*=k;}
    static void bounded_nonprime(std::vector<double>&a,double target,const std::vector<char>&isprime){
        std::vector<int> active;double remain=target;for(size_t i=0;i<a.size();++i){if(isprime[i]){a[i]=1;remain-=1;}else active.push_back((int)i);}const double cap=.999;
        while(!active.empty()){double raw=0;for(int i:active)raw+=a[i];double k=remain/std::max(1e-12,raw);std::vector<int> next;double used=0;bool clipped=false;for(int i:active){double v=a[i]*k;if(v>cap){a[i]=cap;used+=cap;clipped=true;}else next.push_back(i);}if(!clipped){for(int i:active)a[i]*=k;break;}remain-=used;active.swap(next);}
    }
    void resources(std::mt19937_64&r){
        std::uniform_real_distribution<double>u(0,1);for(int i=0;i<n;++i){double z=u(r);game[i]=(z<.12? .88+.11*u(r):.22+.50*std::pow(u(r),.65));}
        std::vector<int>ord(n);std::iota(ord.begin(),ord.end(),0);std::partial_sort(ord.begin(),ord.begin()+p.initial_camps,ord.end(),[&](int a,int b){return game[a]>game[b];});prime.assign(ord.begin(),ord.begin()+p.initial_camps);std::vector<char>ip(n,0);for(int i:prime){ip[i]=1;game[i]=1;}
        bounded_nonprime(game,p.game_total/p.primeH(),ip);initial=prime;std::shuffle(initial.begin(),initial.end(),r);
        for(int y=0;y<p.H;++y)for(int x=0;x<p.W;++x){int i=id(x,y);double d1=std::abs(x-(35+int(.15*y))),d2=std::abs(x-(112+int(.08*y))),d3=std::abs(x-(195-int(.12*y)));double d=std::min({d1,d2,d3});fish[i]=std::exp(-d/4.5)*(.7+.6*u(r));small[i]=(.25+.75*(1-std::min(1.0,game[i])))*(.7+.6*u(r));plant[i]=(.35+.65*u(r))*(1.2+.3*std::sin((x+y)*.07)*std::sin((x-y)*.05));}
        scale(fish,p.fish_total/p.primeH());scale(small,p.small_total/p.primeH());scale(plant,p.plant_total/p.primeH());
    }
};
struct Env{int deer=0,winter=0;double dl=0,wl=0,deer_exp=0,winter_exp=0;int de=0,we=0,fl=0,fi=0;double slack_N=0.0;int slack_remaining=0;double slack_weighted_sum=0.0;int slack_generations=0;int slack_negative_generations=0;double slack_min=1e9,slack_max=-1e9;};

struct Specialty{
    P p;int k=0;std::array<int,10> masters_age={0,0,0,0,0,0,0,0,0,0};std::array<int,4> apps={0,0,0,0};
    int chains=0,support_gen=-1,invent_gen=-1,losses=0,attritional_losses=0,structural_losses=0,rediscoveries=0;
    bool ever=false,absorbing=false;uint64_t search_quanta=0;
    Specialty(){} Specialty(const P&pp,int kk):p(pp),k(kk){}
    int masters()const{return std::accumulate(masters_age.begin(),masters_age.end(),0);}int apprentices()const{return std::accumulate(apps.begin(),apps.begin()+p.training_steps[k],0);}bool present()const{return masters()+apprentices()>0;}
    int target(double nc)const{return std::max(1,(int)std::ceil(nc/p.people_per_target_master[k]));}int target_chains(double nc)const{return p.population_buffering?std::max(1,(int)std::ceil(nc/p.people_per_chain[k])):1;}
    double coverage(double nc)const{return present()?std::min(1.0,double(masters())/target(nc)):0.0;}
    void clear_loss(bool structural){masters_age.fill(0);apps.fill(0);chains=0;losses++;if(structural)structural_losses++;else attritional_losses++;if(!p.rediscovery)absorbing=true;}
    void initialize(double nc,std::mt19937_64&r,int gen){int slots=target(nc),m=std::max(1,(int)std::round(p.seed_master_fraction*slots));m=std::min(m,slots);int a=slots-m;masters_age.fill(0);apps.fill(0);chains=std::min(slots,target_chains(nc));std::array<double,10>w{};w[0]=1;for(int i=1;i<10;i++)w[i]=w[i-1]*p.master_survival[i-1];std::discrete_distribution<int>ad(w.begin(),w.end());for(int i=0;i<m;i++)masters_age[ad(r)]++;std::uniform_int_distribution<int>sd(0,p.training_steps[k]-1);for(int i=0;i<a;i++)apps[sd(r)]++;if(ever)rediscoveries++;ever=true;absorbing=false;if(invent_gen<0)invent_gen=gen;}
    void search(double nc,bool ok,int prior,std::mt19937_64&r,int gen){if(present()||!ok||absorbing)return;double sn=p.population_scaled_mu?nc:20000.0;std::poisson_distribution<int>qd(std::max(0.0,p.mu_5y*sn));int q=qd(r);search_quanta+=q;double ps=std::min(1.0,p.explicit_success[k]*(1+p.scaffold*prior));std::binomial_distribution<int>sd(q,ps);if(q>0&&sd(r)>0)initialize(nc,r,gen);}
    void age(std::mt19937_64&r){std::array<int,10>next={0,0,0,0,0,0,0,0,0,0};for(int i=0;i<10;i++){std::binomial_distribution<int>d(masters_age[i],p.master_survival[i]);int s=d(r);next[std::min(i+1,9)]+=s;}masters_age=next;}
    void train(bool replacement,std::mt19937_64&r){int m=masters(),a=apprentices(),stages=p.training_steps[k];if(a<=0)return;double capx=m*p.teacher_capacity[k];int cap=(int)std::floor(capx);std::bernoulli_distribution fd(capx-cap);if(fd(r))cap++;cap=std::min(cap,a);double supervised=a?double(cap)/a:0;std::array<int,4>next={0,0,0,0};int grads=0;for(int s=0;s<stages;s++){int n=apps[s];std::binomial_distribution<int>supd(n,supervised);int sup=supd(r),uns=n-sup;double pd=replacement?p.dropout_supported[k]:p.dropout_no_teacher[k];std::binomial_distribution<int>ss(sup,1-pd),us(uns,1-p.dropout_no_teacher[k]);int sv=ss(r),uv=us(r);next[s]+=uv;if(s+1<stages)next[s+1]+=sv;else{std::binomial_distribution<int>gd(sv,p.graduation[k]);grads+=gd(r);}}apps=next;masters_age[0]+=grads;}
    void recruit(bool replacement,double nc,std::mt19937_64&r){if(!replacement||masters()<=0)return;int vacancies=std::max(0,target(nc)-masters()-apprentices());if(vacancies<=0)return;double capx=masters()*p.teacher_capacity[k]-apprentices();if(capx<=0)return;int opportunities=std::min(vacancies,(int)std::ceil(capx));if(opportunities<=0)return;apps[0]+=opportunities;chains=std::max(chains,std::min(target(nc),target_chains(nc)));}
    void step5(double nc,bool supportable,bool replacement,int prior,std::mt19937_64&r,int gen){if(supportable&&support_gen<0)support_gen=gen;search(nc,supportable,prior,r,gen);if(!present())return;age(r);train(replacement,r);recruit(replacement,nc,r);if(!present())clear_loss(false);else chains=std::max(1,std::min(target(nc),target_chains(nc)));}
    void structural(double frac,std::mt19937_64&r){if(!present()||frac<=0)return;if(p.localized_specialist_loss){double kp=std::min(1.0,frac*p.specialist_clustering_multiplier);std::binomial_distribution<int>d(std::max(1,chains),1-kp);int surv=d(r);if(surv<=0){clear_loss(true);return;}double f=double(surv)/std::max(1,chains);for(int&i:masters_age)i=(int)std::round(i*f);for(int&i:apps)i=(int)std::round(i*f);chains=surv;if(!present())clear_loss(true);}else{for(int&i:masters_age){std::binomial_distribution<int>d(i,1-frac);i=d(r);}for(int&i:apps){std::binomial_distribution<int>d(i,1-frac);i=d(r);}if(!present())clear_loss(true);}}
};

struct Pop{
    const Land*L;P p;bool Hline;int n;
    std::vector<double>N,near;std::vector<char>occ;std::vector<int>list,pos;double totaldeg=0;
    std::array<double,3>tech={0,0,0};std::array<Specialty,3>spec;int million=-1;
    Pop(const Land&l,const P&pp,bool h):L(&l),p(pp),Hline(h),n(l.n),N(n,0),near(n,0),occ(n,0),pos(n,-1){for(int k=0;k<3;k++)spec[k]=Specialty(p,k);for(int i:l.initial)add(i,p.camp0);}
    int x(int i)const{return i%p.W;}int y(int i)const{return i/p.W;}
    void add(int i,double people){if(occ[i]){N[i]+=people;return;}double d=near[i];for(auto&o:L->contact){int xx=x(i)+o.dx,yy=y(i)+o.dy;if(L->in(xx,yy))near[L->id(xx,yy)]+=o.w;}totaldeg+=2*d;occ[i]=1;N[i]=people;pos[i]=list.size();list.push_back(i);}
    void remove(int i){if(!occ[i])return;double d=near[i];for(auto&o:L->contact){int xx=x(i)+o.dx,yy=y(i)+o.dy;if(L->in(xx,yy)){int j=L->id(xx,yy);near[j]-=o.w;if(near[j]<0&&near[j]>-1e-10)near[j]=0;}}totaldeg-=2*d;int k=pos[i],last=list.back();list[k]=last;pos[last]=k;list.pop_back();pos[i]=-1;occ[i]=0;N[i]=0;/* Keep contributions of surviving neighbors at this vacant cell. */if(totaldeg<0&&totaldeg>-1e-8)totaldeg=0;}
    double census()const{double s=0;for(int i:list)s+=N[i];return s;}double degree()const{return list.empty()?0:totaldeg/list.size();}double g()const{return 1-std::exp(-std::max(0.0,degree()));}double Nc()const{double z=census();return std::min(z,p.target_camp+std::max(0.0,z-p.target_camp)*g());}
    double rho()const{double fs=std::min(tech[0],tech[2]),ps=std::min(tech[1],tech[2]),a=std::min({tech[0],tech[1],tech[2]});return 1+p.syn_fish_store*fs+p.syn_proj_store*ps+p.syn_all*a;}
    bool prereq(int k)const{return k==0||(k==1?tech[0]>=.40:(tech[0]>=.50&&tech[1]>=.40));}
    double cap(int i,const Env&e)const{
        double lg=1,fi=1,sm=1,pl=1;
        if(e.deer_exp>0){double loss=e.dl*e.deer_exp;lg*=1-loss;sm*=1-.25*loss;}
        if(e.winter_exp>0){double loss=e.wl*e.winter_exp;lg*=1-loss;sm*=1-.70*loss;pl*=1-loss;fi*=1-.25*loss;}
        if(tech[2]>0){double b=p.storage_buffer*tech[2];lg+=b*(1-lg);fi+=b*(1-fi);sm+=b*(1-sm);pl+=b*(1-pl);}
        double slack_factor=1.0/std::max(0.50,1.0-e.slack_N);
        double game_component=L->game[i]*lg*slack_factor;
        double fish_component=p.technology_unlocks_resources?tech[0]*L->fish[i]*fi:0.0;
        double small_component=p.technology_unlocks_resources?tech[1]*L->small[i]*sm:0.0;
        double plant_component=p.technology_unlocks_resources?tech[2]*L->plant[i]*pl:0.0;
        if(p.stochastic_slack && !p.technology_switching_buffer){double common_down=std::min(1.0,slack_factor);fish_component*=common_down;small_component*=common_down;plant_component*=common_down;}
        else if(p.stochastic_slack && p.technology_switching_buffer && e.slack_N<0 && tech[2]>0){double normal_game=L->game[i]*lg;double b=p.storage_buffer*tech[2];game_component+=b*std::max(0.0,normal_game-game_component);}
        double c=p.primeH()*(game_component+fish_component+small_component+plant_component)*rho();
        if(!Hline&&!p.no_penalty)c/=p.cost_ratio;return c;
    }
    void specialists(std::mt19937_64&r,int gen){for(int sub=0;sub<p.specialist_substeps;sub++){double nc=Nc();for(int k=0;k<3;k++)tech[k]=spec[k].coverage(nc);for(int k=0;k<3;k++){bool pre=prereq(k),sup=nc>=p.support[k]&&pre,rep=nc>=p.retain[k]&&pre;int prior=(tech[0]>=.4)+(tech[1]>=.4);spec[k].step5(nc,sup,rep,prior,r,gen);tech[k]=spec[k].coverage(nc);}}}
    void demography(const Env&e){std::vector<int>dead;for(int i:list){double k=cap(i,e),n0=N[i],margin=k/std::max(1e-9,n0)-1;double r=p.fert_elast*margin-p.ordinary_attrition;if(n0>k)r+=p.fert_elast*(k/n0-1);r=std::clamp(r,p.rmin,p.rmax);N[i]=n0*std::exp(r*p.dt);if(N[i]<p.min_camp)dead.push_back(i);}for(int i:dead)remove(i);}
    double excess()const{double s=0;for(int i:list)s+=std::max(0.0,N[i]-p.target_camp);return s;}
    bool withdraw(double need){for(int i:list){double e=std::max(0.0,N[i]-p.target_camp),t=std::min(e,need);N[i]-=t;need-=t;if(need<1e-8)return true;}return false;}
    int candidate(std::mt19937_64&r,const Env&e,const std::unordered_set<int>&res){if(list.empty())return-1;std::uniform_int_distribution<int>sd(0,list.size()-1),od(0,L->settle.size()-1);int best=-1;double bs=-1e300;for(int z=0;z<p.candidate_samples;++z){int src=list[sd(r)];auto&o=L->settle[od(r)];int xx=x(src)+o.dx,yy=y(src)+o.dy;if(!L->in(xx,yy))continue;int i=L->id(xx,yy);if(occ[i]||res.count(i))continue;double score=p.w_productivity*cap(i,e)+p.w_bridge*near[i]-p.w_distance*o.d;if(score>bs){bs=score;best=i;}}return best;}
    void fission(std::mt19937_64&r,const Env&e){int maxf=(int)std::floor(excess()/p.founders);if(maxf<=0||list.size()>=(size_t)n)return;double mean=p.fission_rate*list.size()*p.dt;std::poisson_distribution<int>fd(mean);int want=std::min({maxf,fd(r),p.max_fissions,n-(int)list.size()});if(want<=0)return;std::vector<int>sel;std::unordered_set<int>res;for(int z=0;z<want;++z){int i=candidate(r,e,res);if(i<0)break;if(cap(i,e)<p.min_camp)continue;sel.push_back(i);res.insert(i);}if(sel.empty()||!withdraw(p.founders*sel.size()))return;for(int i:sel)add(i,p.founders);}
};

struct Run{P p;Land land;Pop A,B;Env e;std::mt19937_64 re,ra,rb;Run(P pp,uint64_t seed):p(pp),land(p,seed+11),A(land,p,true),B(land,p,false),re(seed+1),ra(seed+2),rb(seed+2){}
    double kill(Pop&x,int cx,int cy,int rr){std::vector<int>v;for(int i:x.list){int dx=x.x(i)-cx,dy=x.y(i)-cy;if(dx*dx+dy*dy<=rr*rr)v.push_back(i);}double b=x.census();for(int i:v)x.remove(i);return b>0?(b-x.census())/b:0;}
    double kill_fraction(Pop&x,int cx,int cy,double target){struct D{double d;int i;};std::vector<D>v;v.reserve(x.list.size());for(int i:x.list){double dx=x.x(i)-cx,dy=x.y(i)-cy;v.push_back({dx*dx+dy*dy,i});}std::sort(v.begin(),v.end(),[](const D&a,const D&b){return a.d<b.d;});double before=x.census(),goal=target*before,removed=0;std::vector<int>dead;for(const auto&q:v){dead.push_back(q.i);removed+=x.N[q.i];if(removed>=goal)break;}for(int i:dead)x.remove(i);return before>0?(before-x.census())/before:0;}
    void chain(Pop&x,double f,std::mt19937_64&r){if(f<=0)return;for(int k=0;k<3;k++){x.spec[k].structural(f,r);x.tech[k]=x.spec[k].coverage(x.Nc());}}
    void events(){std::uniform_real_distribution<double>u(0,1);auto prob=[&](double q){return 1-std::pow(1-q,p.dt);};if(p.stochastic_slack){if(e.slack_remaining<=0){std::uniform_real_distribution<double>sd(p.slack_low,p.slack_high);e.slack_N=sd(re);e.slack_remaining=p.slack_regime_generations;}int used=std::min(p.dt,e.slack_remaining);e.slack_weighted_sum+=e.slack_N*used;e.slack_generations+=used;if(e.slack_N<0)e.slack_negative_generations+=used;e.slack_min=std::min(e.slack_min,e.slack_N);e.slack_max=std::max(e.slack_max,e.slack_N);e.slack_remaining-=used;}else{e.slack_N=0;e.slack_generations+=p.dt;e.slack_min=std::min(e.slack_min,0.0);e.slack_max=std::max(e.slack_max,0.0);}e.deer_exp=0;e.winter_exp=0;if(e.deer>0){int use=std::min(p.dt,e.deer);e.deer_exp=double(use)/p.dt;e.deer-=use;}else if(u(re)<prob(p.deer_p)){std::uniform_int_distribution<int>d(p.deer_min,p.deer_max),startd(0,p.dt-1);std::uniform_real_distribution<double>s(p.deer_loss_min,p.deer_loss_max);int dur=d(re),start=startd(re),use=std::min(dur,p.dt-start);e.deer_exp=double(use)/p.dt;e.deer=dur-use;e.dl=s(re);e.de++;}if(e.winter>0){int use=std::min(p.dt,e.winter);e.winter_exp=double(use)/p.dt;e.winter-=use;}else if(u(re)<prob(p.winter_p)){std::uniform_int_distribution<int>d(p.winter_min,p.winter_max),startd(0,p.dt-1);std::uniform_real_distribution<double>s(p.winter_loss_min,p.winter_loss_max);int dur=d(re),start=startd(re),use=std::min(dur,p.dt-start);e.winter_exp=double(use)/p.dt;e.winter=dur-use;e.wl=s(re);e.we++;}if(p.structural_discontinuity&&u(re)<prob(p.structural_p)){std::uniform_int_distribution<int>xd(0,p.W-1),yd(0,p.H-1);std::uniform_real_distribution<double>fd(p.structural_fraction_min,p.structural_fraction_max);int xx=xd(re),yy=yd(re);double target=fd(re),fa=kill_fraction(A,xx,yy,target),fb=kill_fraction(B,xx,yy,target);chain(A,fa,ra);chain(B,fb,rb);if(u(re)<.5)e.fl++;else e.fi++;}}
    void step(int gen){events();A.specialists(ra,gen);B.specialists(rb,gen);A.demography(e);B.demography(e);A.fission(ra,e);B.fission(rb,e);if(A.million<0&&A.census()>=1e6)A.million=gen;if(B.million<0&&B.census()>=1e6)B.million=gen;}
};

void head(std::ofstream&o){o<<"slack_N,slack_H,scenario,rep,H_final,N_final,ratio,H_camps,N_camps,H_g,N_g,H_Nc,N_Nc,H_cov0,N_cov0,H_cov1,N_cov1,H_cov2,N_cov2,H_masters0,N_masters0,H_masters1,N_masters1,H_masters2,N_masters2,H_apprentices0,N_apprentices0,H_apprentices1,N_apprentices1,H_apprentices2,N_apprentices2,H_chains0,N_chains0,H_chains1,N_chains1,H_chains2,N_chains2,H_support0,N_support0,H_invent0,N_invent0,H_loss0,N_loss0,H_attritloss0,N_attritloss0,H_structloss0,N_structloss0,H_rediscovery0,N_rediscovery0,H_million,N_million,deer,winter,flood,fire,mean_dynamic_slack_N,mean_dynamic_slack_H,fraction_negative_slack,minimum_dynamic_slack_N,maximum_dynamic_slack_N\n";}
void row(std::ofstream&o,const Run&r,double s,const std::string&name,int rep){double a=r.A.census(),b=r.B.census();o<<s<<','<<r.p.slackH()<<','<<name<<','<<rep<<','<<std::setprecision(12)<<a<<','<<b<<','<<a/std::max(1.0,b)<<','<<r.A.list.size()<<','<<r.B.list.size()<<','<<r.A.g()<<','<<r.B.g()<<','<<r.A.Nc()<<','<<r.B.Nc();for(int k=0;k<3;k++)o<<','<<r.A.tech[k]<<','<<r.B.tech[k];for(int k=0;k<3;k++)o<<','<<r.A.spec[k].masters()<<','<<r.B.spec[k].masters();for(int k=0;k<3;k++)o<<','<<r.A.spec[k].apprentices()<<','<<r.B.spec[k].apprentices();for(int k=0;k<3;k++)o<<','<<r.A.spec[k].chains<<','<<r.B.spec[k].chains;o<<','<<r.A.spec[0].support_gen<<','<<r.B.spec[0].support_gen<<','<<r.A.spec[0].invent_gen<<','<<r.B.spec[0].invent_gen<<','<<r.A.spec[0].losses<<','<<r.B.spec[0].losses<<','<<r.A.spec[0].attritional_losses<<','<<r.B.spec[0].attritional_losses<<','<<r.A.spec[0].structural_losses<<','<<r.B.spec[0].structural_losses<<','<<r.A.spec[0].rediscoveries<<','<<r.B.spec[0].rediscoveries;double ms=r.e.slack_generations?r.e.slack_weighted_sum/r.e.slack_generations:0;double mh=.05+.95*ms;double neg=r.e.slack_generations?double(r.e.slack_negative_generations)/r.e.slack_generations:0;o<<','<<r.A.million<<','<<r.B.million<<','<<r.e.de<<','<<r.e.we<<','<<r.e.fl<<','<<r.e.fi<<','<<ms<<','<<mh<<','<<neg<<','<<r.e.slack_min<<','<<r.e.slack_max<<'\n';}
int main(int argc,char**argv){if(argc<7)return 2;std::string root=argv[1],file=argv[2];double s=std::stod(argv[3]);int reps=std::stoi(argv[4]),start=std::stoi(argv[5]);bool nop=std::stoi(argv[6]);std::string scenario=argc>7?argv[7]:"static_zero";int regime=argc>8?std::stoi(argv[8]):40;double amp=argc>9?std::stod(argv[9]):.025;P p;p.n_slack=s;p.no_penalty=nop;p.slack_regime_generations=regime;p.slack_low=-amp;p.slack_high=amp;if(scenario.find("stochastic")!=std::string::npos||scenario=="trajectory_stochastic")p.stochastic_slack=true;if(scenario=="stochastic_no_switch")p.technology_switching_buffer=false;if(scenario=="no_resource_unlock"||scenario=="stochastic_no_resource")p.technology_unlocks_resources=false;if(scenario=="no_structural_discontinuity"||scenario=="stochastic_no_discontinuity")p.structural_discontinuity=false;bool tr=(scenario=="trajectory_static"||scenario=="trajectory_stochastic");std::ofstream o(root+"/raw/"+file);head(o);for(int z=0;z<reps;z++){int rep=start+z;Run r(p,8800007ULL+7919ULL*rep);std::ofstream t;if(tr){t.open(root+"/analysis/"+scenario+"_"+std::to_string(rep)+".csv");t<<"generation,years,H_population,N_population,H_camps,N_camps,H_g,N_g,H_Nc,N_Nc,H_fish,N_fish,H_projectile,N_projectile,H_storage,N_storage,slack_N,slack_H,deer_active,winter_active,structural_events\n";t<<0<<','<<0<<','<<r.A.census()<<','<<r.B.census()<<','<<r.A.list.size()<<','<<r.B.list.size()<<','<<r.A.g()<<','<<r.B.g()<<','<<r.A.Nc()<<','<<r.B.Nc()<<','<<0<<','<<0<<','<<0<<','<<0<<','<<0<<','<<0<<','<<0<<','<<.05<<','<<0<<','<<0<<','<<0<<'\n';}for(int gen=p.dt;gen<=p.horizon;gen+=p.dt){r.step(gen);if(tr)t<<gen<<','<<gen*p.gen_years<<','<<r.A.census()<<','<<r.B.census()<<','<<r.A.list.size()<<','<<r.B.list.size()<<','<<r.A.g()<<','<<r.B.g()<<','<<r.A.Nc()<<','<<r.B.Nc()<<','<<r.A.tech[0]<<','<<r.B.tech[0]<<','<<r.A.tech[1]<<','<<r.B.tech[1]<<','<<r.A.tech[2]<<','<<r.B.tech[2]<<','<<r.e.slack_N<<','<<(.05+.95*r.e.slack_N)<<','<<(r.e.deer>0)<<','<<(r.e.winter>0)<<','<<(r.e.fl+r.e.fi)<<'\n';}row(o,r,s,nop?"no_penalty":scenario,rep);}return 0;}
