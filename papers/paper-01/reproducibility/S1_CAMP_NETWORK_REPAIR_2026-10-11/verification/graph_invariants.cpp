#ifndef MODEL_SOURCE
#error "Compile with MODEL_SOURCE defined as a quoted model .cpp path"
#endif
#define main archived_simulation_main
#include MODEL_SOURCE
#undef main

#include <functional>
#include <sstream>
#include <stdexcept>

namespace invariant_test {
constexpr double abs_tol = 2e-9;
constexpr double rel_tol = 2e-11;
struct Failure : std::runtime_error { using std::runtime_error::runtime_error; };
struct Suite {
    int cases = 0, failures = 0;
    std::uint64_t checks = 0, mutations = 0;
    double max_near_error = 0, max_degree_error = 0;
    std::vector<std::string> errors;
    void equal(double actual, double expected, const std::string& where) {
        ++checks;
        if (!std::isfinite(actual) || !std::isfinite(expected) ||
            std::abs(actual-expected) > abs_tol + rel_tol*std::abs(expected)) {
            std::ostringstream out; out << std::setprecision(17) << where
                << ": actual=" << actual << " expected=" << expected;
            throw Failure(out.str());
        }
    }
    void truth(bool condition, const std::string& where) {
        ++checks; if (!condition) throw Failure(where);
    }
    void check(const Pop& x, const std::string& stage) {
        // Reconstruct geometry from occupancy alone. Do not reuse near,
        // totaldeg, degree(), census(), g(), or Nc() in expected calculations.
        std::vector<double> direct(x.n,0.0);
        double count_population=0.0, sum_degree=0.0;
        int count_sites=0;
        for (int i=0; i<x.n; ++i) {
            const int ix=i%x.p.W, iy=i/x.p.W;
            for (const auto& off:x.L->contact) {
                const int jx=ix+off.dx, jy=iy+off.dy;
                if (jx>=0 && jx<x.p.W && jy>=0 && jy<x.p.H) {
                    const int j=jy*x.p.W+jx;
                    if (x.occ[j]) direct[i]+=off.w;
                }
            }
            max_near_error=std::max(max_near_error,std::abs(x.near[i]-direct[i]));
            equal(x.near[i],direct[i],stage+": near["+std::to_string(i)+"]");
            if (x.occ[i]) { ++count_sites; count_population+=x.N[i]; sum_degree+=direct[i]; }
            else { equal(x.N[i],0.0,stage+": unoccupied population"); truth(x.pos[i]==-1,stage+": vacant position"); }
        }
        max_degree_error=std::max(max_degree_error,std::abs(x.totaldeg-sum_degree));
        equal(x.totaldeg,sum_degree,stage+": totaldeg");
        equal(x.census(),count_population,stage+": census");
        truth(x.list.size()==static_cast<std::size_t>(count_sites),stage+": occupied count");
        std::vector<int> seen(x.n,0);
        for (std::size_t k=0; k<x.list.size(); ++k) {
            int i=x.list[k]; truth(i>=0 && i<x.n,stage+": list bounds");
            truth(!seen[i]++,stage+": list duplicate");
            truth(x.occ[i],stage+": list occupancy");
            truth(x.pos[i]==static_cast<int>(k),stage+": inverse list position");
        }
        const double expected_degree=count_sites ? sum_degree/count_sites : 0;
        const double expected_g=1-std::exp(-std::max(0.0,expected_degree));
        const double expected_nc=std::min(count_population,x.p.target_camp+
            std::max(0.0,count_population-x.p.target_camp)*expected_g);
        equal(x.degree(),expected_degree,stage+": mean degree");
        equal(x.g(),expected_g,stage+": g");
        equal(x.Nc(),expected_nc,stage+": Nc");
    }
    P params(int width,int height) {
        P p; p.W=width; p.H=height; p.initial_camps=0;
        p.cell_km=1.0; p.land_area=width*height;
        p.contact_R=1.6; p.settle_R=2.1; p.decay_L=2.7;
        p.game_total=0.4*width*height*p.primeH();
        return p;
    }
    void run(const std::string& name,int width,int height,const std::function<void(Pop&)>& body) {
        ++cases;
        try {
            const P p=params(width,height); Land land(p,345671); Pop x(land,p,true);
            check(x,name+": initial"); body(x); check(x,name+": final");
            std::cout << "PASS " << name << "\n";
        } catch (const Failure& e) {
            ++failures; errors.push_back(name+": "+e.what());
            std::cout << "FAIL " << name << ": " << e.what() << "\n";
        }
    }
    void add(Pop& x,int i,double people,const std::string& stage) {
        x.add(i,people); ++mutations; check(x,stage);
    }
    void remove(Pop& x,int i,const std::string& stage) {
        x.remove(i); ++mutations; check(x,stage);
    }
    void execute() {
        run("two_camp_remove_reoccupy",2,1,[&](Pop& x){
            add(x,0,19,"add A"); add(x,1,19,"add B");
            remove(x,0,"remove A; B remains"); add(x,0,19,"restore A");
            remove(x,1,"remove B after cycle"); remove(x,0,"remove last camp");
        });
        run("occupied_add_and_empty_remove",3,2,[&](Pop& x){
            remove(x,0,"remove absent camp"); add(x,0,4,"below target population");
            add(x,0,3,"add to occupied camp"); add(x,5,31,"disconnected boundary camp");
            remove(x,1,"remove absent neighboring site"); add(x,1,19,"bridge camp");
            remove(x,5,"remove boundary camp"); add(x,5,6,"reoccupy boundary camp");
        });
        run("corners_edges_diagonals",5,4,[&](Pop& x){
            const std::vector<int> order={0,4,15,19,1,3,5,9,10,14,16,18,6,8,11,13,7,12,2,17};
            for(int i:order) add(x,i,7+(i%23),"boundary fill "+std::to_string(i));
            for(int i:order) remove(x,i,"boundary clear "+std::to_string(i));
            for(auto it=order.rbegin();it!=order.rend();++it) add(x,*it,19,"reverse refill "+std::to_string(*it));
        });
        run("remove_adjacent_cluster",7,5,[&](Pop& x){
            for(int i=0;i<x.n;++i) add(x,i,19,"full grid "+std::to_string(i));
            for(int i:{8,9,10,15,16,17,22,23,24}) remove(x,i,"cluster removal "+std::to_string(i));
            for(int i:{24,16,8,23,17,9,22,15,10}) add(x,i,19,"cluster reoccupation "+std::to_string(i));
        });
        run("single_cell_and_low_census",1,1,[&](Pop& x){
            for(int k=0;k<100;++k){ add(x,0,1+(k%47),"single add"); add(x,0,2,"single topup"); remove(x,0,"single remove"); remove(x,0,"single no-op"); }
        });
        for(std::uint64_t seed:{17ULL,8719ULL,20261011ULL}) {
            run("randomized_"+std::to_string(seed),9,7,[&,seed](Pop& x){
                std::mt19937_64 rng(seed);
                for(int step=0;step<5000;++step){
                    int i=rng()%x.n;
                    if(rng()%100<53) add(x,i,1+(rng()%39),"random add "+std::to_string(step));
                    else remove(x,i,"random remove "+std::to_string(step));
                    if(step%251==250){
                        std::vector<int> order=x.list; std::shuffle(order.begin(),order.end(),rng);
                        for(int j:order) remove(x,j,"random clear "+std::to_string(step));
                    }
                }
            });
        }
        std::cout<<std::setprecision(17)<<"SUMMARY cases="<<cases<<" failures="<<failures
                 <<" checks="<<checks<<" mutations="<<mutations
                 <<" max_near_error="<<max_near_error<<" max_degree_error="<<max_degree_error<<"\n";
    }
};
} // namespace invariant_test
int main(){ invariant_test::Suite suite; suite.execute(); return suite.failures?1:0; }
