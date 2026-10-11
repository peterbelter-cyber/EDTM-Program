# Response to Reviewer 1

*(Section, figure and table numbers refer to the revised manuscript, v2.91.)*

I thank the reviewer for the time and care given to a long manuscript. The report improved the paper, and I want to say at the outset how. Its three concerns are the questions a hypothesis paper of this kind
ought to be asked, and the literature it recommended did more than sharpen the discussion: it opened a line of analysis that changed what
the paper can claim. That is the best outcome a review can have, and I am grateful for it.

One clarification frames everything below. The Energetic-Demographic Threshold Model was built to compare two abstract populations that
differ in a single respect, the bodily cost of their carriers. It was never a reconstruction of Neanderthals and Homo sapiens, because too
much is unknown for that — whether one lineage had greater inventive capacity, for example, is not established, and the model
deliberately gives both the same generative-search capacity and the same cognitive and cultural rules. The "H-like" and "N-like" labels
mark the treatment, not the lineages. The reviewer's pointer to the macroecological literature on hominin climate vulnerability led me to
the PALEO-PGEM emulator behind Raia et al. (2020) and to a feature the model's environment lacked: persistent, orbital-scale variation in
usable support. Running the model under climate-derived histories was the most instructive thing done in this revision. The higher-cost
population's outcomes change materially — its endpoint successes rise from 10 in 600 to 91 and 112 in 600 under the unrescaled
315,000–15,000-year and 340,000–40,000-year climate-derived windows — while the energetic contrast persists, with 364 and 337 of 600
lower-cost histories on the high branch under the same histories. Grounding the environment in a reconstructed climate strengthens the conclusions, and the step began with the reviewer's recommendation of that literature.
The catalogue question and the ecological question are distinct, and I take them in turn.

## Concern 1 — uncalibrated parameters and the capability catalogue

The concern is put with exactly the sharpness the submitted manuscript needed. It had summarized in one clause what it should have
printed; the revision prints it.

**How thresholds arise in the two implementations.** The central simulation, EDTM (Appendix B.1–B.3; Belter 2026d), produces the central ensemble results in Section 4. A capability's role-support crossing is computed at every step from its demand rate, value, fixed cost and coordination
cost and from the current state of support; no census cutoff is entered. The separate camp-scale implementation, S1 (Appendix B.4;
Belter 2026c), represents explicit camps and camp-to-camp links, masters and apprentices, and assigns capability thresholds: its fishing role becomes supportable
at 40,000 reachable-carrier equivalents. S1 is labeled an existence test under a different construction. The revision states the EDTM
computation in Section 4.1 and makes this distinction explicit. Computed crossings still rest on synthetic demand rates, values and
costs, so the reviewer's concern about dependence on those inputs applies. The revision prints the full catalogue — fourteen rows and
their twenty continuous properties — as Table 14, and the diagnostics below quantify that dependence.

**What the catalogue does and does not set.** The reviewer is right on this point: the catalogue determines where on the response surface the two populations diverge and how far apart they end up. Across the gateway settings and catalogue perturbations tested, every endpoint point estimate favors the lower-cost population. The submitted manuscript conceded the catalogue dependence in Sections 4.2 and 4.5, but the diagnostics that quantify it — thirteen gateway settings and eighty perturbed catalogues — were summarized in a single sentence without their numbers. The revision prints them. The first diagnostic varies one input: the demand rate of the first gateway capability, G01 — the recurring per-person demand that supports its specialist role — scaled from 0.80 to 1.40 of its catalogue value. Lowering this rate therefore raises the population needed to support the role; raising it lowers that requirement. Across the thirteen settings, each with 600 counter-matched pairs, every tested point estimate favors the lower-cost population, but the contrast ranges from 0.5 points where
both populations have very low endpoint membership (3/600 versus 0/600 at 0.80) to 60.7 points at the assigned setting, and it narrows again above it as the
higher-cost endpoint membership increases (415/600 versus 147/600 at 1.40). Across forty random perturbation directions — each a signed multiplier for every one of the twenty
catalogue properties, applied to all fourteen capabilities — at a 10% band and, with the same signs and doubled deviations, at a 20% band,
the lower-cost advantage holds in all eighty tested catalogues, with median gaps of 54 and 34 percentage points; the small gaps occur in catalogues with very low endpoint membership in both populations, and whenever any higher-cost histories occupy the high branch at the endpoint, the lower-cost advantage is at least 39.5 percentage points. Gateway placement remains the dominant predictor of the lower-cost share within this family. Ranking the eighty catalogues by G01's fixed cost divided by the product of its demand rate and value nearly reverses their ranking by lower-cost endpoint share (rank correlation −0.99; −0.98 using the recomputed reference crossing). Other properties still matter — two catalogues whose reference crossings differ
by 0.05% differ by 15 points in lower-cost endpoint membership — and the perturbation family keeps the capability identities, the catalogue size, the complement structure and the model dynamics fixed, so it tests the catalogue's numbers, not its shape. These endpoint comparisons establish directional robustness within
the tested families, rather than universal first-arrival ordering or historical calibration. These results are in the deposited archive
(EDTM v1.5, the gateway and catalogue robustness component, C12) and now in Section 4.5, Table 11 and Figure 11.

