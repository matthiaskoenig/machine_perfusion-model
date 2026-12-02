# Data of the rat liver in normothermic machine perfusion

This folder holds the experimental data of the machine perfusion model: the rat livers of two studies perfused for 6 h in normothermic machine perfusion (NMP) without an oxygen carrier, the flow study (five groups of flow and medium changes) and the donor study (four groups of donor sex, age and warm ischemia), and data of other rat liver perfusions taken from the literature. The model is fitted to these data and compared with them.

## Data generation

The perfusions, the sampling and the measurements of the flow study and of the donor study were done at Jena University Hospital (Universitätsklinikum Jena), Friedrich-Schiller-Universität Jena, Germany, by Xinpei Chen, Mohamed Albadry and Uta Dahmen. Xinpei Chen performed the perfusions of both studies (the animals XPC-088 to XPC-136) for the dissertation Chen 2024 (see Protocol). Matthias König (University of Lübeck) curated the workbooks of the lab and converted them into the tables of this folder.

## License

The data of the flow study and of the donor study, the workbooks in `raw/` and the tables converted from them, are released under the [Creative Commons Attribution 4.0 International license (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). The tables of the other rat liver perfusions (`Izamis2013`, `Claussen2020`, `Dondossola2019`, `Dondossola2024`, `Haque2020`, `Ly2025`, `Nosser2020`, `Tolboom2009`, `Vairetti2008`, `Zimmer2024`) are values of the published articles, digitized or read from their text and tables; cite the article when you use them. The models of the repository are released under CC BY-SA 4.0 and the code under MIT.

## How to cite

Cite the model repository (its citation and DOI are in its README) and the study: X. Chen, *Ischemia-reperfusion injury in a rat model of normothermic oxygenated machine perfusion and liver transplantation*, Dr. med. dissertation, Medical Faculty of the Friedrich-Schiller-Universität Jena, 2024. The article of the study (X. Chen, M. König, O. Dirsch, H.-M. Tautenhahn, U. Settmacher, U. Dahmen, M. Albadry) is in preparation.

## Funding of the data generation

The study was funded by the German Research Foundation (DFG) within SteaPKMod by grant number 410848700 and by the Else Kröner-Fresenius-Stiftung within the Else Kröner Graduate School for Medical Students Jena School for Ageing Medicine (JSAM).

## The flow study

The livers of rats after circulatory death (DCD donors) were perfused for 6 h in normothermic machine perfusion (NMP) at a portal flow of 1, 2 or 3 ml/min per g of liver (the workbooks name the groups `1ml/min` to `3ml/min`, see Protocol), without and with changes of half of the perfusate (Xinpei Chen, animals XPC-088 to XPC-106; XPC-104 is in no workbook). Groups (the workbook names, the labels of the tables in brackets):

| group | label key | animals | medium changes (`intervention`) |
|---|---|---|---|
| 1ml/min | `flow1` | XPC-093, 094, 095 | none |
| 2ml/min | `flow2` | XPC-088, 089, 090, 091, 092 | none |
| 3ml/min | `flow3` | XPC-096, 097, 098 | none |
| 3ml/min+MC | `flow3_MC` | XPC-099, 103, 105, 106 | `MC1`, half of the perfusate changed at 3 h |
| 3ml/min+2MC | `flow3_2MC` | XPC-100, 101, 102 | `MC2`, half of the perfusate changed at 2 h and 4 h |

Not every animal is in every workbook: the bile and pressure workbooks lack XPC-088, 092 and 099, the enzyme and blood gas workbooks lack 106, the HMGB1 workbook lacks 088 and 106 (and no workbook has 104). The tables keep what each workbook lists.

## Files

* `raw/`: the workbooks `01_bile_WIT.xlsx`, `02_ALT_AST_glucose_LDH.xlsx`, `03_HCO3_K_PH_PO2.xlsx`, `04_HMGB1.xlsx`, `05_PV.pressure.xlsx` and `combine_flow_rate_data.py.txt` (the script which combined them into one workbook in the repository `mp`, with the documentation of the units; kept for the provenance, not run). The histology workbook `06_HE_SUZUKI.xlsx` (875 MB, embedded images) is not copied, it stays in `mp`; its sheet `Individual`, the grades of every region of interest, is `06_HE_SUZUKI_Individual.tsv`, the values of the sheet as text (openpyxl, read-only).
* `convert_mp.py`: writes the tables from `raw/`, deterministic: `uv run --extra machine-perfusion python -m pkdb_models.misc.machine_perfusion.data.convert_mp`. `tests/test_machine_perfusion_data.py` runs it into a temporary folder and compares with the committed tables.
* `FlowRateNMP/.FlowRateNMP_<source>.tsv`: the hidden tables of study format 1 which `PKPDSimulationExperiment.load_dataframe(source, "FlowRateNMP")` reads. The study key `FlowRateNMP` is provisional until the paper of the study is published.

| source | content | unit | time |
|---|---|---|---|
| `Bile` | hourly bile production, `bile` and `bile_per_g` (per g of liver weight after NMP) | `µl`, `µl/g` | 1 to 6 h (the hour before) |
| `Enzymes` | ALT, AST, LDH of the perfusate (`µmol/l/s`, 1 µmol/(l*s) = 60 U/l), glucose | `µmol/l/s`, `mmol/l` | 0 to 6 h hourly |
| `BloodGas` | HCO3, K, pH, pO2 | `mmol/l`, `mmol/l`, `dimensionless`, `kPa` | 0, 1, 3, 5 h |
| `Pressure` | pressure of the portal vein | `mmHg` | every 10 min |
| `HMGB1` | positive area rate of the immunostaining, pericentral and periportal | `%` | 2, 4, 6 h |
| `Histology` | necrosis of the pericentral and periportal zone (`necrosis_pericentral`, `necrosis_periportal`), HE staining, semi-quantitative (modified Suzuki score) | `%` | 2, 4, 6 h (the groups of 1 and 2 ml/min/g only 6 h) |
| `TabIndividuals` | body weight (g), liver weight after NMP (g), warm ischemia time (min) | | |
| `TabInterventions` | the medium changes `none`, `MC1`, `MC2` | | |
| `DonorEnzymes`, `DonorBloodGas`, `DonorBile`, `DonorHMGB1` | the time courses of the donor groups (`data/convert_donors.py`): ALT, AST, LDH and glucose 0 to 6 h hourly; HCO3, K, pH of the outflow and pO2 of the inflow and the outflow at 0, 1, 3, 5 h; the hourly bile per g (the calibrated values of the workbook); the HMGB1 positive area of both zones at 2, 4, 6 h (the mean of the images of an animal). Groups (label key): control (`donor_control`, young males, WIT about 30 min), young females (`donor_female`), short warm ischemia (`donor_swit`, young males, about 20 min), old males (`donor_old`); all at 3 ml/min/g with half of the perfusate changed at 3 h | as in the flow study | as in the flow study |
| `DonorIndividuals` | body weight, liver weight before the perfusion and warm ischemia time of the donor animals, the bacterial contamination of the 6 h biopsy | | |

A measurement table has a row per animal (`individual`, `value`, `count` 1) and a row per group and time (`count` of the animals with a value, `mean` and sample `sd` over these animals, computed by the script: the workbooks give the population SD, and a wrong `N` in the 3 ml/min group of the blood gases). Both have the label `<quantity>_<label key>`, e.g. `alt_flow3_MC`, so an experiment selects the group rows with `individual` empty. A `*` or `/` of a workbook (not measurable, not calculated) is a row without a value and a comment, a value `>17.27` is the limit with the sign in the `comments` (LDH of XPC-095 at 2 and 3 h). The tissue is `perfusate` (enzymes, glucose, blood gas), `bile`, `portal vein` or `liver pericentral`/`liver periportal` (HMGB1, the mean of the positive area rate of the 3 images of an animal). The table of a group in the workbook of the blood gas names its sampling site: `outflow` for HCO3 and pH, `inflow` for pO2, and for K `outflow` in the groups of 3 ml/min and both `inflow` and `outflow` above one value per time in the groups of 1 and 2 ml/min, so the site of these values is not stated; the `comments` of every row carry the site of its group.

HMGB1 of the workbook is the positive area of the nuclei of the cells which keep the nuclear stain (about 20 % of the area of a normal liver, the marker of the translocation of the manuscript): the fits and the figures compare it with the nuclear HMGB1 retained in the thirds (`experiments/flow_rate.py`, `models/reperfusion.py`), and fit the necrosis of `Histology` as its living fraction.

The necrosis of `Histology` is the grade of the column `Single cell necrosis` of the score (0 to 3, three regions of interest per zone, animal and time) as a fraction, the middle of its class in Table 1 of the manuscript (none 0 %, <30 % 15 %, 31 to 60 % 45.5 %, >60 % 80 %, a choice of the conversion), the mean of the regions of an animal. The sheet writes other classes next to the grades (0-33 %, 34-66 %, 67-100 %), the table takes those of the manuscript. XPC-104 has grades at 2 and 4 h and is left out: it has no weight and is in no other workbook. The group of 3 ml/min has grades of one animal (XPC-098) at 2 and 4 h.

## Protocol

The protocol of the study as the dissertation of Xinpei Chen describes it (Chen 2024: X. Chen, *Ischemia-reperfusion injury in a rat model of normothermic oxygenated machine perfusion and liver transplantation*, Dr. med. dissertation, Medical Faculty of the Friedrich-Schiller-Universität Jena, submitted 30.04.2024; chapters 3, 4.1.2, 4.1.3, 4.3.1 and 5.1.3, Table S4) and the manuscript of the study (X. Chen, M. König, O. Dirsch, H.-M. Tautenhahn, U. Settmacher, U. Dahmen, M. Albadry, *Perfusion rate, donor sex, age, and warm ischemia shape function and zonated injury during oxygen-carrier-free rat liver normothermic machine perfusion*, draft of 2025-08-30, unpublished; Methods). Where the two differ, both are given.

* **Donors.** Young male Wistar rats (10 to 30 weeks, 300 to 450 g in the protocol; the animals of `TabIndividuals` weigh 270 to 652 g), euthanized by CO2; warm ischemia in situ of about 30 min in the protocol (30 to 46 min in `TabIndividuals`) (from the cardiac arrest to the connection with the circuit; `TabIndividuals`).
* **Procurement.** The hepatic artery ligated and transected, the portal vein cannulated (18G), the liver flushed in situ through the portal vein with 100 ml of Ringer's lactate with 500 U heparin at 10 ml/min at room temperature, the bile duct cannulated (Fr 2), the liver excised and weighed. The portal vein is the only inflow of the perfusion, the suprahepatic vena cava the outflow.
* **Flow.** A peristaltic pump at 1, 2 or 3 ml/min per g of liver weight (the dissertation: "1, 2 and 3 ml/min/g liver"; the manuscript: "adjusted to 1-3 mL/min/g liver weight"), i.e. a total flow of 18 to 45 ml/min at the median liver weight of the groups (18.4, 15.2, 15.0, 10.0 and 8.5 g), which the group names `1ml/min` to `3ml/min` abbreviate. The flow is set by the weight of the excised liver before the perfusion; `TabIndividuals` gives the weight after the perfusion.
* **Circuit.** An organ chamber (Hugo Sachs Elektronik, type 834/10), the peristaltic pump, a hollow-fiber membrane oxygenator, a bubble trap and a reservoir, recirculating (the dissertation; the manuscript calls it "single-pass", which the medium changes of the circulating perfusate contradict), at 37 degC with a heat exchanger, 6 h.
* **Perfusate.** 400 ml of phenol red-free Williams E medium with 100 ml of fetal bovine serum (500 ml, 20 % serum), 100 U/ml penicillin, 100 mg/ml streptomycin, 0.292 g/l L-glutamine, 1 U/l insulin and 10 mg/l hydrocortisone (the recipe of Table S4 of the dissertation, 750 ml per rat, also 1 U/l heparin), no oxygen carrier (no erythrocytes, no hemoglobin-based carrier).
* **Oxygenation.** Carbogen (95 % O2, 5 % CO2) at 4 l/min on the oxygenator; the medium equilibrated with carbogen before the perfusion, an inflow pO2 above 300 mmHg (40 kPa, the dissertation) or 350 mmHg (47 kPa, the manuscript).
* **Medium changes.** Half of the perfusate replaced with fresh, pre-warmed and pre-equilibrated medium once at 3 h (`3ml/min+MC`) or twice at 2 h and 4 h (`3ml/min+2MC`).
* **Sampling.** The outflow perfusate (2 ml) hourly from 0 to 6 h for ALT, AST, LDH and glucose (Cobas analyzer); the blood gas analysis (ABL90) at 0, 1, 3 and 5 h on inflow and outflow samples (pO2, pCO2, HCO3, K, pH); the bile hourly into pre-weighed tubes, gravimetrically, per g of liver weight; the portal pressure continuously; biopsies at 2, 4 and 6 h for histology (HE, HMGB1).
* **Results which the tables reproduce.** The total bile at 6 h of the dissertation, 10.4 +- 3.1, 36.4 +- 8.6 and 97.1 +- 10.4 ul/g at 1, 2 and 3 ml/min/g and 155.1 +- 14.9 and 156.1 +- 20.1 ul/g with one and two changes, is the cumulative bile per g of the tables at 6 h.

## Data of other rat liver perfusions

The study perfuses without an oxygen carrier, so its livers are limited by the oxygen which the perfusate carries in solution and its data leave the oxygen demand of the cells open. Rat liver perfusions at 37 degC with erythrocytes give the uptake while oxygen is plentiful, and how a liver recovers from warm ischemia; one study perfuses with and without a carrier. `experiments/oxygen_uptake.py` simulates them and the fit `NMP` uses them. Everything else in the table of references informs the mechanism or a value of a parameter and is no data of the fit.

| table | source | content | how it was taken |
|---|---|---|---|
| `Izamis2013/.Izamis2013_Fig1A.tsv` | Izamis 2013, Figure 1A | hourly oxygen uptake of fresh (n=11) and 1 h warm ischemic (n=7) livers, 0 to 5 h, `ml/min/g` (the published unit) | digitized from the published figure: the bars and the whiskers by their pixels, against the ticks of the axis (a tick of 0.02 ml/min/g is 253 pixels). The kind of the error bar is not stated and it is taken as an SD. The Results state 0.050 to 0.057 ml O2/min/g for 2 h, where the digitized values are 0.057 (WI) and 0.048 (fresh) |
| `Claussen2020/.Claussen2020_Text.tsv` | Claussen 2020, Results | oxygen uptake of the single vessel group (sNEVLP, n=4) at 0, 3 and 6 h, `ml/min/g` | the values of the text, rounded to 0.01 ml/min/g, no dispersion. The dual vessel groups are left out, the model has one inflow |
| `Dondossola2019/.Dondossola2019_Table2.tsv` | Dondossola 2019, Results and Table 2 | oxygen delivery, total bile and tissue ATP of the groups DMEM (no carrier, n=5) and BLOOD (human erythrocytes, n=4) | the values of the text and Table 2, mean and SEM |
| `Dondossola2019/.Dondossola2019_Fig7B.tsv` | Dondossola 2019, Figure 7B | oxygen consumption of the groups DMEM and BLOOD at 30, 90 and 150 min of the perfusion, `ml/min` | digitized from the image embedded in the PDF of the article (provided by Matthias König, 2026-11-10): the centres of the markers and the ends of the whiskers by their pixels, against the tick labels of the axis (1 ml/min is 365 pixels); mean and SEM. The SEM of both groups at 90 min is hidden by the markers and are given as 0.01 ml/min. The times are those of the perfusion: the flow rises from 5 to 30 ml/min in the first 30 min (rewarming), the normothermic phase runs from 30 to 150 min; the experiment subtracts the 30 min |
| `Dondossola2024/.Dondossola2024_<source>.tsv` | Dondossola 2024 (Sci Rep 14:6040, open access, CC BY), Figure 1A and 1B, Supplementary Table 1, Figure 4A, Supplementary Figure 3, Results | oxygen delivery and uptake and perfusate lactate over 0 to 12 h (`Fig1`), the blood gases, electrolytes and metabolites of the inflow and outflow at the priming, 4 and 12 h (`TabS1`), tissue ATP (`Fig4A`), ALT and LDH released per g (`FigS3`), bile, liver weights and other values of the text (`Text`); groups NMP4h and NMP12h, n=5 | the figures digitized from the published PNG (markers by binary erosion of their colour, the centroid against a linear fit of the tick marks; the dispersion of Figure 1 and Supplementary Figure 3 is not stated and taken as an SD), the tables and the text as printed. The fit uses the oxygen delivery and uptake, the outflow pO2, the bile and the ATP of the group of 4 h (`experiments/oxygen_uptake.py`) |
| `Tolboom2009/.Tolboom2009_<source>.tsv` | Tolboom 2009 (Transplantation 87:170, PDF provided by Matthias König), Figure 1, Figure 5, Methods and Results | oxygen uptake (`ml/min/g`, every 10 min in the first hour, then hourly), cumulative bile (`mg/g`), AST, ALT and urea of warm ischemic livers (1 h, n=6) and of the non-ischemic controls (the data of Tolboom 2007) over 5 to 6 h (`Fig1`), the reperfusion test (`Fig5`), the operating parameters (`Text`) | Figure 1 is a vector figure, rendered at 600 dpi and digitized (markers and caps by their pixels); mean and SEM. The fit uses the oxygen uptake and the cumulative bile of `Fig1` |
| `Nosser2020/.Nosser2020_<source>.tsv` | Nösser 2020 (Tissue Eng Part A 26:57, the accepted manuscript provided by Matthias König), Figure 4, Methods, Results and Abstract | ALT, portal pressure, bile rate (`mg/h/g`), K and pH of the six set-ups (21 or 37 degC, 50 to 250 ml, cell-free or rat erythrocytes at a hematocrit of 6.7 to 14 %, with or without dialysis) at 0, 3, 6, 9 and 12 h (`Fig4`), the medians of the text (`Text`); n=4 | the markers of Figure 4 overlap and were read by eye against a value grid (medians; the IQR mostly hidden). The fit uses the bile rate of the set-ups B1, B2, C1 and C2 at 3 and 6 h |

The perfusions: Izamis 2013, Lewis rats of 200 to 300 g, Williams E with 25 % rat plasma and 18 to 20 % erythrocytes, 55 to 60 ml, dialyzed against 450 ml, 37.5 degC, 1.8 ml/min/g, an oxygen delivery of 0.14 ml/min/g and a pO2 of about 500 mmHg; Claussen 2020, Wistar rats of 280 to 350 g after cold storage in HTK, DMEM with 10 % rat plasma and a hematocrit of 20 %, 50 ml, dialyzed, 1 ml/min/g; Dondossola 2019, Sprague-Dawley rats of 240 to 330 g after 30 min of cold storage, DMEM with 4 % albumin, 100 ml, 30 ml/min, 37 degC, with 4.4 g/dl of hemoglobin (a hematocrit of 14 %) or none and a pO2 of 446 and 540 mmHg, 30 min of rewarming (not simulated) before 2 h of normothermia. The uptake is converted with 1 ml of O2 at standard conditions = 44.6 µmol. The perfusate of Izamis 2013 has the heme of its oxygen delivery less the dissolved oxygen (`HEME_IZAMIS`), which Claussen 2020 is assumed to share, the liver weights are assumed (`LIVER_MASS`, `LIVER_MASS_DONDOSSOLA`), and human erythrocytes have the human P50 (`P50_HUMAN`).

The background and the references of the literature, with the role of every source, are in `LITERATURE.md` of the package.

## Provenance and license

The workbooks are copied from the repository `matthiaskoenig/mp` (now deleted; `data/flow_rate/raw/`, commit `4704eaecce1b9c0f4f7c801df74585a70b6c8442`). The data of the study are released with the model, in its model repository `matthiaskoenig/machine_perfusion-model` under CC BY 4.0 (see License).

## The donor groups

The workbooks of the donor groups are copied from the share of the project (`SimLivA/07_Jena/09_XPC-NMP/Donor Properties/Raw data statisic`) into `raw/donors/` (2026-11-11): `Clinical chemistry-NMP Factors_revCBA-rev xpc(done).xlsx`, `BGA-NMP factor_revCBA2-rev xpc (done).xlsm` (the macros are not run, openpyxl reads the values), `HMGB1 quantification_revCBA-rev xpc(done).xlsx`, `impact factor-Bile+O2C+WHPV+PV+Stiffness_revCBA-rev xpc (done).xlsm`, `impactor factor-oxygen analysis-revCBA-rev xpc(done).xlsm` and `contamination-revCBA-rev xpc(done).xlsx`. `convert_donors.py` writes the tables `Donor*`. Not converted yet: the O2C, the wedged hepatic venous pressure, the portal pressure and resistance and the stiffness of `impact factor-...xlsm`, the HE scores of `2024-4-20-HE quantification_improve.xlsx` (278 MB with images, not copied) and the western blots.

The groups of the workbooks: control XPC-114 to 118 and 131, females XPC-103, 105, 106, 134, 135, 136, sWIT XPC-119, 120, 121, 128, 129, 130, old XPC-108, 109, 110, 132, 133. The pO2 of the outflow (with that of the inflow, the oxygen extraction of the livers) is measured only for the donors, not for the flow groups.

## The oxygen uptake of the study

The outflow samples of the blood gas are taken after the liver and before the oxygenator
(the lab in Jena, 2026-11-11), and the uptake of the manuscript (Methods) is

    O2 uptake [umol/min/g] = (pO2_in - pO2_out) * alpha * Q,
    alpha = 0.01056 umol O2/ml/kPa (water, 37 degC), Q the flow per g of liver.

In a recirculating circuit in a steady state the oxygenator adds what the liver consumes,
so the difference between the inflow and an outflow sample taken before the oxygenator is
the drop of one pass through the liver wherever the sample is taken (the hepatic vein or
the reservoir); a reservoir open to the air loses oxygen as well, which makes the value an
upper bound of the uptake.

The workbook `impactor factor-oxygen analysis-revCBA-rev xpc(done).xlsm` of the donor
groups holds the pO2 of the inflow and the outflow of every animal at 0, 1, 3 and 5 h and
a column `oxygen consumption`. Its values are `(pO2_in - pO2_out) * alpha / Q`, the
difference **divided** by the flow (the dissertation, chapter 4.3.1) and not multiplied by
it: every one of the 92 values is the uptake above divided by `Q * Q = 9` to four digits,
and the unit of the column, `umol O2/mL/kPa`, is that of `alpha`. **The oxygen consumption
of Figure 4A of the manuscript is a ninth of the uptake of its own equation**, and the
ranking of the groups, which the flow of 3 ml/min/g is the same for, is not affected. The
pO2 of the workbook agrees with the sheet `pO2` of the blood gas workbook in all 184
values but a rounding (XPC-115, outflow, 3 h: 26.29 against 26.3), so the tables
`DonorBloodGas` carry the measurement and the uptake is derived from them.

The uptake per group, computed with the equation of the manuscript from the per-animal pO2
(`umol/min/g`, mean and SD over the animals of a group, at 3 ml/min/g):

| group | 1 h | 3 h | 5 h | inflow pO2 [kPa] | outflow pO2 [kPa] | extraction |
| --- | --- | --- | --- | --- | --- | --- |
| control (n=6) | 0.184 ± 0.060 | 0.140 ± 0.063 | 0.112 ± 0.033 | 39.7 to 45.7 | 33.9 to 42.2 | 8 to 15 % |
| female (n=6) | 0.304 ± 0.026 | 0.271 ± 0.028 | 0.244 ± 0.043 | 43.1 to 45.5 | 33.5 to 37.7 | 17 to 22 % |
| sWIT (n=6) | 0.303 ± 0.057 | 0.250 ± 0.027 | 0.204 ± 0.044 | 40.4 to 43.4 | 32.1 to 37.0 | 15 to 23 % |
| old (n=5) | 0.122 ± 0.032 | 0.091 ± 0.026 | 0.045 ± 0.015 | 36.7 to 44.3 | 33.8 to 40.5 | 3 to 9 % |

The livers take up a fifth to a tenth of what a rat liver perfused with an oxygen carrier
takes up (1 to 2 umol/min/g, `experiments/oxygen_uptake.py`), the uptake falls over the
perfusion, and the ranking of the groups is that of the microvascular oxygen saturation of
the manuscript (female and sWIT above the control, old below). The oxygen delivered at
3 ml/min/g and 40 kPa is 1.27 umol/min/g, so 85 % of it leaves the liver again.

### The extraction of the other rat perfusions

Every other rat liver perfusion which measures the outflow, with an oxygen carrier or
without one, extracts most of the dissolved oxygen and leaves an outflow pO2 of 4 to
7 kPa, where this study leaves 32 to 42 kPa:

| perfusion | carrier | flow [ml/min/g] | inflow pO2 | outflow pO2 | uptake [umol/min/g] | extraction of the dissolved O2 |
| --- | --- | --- | --- | --- | --- | --- |
| this study, 3 ml/min/g groups | none | 3 | 37 to 46 kPa | 32 to 42 kPa | 0.045 to 0.30 | 3 to 23 % |
| Dondossola 2019, DMEM | none | 2.9 | 59.5 kPa | not given | 1.30 to 1.47 | 75 to 85 % (delivery 0.405, uptake 0.305 to 0.346 ml/min) |
| Haque 2020 | none | about 2.7 (30 ml/min, weight not given) | at least 49 kPa | near 0 | about 1.2 to 1.4 | the published "O2 consumption" is the difference itself, 334 to 371 mmHg (44.5 to 49.5 kPa) |
| Ly 2025, acellular | none | 1.65 | 27 kPa (set point) | not given | 0.71 to 1.52 (IQR) | high |
| Dondossola 2024, 4 h | Oxyglobin 5.5 g/dl | 2.0 | 293 mmHg (39 kPa) | 53 mmHg (7.1 kPa) | 2.6 to 3.8 | 82 % |
| Zimmer 2024 | rat erythrocytes, Hct 15 % | dual vessel | 451 to 499 mmHg (60 to 67 kPa) | 33 to 44 mmHg (4.4 to 5.9 kPa) | not given | 93 % |
| Izamis 2013, Claussen 2020, Tolboom 2009 | erythrocytes | 1.0 to 1.8 | 17 to 67 kPa | not given | 1.9 to 3.7 | not given |

The inflow pO2 of this study is that of the others (Dondossola 2024 perfuses at 293 mmHg),
so the difference is the outflow alone. A sample which saw air would read 21 kPa, so the
32 to 42 kPa of the outflow need a gas phase of carbogen or perfusate which the oxygenator
has just passed.

### The uptake of the study: the delivery of the inflow

The outflow pO2 is therefore not the pO2 of the perfusate which left the liver, and the
uptake of the study is recomputed with an outflow of 0 kPa, an extraction which is almost
complete as in every other rat perfusion (the lab in Jena, 2026-11-11): the uptake is the oxygen
the inflow delivers, `pO2_in * alpha * Q`. With the alpha of the manuscript (0.01056
umol/ml/kPa, water at 37 degC; the model takes 0.009464 of plasma, 10 % less, which the
floor of 10 % of the SD covers), in `umol/min/g` with the SD over the animals:

| group | 1 h | 3 h | 5 h |
| --- | --- | --- | --- |
| control (3 ml/min/g, n=6) | 1.26 ± 0.21 | 1.28 ± 0.25 | 1.45 ± 0.07 |
| female (3 ml/min/g, n=6) | 1.36 ± 0.25 | 1.43 ± 0.13 | 1.44 ± 0.12 |
| sWIT (3 ml/min/g, n=6) | 1.32 ± 0.13 | 1.28 ± 0.11 | 1.38 ± 0.15 |
| old (3 ml/min/g, n=5) | 1.41 ± 0.27 | 1.16 ± 0.27 | 1.33 ± 0.15 |
| 1 ml/min/g (n=3) | 0.56 ± 0.02 | 0.45 ± 0.13 | 0.46 ± 0.06 |
| 2 ml/min/g (n=5) | 1.20 ± 0.18 | 1.32 ± 0.25 | 1.22 ± 0.22 |
| 3 ml/min/g (n=3) | 1.56 ± 0.06 | 1.81 ± 0.24 | 1.67 ± 0.53 |
| 3 ml/min/g + MC (n=3) | 1.17 ± 0.36 | 1.43 ± 0.11 | 1.59 ± 0.16 |
| 3 ml/min/g + 2MC (n=3) | 1.97 ± 0.10 | 1.58 ± 0.27 | 1.62 ± 0.45 |

The sample at 0 h is the perfusate before the liver is connected and is no uptake. These
are the oxygen data of the study in the model: `delivered_oxygen_rows` of
`experiments/base_experiment.py` derives them from the pO2 of the inflow of a group with
its flow, `experiments/flow_rate.py` and `experiments/donors.py` map them on the uptake
per mass of the liver, and the outflow pO2 of the donors is no fit datum any more (the
simulation of it stays in the figure). The uptake is the delivery, so it carries the
uncertainty of the inflow pO2 and nothing of the liver: it says that the liver takes up
what arrives, which is what the perfusions of the literature show.

## Open questions

See the TODO of the package as well.

* **Sex of the 3 ml/min/g groups with a medium change.** XPC-103, 105 and 106 of `3ml/min+MC` are the young females of the donor workbooks (and the HMGB1 of the females also has XPC-098, 099 and 104 of the flow groups), so the group with one medium change is (partly) female, while the protocol and the model take young males. To check with the lab in Jena; `TabIndividuals` has no sex.
* **Animals of the HMGB1 of the donors.** The control of the HMGB1 workbook has XPC-111 to 118 (the enzymes and blood gases XPC-114 to 118 and 131), the sWIT also XPC-122; the animals of the HMGB1 and of the other measurements differ.
* **Warm ischemia of XPC-131.** The control XPC-131 has 20 min of warm ischemia in the bile workbook (the group mean 29.5 min instead of the 31.5 of the dissertation).
* **Duplicated series.** The glucose of XPC-100 equals that of XPC-103, and of XPC-101 that of XPC-105, at all 7 times; HCO3 and pH of XPC-099 and XPC-103 are identical (below). To check with the lab; the tables keep them.
* **Contamination.** The 6 h biopsies of some livers are bacterially contaminated (`DonorIndividuals`; in the flow study all three livers of 1 ml/min/g and one of 2 ml/min/g, contamination workbook of the share); their 6 h histology and enzymes may be affected.
* **pO2 of XPC-105.** The sheet `pO2(kPA)` has 3.77 and 12.5 kPa at 1 and 3 h, a typo. XPC-105 is a female of the donor groups as well, and its workbooks (the sheet `pO2` of the blood gas and the oxygen analysis) have 33.77 and 42.51 kPa, which the sheet `PO2(mmHg)` corroborates with 259.7 and 326.9 mmHg (34.62 and 43.58 kPa, 2.5 % above). The tables take the value of the donor workbooks, so both tables of the study carry the same pO2 of the animal (`convert_mp.py`, `PO2_CORRECTIONS`).
* The donors of the tables deviate from the protocol: 270 to 652 g (protocol 300 to 450 g) and a warm ischemia of 30 to 46 min (about 30 min); whether the protocol states the intended range is to be checked with the lab in Jena.
* The citation of the study: the dissertation Chen 2024 (Protocol); the manuscript is unpublished, the key `FlowRateNMP` stays provisional until the paper is published.
* The volume of the reservoir: the protocol gives the perfusate (500 ml), not the volume of the tubing, the oxygenator and the bubble trap, so the reservoir is 500 ml minus the circuit; a change replaces half of the perfusate (250 ml).
* The sampling site of the blood gases per value: the protocol takes inflow and outflow samples, the workbook names the outflow for HCO3 and pH, the inflow for pO2, and for K both in the groups of 1 and 2 ml/min/g. The lab in Jena states (2026-11-11) that an outflow sample is taken after the liver and before the oxygenator, so the pO2 of the outflow is that of the perfusate which left the liver.
* Animal 099 (3ml/min+MC) is in the enzyme, blood gas and HMGB1 workbooks, 106 in the bile and pressure workbooks, 103 and 105 in all; whether 099 and 106 are one animal is to be checked. The HCO3 and pH values of XPC-099 and XPC-103 at 0, 1, 3 and 5 h are identical in the blood gas workbook (a copy?).
* The pericentral HMGB1 values at 6 h of `3ml/min+MC` are 0.5 higher in the sheet `MC group` than in the sheet `flow rate group (6h)` of `04_HMGB1.xlsx` (mean 5.6 and 5.1); the tables use the first sheet.
* The bile volumes of XPC-096, 097 and 098 (3ml/min) are not integers (e.g. 566.65 µl) while the others are: probably calibrated in a spreadsheet of the lab, how is unknown.