The separate camp-scale construction bears on the same concern: 145 of 150 lower-cost histories cross its fishing support threshold and
68 have positive fishing operational coverage at the endpoint, against 0 of 150 higher-cost histories on either count (Appendix B.4,
Figure 13). This shows a lower-cost advantage under a different construction. It is an existence test, not an independent calibration;
because several features differ between S1 and EDTM, their different trajectory patterns do not isolate the cause of EDTM's bimodality.

**What the placement means.** Under mean environmental support the assigned demand rate places the first gateway's reference support
crossing at about 20,829 people. The two populations' zero-margin support levels, 19,988 for the higher-cost arm and 21,040 for the lower-cost
arm, straddle it, which is the premise of the paper made concrete: a demanding capability priced within the 5.26% margin window that
separates the two arms. The crossing is a reference, not a cutoff — favorable regimes lower it (to about 18,900 at +2.5% support) and the
evolving model state alters access, which is how the higher-cost population's ten central successes arise, and why the climate-derived
histories below change its outcomes. Where the historical gateways sat relative to the two lineages' support levels, and what the real catalogue
looked like, are empirical questions; the paper states the premise as its hypothesis in Section 3.1, as the empirical premise in Section
6.1, and gives its tests in Section 7.12 (Designs 1 and 2). No simulation parameter enters the empirical evaluation in Section 5; the
application is read component by component from the record.

**The environmental extension.** The central simulation perturbs usable support by ±2.5% every thousand years, independently for each
pair, so that the burden treatment is the only persistent difference between the arms. The reviewer's recommended literature directed
attention to what that process omits. From the PALEO-PGEM-Series release of the emulator (Holden et al. 2019; Barreto et al. 2023) the
revision takes annual temperature and precipitation at one-degree resolution every thousand years, converts them to net primary
productivity with the Miami model (Lieth 1975), averages over southwestern France and northern Iberia, and expresses the result as
fractional deviations from the window mean — a newly constructed PGEM–Miami proxy, not the emulator's own vegetation output. Over the
315,000–15,000-year window that proxy has a standard deviation of 6.58%, extremes of −17.8% and +12.5%, a lag-one autocorrelation of 0.97,
and spells below −2.5% lasting up to 19,000 years. Its mean absolute increment between adjacent thousand-year samples, 1.3%, is close
to the design's 1.7%; the proxy differs in its greater level variability and longer persistence.

The revision reruns the central simulation with that series as the support deviation common to all 600 pairs, retaining the other
model rules (Figure 9 and Section 6.4; reproducibility records in Appendix B.2). With the 315,000–15,000-year series rescaled to the design's
standard deviation, a large energetic contrast persists (372/600 versus 7/600). At the proxy's own amplitude the lower-cost population
keeps 364/600 histories on the branch and the higher-cost population reaches 91/600, a gap of 45.5 percentage points; over the
340,000–40,000-year window ending in MIS 3, the counts are 337/600 and 112/600. A white-noise driver of approximately the same amplitude
as the 315,000–15,000-year proxy gives 327/600 and 14/600. Five random permutations of that proxy's identical values — same distribution
and extremes, same shared-history design, only the order changed — give 23, 8, 30, 10 and 24 higher-cost endpoints against 91 for the
observed order. Both comparisons are consistent with a role for sustained favorable intervals in higher-cost establishment and
retention, and the spread across permutations shows sensitivity to the particular sequence; the runs do not isolate persistence as
the cause. Section 6.4 and Appendix B.3 (Figure 12) now report four additional 600-pair ensembles using BIOME4-derived drivers (Krapp et al., 2021), which preserve the lower-cost advantage in both reference windows at both tested amplitudes while showing sensitivity of each arm's endpoint frequency to the reconstruction. The accompanying climate package contains all twenty-seven ensembles, including the five permutation controls for each of
the 300,000–0-year and 315,000–15,000-year windows. Appendix B.3 also reports the crossing chronology and population-at-crossing results below.

Of the 91 higher-cost histories on the branch at 15,000 years ago, all were first recorded above the baseline between 314,000 and
169,000 years ago, with 29, 35, 21 and 6 first crossings in MIS 9, 8, 7 and 6, respectively. Ten returned to the baseline and re-crossed
before the endpoint. The Eemian produced six first crossings in this 315,000–15,000-year higher-cost ensemble, none retained at the endpoint.
In the 340,000–40,000-year ensemble, 110 of the 112 higher-cost histories retained at the endpoint first crossed in MIS 9–8;
fifteen returned to the baseline and re-crossed before the endpoint.
Most endpoint-retained higher-cost histories first crossed while their own populations remained close to or above their starting
size: the median population at first recorded crossing was 1.03 times the start in the 315,000–15,000-year window and 1.07 in the
340,000–40,000-year window, with 91% and 97% crossing at 90% of the start or more. The latest crossings retained at the endpoint,
including re-crossings, occurred at 169,000 and 197,000 years ago, respectively. Later first crossings occurred in both ensembles,
but none of those histories remained above the baseline at the endpoint.

The climate-derived histories allow a larger minority of higher-cost populations to establish and grow, while the majority decline:
their endpoint medians are 7,688 and 7,419 in the two windows, compared with a starting population of 19,988. In the model, support
capacity is carried by camps, so a population that has thinned holds fewer camps and a lower support level, and the same proportional
improvement leaves it farther below the gateway. The concentration of endpoint-retained crossings earlier in the sequence is
consistent with that mechanism, although the trajectories do not separately isolate thinning as the cause of failed late retention.
Both findings carry weight: environmental history materially changes the higher-cost outcomes, and the cost-arm contrast persists
under the broader, persistent histories the reviewer's literature led me to.

**What remains uncalibrated.** Net primary productivity is taken as proportional to usable support; the original ±2.5% amplitude is
uncalibrated; two model responses scaled for the design — demand intensification in adverse regimes and the role-value surplus — are
extrapolated at the proxy's amplitude. The native BIOME4-derived proxy (Krapp et al. 2021) has roughly four times the PGEM–Miami amplitude; the four additional ensembles rescale it to the central design's standard deviation or the corresponding PGEM–Miami window's standard deviation, and the native BIOME4 amplitudes were not simulated. The scenarios are alternatives, not calibrated bounds. A
regional mean applied to the aggregate model is not a spatial model of refugia, migration or fragmented occupancy; that clause of the
reviewer's third concern is answered separately below. The simulation establishes that the mechanism is sufficient inside a declared
model, that its direction survives the catalogue perturbations tested, and that it survives climate-derived histories with reduced
magnitude; whether the Pleistocene had the configuration it requires is the question Section 7 sets out to test, and the abstract,
Section 4.5, Section 8 and Appendix B.5 say so.

## Concern 2 — the California hospital comparison

The hospital comparison checks the form of the role-support relation introduced in Section 2.2: recurring demand must cover a role's
costs, so support requirements can differ by service. These thresholds are conditional on costs, demand and support; the framework does
not require their locations to remain fixed. Earlier healthcare-entry studies compare thresholds across periods and apply earlier
estimates to later markets (Lábaj et al. 2018; Boyacı 2023), as Appendix C now acknowledges. The present comparison asks whether
service-specific support relationships remain predictive approximately a decade later without refitting, using probability scores and
explicit comparison models. I could not find that test in the literature, and asserting that the thresholds remain predictive without
evidence would have been frivolous; a relation claimed for how a system is organized, rather than what it is made of, should be
checkable in another material, and California hospital records offered an accessible dataset with repeated service-level observations.

California hospital records count the hospitals providing each service and measure market size by county-wide discharges. Count-indexed thresholds fitted on 2012–2015 records are tested unchanged on 2021–2024 records. They proved stable across the decade (median change 0.7%; rank correlation of services 0.993). They predict later hospital presence better than a
comparison model using market size and the target number of hospitals, but omitting service identity and the estimated threshold locations (log loss 0.1695 against 0.2520). A separate test found
that distance above a threshold did not improve prediction of subsequent decline, and that negative result is reported. No fitted
threshold or coefficient transfers to hominins; neither competence reproduction nor final-route loss is tested.

Placing that check among the Neanderthal evidence in Section 5 invited the reading the reviewer gives it, and the point is well taken.
The revision moves the comparison and its figure to Appendix C, removes it from the evidence map (Table 12) and from the summary of
strongest evidence in Section 6.8, and keeps in the main text only pointers: at the support logic in Section 2.2, at the opening of
Section 5, and in Section 7, where the comparison is used as a reason that the decisive tests require directly observed training and
successor flows. No Pleistocene parameter estimate or claim of historical corroboration rests on the hospital results.

## Concern 3 — spatial and ecological heterogeneity, extinction drivers, and the macroecological literature

The three studies the reviewer brought to my attention have each found a place in the revision. Raia et al. (2020) in particular
prompted the environmental extension described above. EDTM tests a possible pre-contact source of demographic vulnerability. It does
not simulate Neanderthal extinction or identify a unique historical cause. The revision therefore integrates the extinction literature
as evidence about relevant states and rival explanations, while specifying what the aggregate model does and does not represent.
The two simulated populations never interact — they are paired only to share an environment and a random stream. The paper's claim is
about how a persistent difference in the cost of sustaining capable bodies can leave one population thinner, less connected and less
able to keep demanding capabilities before contact. Assimilation and competition are placed downstream in Sections 5.6 and 6.6, and
the contact-timing criterion in Table 13 states what evidence would move them upstream.

What the paper contributes to that question is a starting condition, and the revision now states it with the model's own numbers. At the
end of the central simulation the paired populations differ by a factor of 7.3 (geometric mean; median 6.6); 57% of pairs end above 5:1 and
41% above 10:1, and where the lower-cost population is on the high-capability branch at the endpoint the median disproportion is 16:1. Amadei et al.
(2025, cited in Section 5.6) show that recurrent small-scale immigration from a much larger population can produce near-complete genetic
substitution over 10,000–30,000 years without any selective advantage; the timescale depends on the immigration fractions and intervals,
not on the census ratio alone. An asymmetry of the order the mechanism generates is the starting condition under which that process can
operate without any intrinsic superiority; the paper makes that bounded point and does not couple the two models.

The reviewer's literature enters the revision in that role — the mitochondrial contraction and re-expansion as evidence of Neanderthal thinning, and the terminal habitat fragmentation and climatic vulnerability as descriptions of states compatible with the
demographic vulnerability considered by the mechanism, without identifying its cause. Section 5.2 now cites Melchionna et al. (2018) for the fragmentation of Neanderthal
habitat patches while the H. sapiens potential range stayed about half again as large, and Fotiadou et al. (2026) for the fall in
mitochondrial diversity from MIS 5–4 to MIS 3, diversification of the main Late Neanderthal mitochondrial lineage around 65,000 years
ago, and the inference of a southwestern French refugium followed by expansion across Europe; Appendix A.2 sets Melchionna beside Burke et al. (2026). Section 6.4 now cites Raia et al. (2020) for the narrowing climatic niche of
the three extinct Homo taxa examined and for Neanderthal climatic vulnerability in the terminal interval exceeding that of H. sapiens whether their
climatic niche is defined from intervals before or after the arrival of H. sapiens in Europe, and explains how that difference in vulnerability
can be represented on the burden–support surface of Figure 8 and considered under the emulated record of Figure 9. Section 6.6 relates climatic vulnerability,
habitat fragmentation and mitochondrial lineage contraction to the prior demographic asymmetry in Predictions 10 and 11. These
observations do not identify the cause of that asymmetry; the mechanism supplies a testable account, and Section 7 sets out prospective
designs for testing it. Section 7.1 notes that the dated occurrence database and thousand-year climate
emulator behind Raia et al. supply inputs of the resolution Design 1 needs, with dating and survey uncertainty handled by resampling as
there. Gilpin et al. (2016) was already cited; the spatial version of that model, Wakano et al. (2018), is now cited with it.

On heterogeneity itself: the central simulation is spatially aggregate by design (Appendix B.5), the explicit-camp implementation is
Appendix B.4, and spatial heterogeneity of habitat and occupation is treated empirically in Section 5.2 and Appendix A rather than
simulated. The climate-derived runs of Section 6.4 apply a regional mean to that aggregate model; they address the environmental driver,
not refugia, migration, fragmented occupancy or local extinction, and the revision says so where the figure is introduced and again, in
one sentence, in Appendix B.5. No spatially explicit extinction model was added. The climate-driver diagnostic retains the aggregate
model, while the revision treats habitat and occupancy heterogeneity empirically and states the remaining spatial limitations.

## Minor points

**Typography and phrasing.** The theoretical sections have been read sentence by sentence. Internal working labels and references to
"the program" have been removed. Sections 2–3 clarify referents and clause placement and cut redundant statements and wording. These
editorial changes preserve the underlying scientific claims and numerical results.

**Figures.** We have revised the presentation of Figures 2, 3, 4, 8, 9 and 11. Figures 2 and 9 retain the full trajectory ensembles, with clearer individual histories, strong median lines and plain-language legends; solid lower-cost and dashed higher-cost medians provide a cue independent of color. Figure 9 has been rebuilt at manuscript size with larger panel, axis, legend and outcome labels. Figures 3 and 4 use explicit energetic-burden labels and larger text; Figure 3 retains its enlarged view of the steep region and the printed endpoint percentages. Figure 8 gives the equal-initial-margin paths contrasting outlines and distinct line styles, so they remain visible across the contour background in grayscale. Figure 11 now pairs the gateway sweep with a scatter plot of lower-cost and higher-cost endpoint shares with plain-language axes, using different marker shapes for the perturbation bands. We also checked the labels and grayscale readability of the shared-search-capacity sweep (Figure 7) and S1 trajectories (Figure 13). The new BIOME4 comparison (Figure 12) displays both populations, both reference windows and both tested amplitudes, with all endpoint counts printed. Captions and reading guides explain the plotted quantities and distinguish ensemble summaries from individual histories; Figure 9's caption identifies the sources of variation represented by the bands. The hospital figure is Figure C.1 in Appendix C; the other figures are numbered 1–13.

**Population-size concepts.** The paper uses two population sizes, and the revision defines them together in the first paragraph of
Section 2.1, before either is used formally: census N counts persons; effective cultural population size N_c = gN weights census by
recurrent carrier-network reach and is the carrier-equivalent scale of models, learners, successors, re-import sources and repair paths —
the "reachable carrier network" of the prose, and Table 4 now carries both names together. Genetic effective size was not a quantity the
argument used; it appeared in a notation note, in the description of one genomic estimate, and in a heuristic heterozygosity relation in
Appendix A that nothing else relied on. The symbol and the relation have been removed; the genomic estimate in Section 5.3 is now
described in words as what it is — an effective size, the idealized breeding population that would show the observed drift, not a count of
people — and contrasted with the reachable carrier network. The note that population genetics writes N_c for census remains, as one sentence at the definition.

**Raw-material transfer distances.** Section 5.4 uses transfer distance as a measure of recurrent behavioral reach, and the submitted text
stated that it is not a direct measure of exchange or competence transmission and can combine residential mobility, logistical
procurement, down-the-line transfer and exchange, with detection also depending on sourcing intensity, survey radius, excavation history
and lithological opportunity. That paragraph followed the long-distance cases, so the cases were read before the caveat. The revision
moves it ahead of the evidence, replaces "a measure of territorial and contact reach" with "a measure of the spatial scale of recurrent
movement, whether by residential mobility, logistical procurement, or transfer between groups", and opens the confound paragraph with the
concrete point: a highly mobile group can carry stone hundreds of kilometers without an exchange partner, and a down-the-line chain can
move it as far without anyone traveling more than a day, so a transfer-distance distribution does not distinguish mobility from trade.
The paper reads it as a bound on the spatial scale of recurrent movement — a necessary condition for network reach and reachable demand,
whichever behavior produced it — and infers neither exchange nor contact from it. Mobility itself is not a variable of the model: Section
3.2 states that the model does not represent that layer and uses mean camp size only to convert census to camp count; what the framework
carries is mobility's consequence, recurrent contact between people and camps. The inferences of a far-reaching
network at Peña Capón and a large social territory at El Castillo are attributed to their authors. The second half of the reviewer's point — that
material transport is not competence transmission — is built into the framework rather than added as a caveat: Section 2.1 separates
reachable demand from the reachable carrier network with exactly this case, two coastal regions whose goods travel through inland
traders and so share a market for the products of skin-boat hunting while apprenticeship in building and operating the boats stays on
each coast. Section 5.4 now points to that illustration where it says that a product chain need not be a competence chain, and its use
of the evidence is unchanged: recurrent behavioral reach, bearing potentially on network reach and reachable demand, and not on teaching,
successor production or reconstruction-route survival.

## Closing

Every point in the report is answered in the revision, and the most valuable of them produced a result the submitted paper did not have.
A reviewer who sends an author to the right literature has done more than judge the work; he has improved it, and I hope the revised
manuscript shows that the recommendation was taken as seriously as it deserved.
