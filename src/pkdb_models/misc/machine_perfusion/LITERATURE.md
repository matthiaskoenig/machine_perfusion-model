# Literature of the machine perfusion model

The background of the rat liver machine perfusion model of this package, the information which it takes from the literature, and how every source is used. The study of the package and its protocol are in `data/README.md`, the open issues in `TODO.md`.

A source has one of three roles:

- **data**: its values are a table of `data/` and enter the fit `NMP` (`experiments/oxygen_uptake.py`).
- **value**: it gives the value or the bound of a constant of the model (the notes of the constant name it).
- **context**: it informs the mechanism or a limit of the model, and no number of it is used.

Every reference was checked against its PubMed record. The numbers come from the text, tables or abstracts of the articles, and where only an abstract could be read this is said.

## Background

In a normothermic machine perfusion a liver is kept alive outside the body by a pump, an oxygenator and a perfusate at 37 degC. The study of the package perfuses the livers of rats after circulatory death for 6 h at a portal flow of 1, 2 or 3 ml/min/g with Williams E medium and 20 % serum, without an oxygen carrier, and with one or two changes of half of the perfusate. Its question is what limits such a perfusion, and its data show flow-dependent enzyme release and a damage which is largest around the central vein.

Three things shape the model and are documented below: the transport of oxygen to the cells, the injury after ischemia and reperfusion, and the condition of the donor and the perfusion (temperature, sex, age and warm ischemia).

## Oxygen transport and oxygen carriers

Plasma and culture media hold little oxygen in solution. At the pO2 of a perfusion the dissolved oxygen is 0.4 to 0.7 mM, about 0.5 to 2 µmol/min/g at 1 to 3 ml/min/g, which is at or below the uptake of a working liver. Hemoglobin adds several mM of bound oxygen. The perfusate of the study therefore delivers far less oxygen than one with erythrocytes, and the uptake of its livers is limited by the delivery.

The perfused rat liver shows this directly. Dondossola 2019 perfused rat livers at the same flow with and without human erythrocytes: the oxygen delivery was 0.405 +- 0.015 ml/min without and 1.685 +- 0.090 ml/min with a carrier, and the bile, the ATP of the tissue and the clearance of lactate were all higher with it. Izamis 2005 measured an uptake of 0.054 ml/min/g without erythrocytes against 0.16 with porcine erythrocytes. Nösser 2020 found that normothermic perfusion needed erythrocytes to reduce cell damage, and Bornemann 2026 (hematocrits of 10, 16, 22 and 28 %) that the hematocrit changes ALT, LDH, lactate, pH and bile, with a stabilization of HIF-1 alpha at a low hematocrit. Riedel 1983 found the uptake flow-limited below about 1 ml/min/g at hematocrits of 10, 20 and 40 %, and maximal at a hematocrit of about 20 %, and Novakova 1976 that flow and a perfluorocarbon both relieve a hypoxic liver.

A carrier-free perfusion can still work at a high flow and a high pO2: Sugano 1978 reports the oxygen consumption of a hemoglobin-free liver at 3 to 3.5 ml/min/g as similar to a perfusion with erythrocytes, and Matsumura 1983 measured 131 and 56 µmol/g/h in the periportal and pericentral regions of hemoglobin-free livers of fed, phenobarbital-treated rats (141 and 89 in the fasted state). The periportal cells take up about twice as much as the pericentral ones, in the direction of the gradient of oxygen along the sinusoid (Jungermann 2000).

With erythrocytes the entry of oxygen into the cells is not the limit. Kassissia 1992 traced oxygen through the perfused rat liver with erythrocytes and found it distributed in a flow-limited rather than a barrier-limited fashion, with a partition coefficient between liver cells and plasma of 2.62. Without a carrier it is: the livers of Dondossola 2019 without erythrocytes took up only about 75 % of the delivered oxygen (0.31 of 0.41 ml/min, Figure 7), so their outflow kept about a quarter of it, while those with erythrocytes took up 0.86 ml/min at 30 min, falling to 0.49 ml/min at 150 min. Hemoglobin carries oxygen to the cell surface (facilitated diffusion); dissolved oxygen alone reaches the cells more slowly.

Livers with a carrier take up 3.5 to 3.9 µmol/min/g in the first hours: Dondossola 2019 (human erythrocytes, 0.86 ml/min at 30 min for livers of about 10.5 g), Dondossola 2024 (the acellular carrier Oxyglobin, 1.23 to 1.28 ml/min at the start for livers of 15 g, falling to 0.73 ml/min at 12 h), Ly 2025 (human packed erythrocytes, 0.087 ml/min/g at 2.5 h against 0.023 ml/min/g without a carrier) and Tolboom 2009 (rat erythrocytes, 0.084 ml/min/g in the first 20 min, about 0.05 ml/min/g later). The uptake falls over the first hours in all of them, as the oxygen debt of the ischemia is repaid. Isolated hepatocytes take up less: Balis 1999 gives 0.43 nmol/s per 10^6 rat hepatocytes and a K0.5 of 5.6 mmHg, which with the 117 million hepatocytes per g of rat liver of Sohlenius-Sternbeck 2006 is about 3 µmol/min/g. The model takes 4 µmol/min/g as the capacity of the mitochondria, the maximum of the perfused livers.

### How the model describes it

| constant | value | source | meaning |
|---|---|---|---|
| `alpha_o2_ref`, `k_alpha_o2` | 0.009464 mM/kPa, -0.01257 /K | Christmas 2017 | solubility of oxygen in plasma and its dependence on the temperature (the parameter database of pkpdsim) |
| `Hb_T` | 0 in the study | the perfusate | the heme of the perfusate; set by the experiments for a perfusion with erythrocytes |
| `HB_P50`, `HB_n` | 4.63 kPa, 2.88 | Quatrini 1993 | the Hill curve of normal rat blood, 34.7 mmHg at pH 7.4 and 37 degC |
| `P50_HUMAN` | 3.55 kPa | normal human blood, 26.6 mmHg | the human erythrocytes of Dondossola 2019 |
| `PS_O2` | fitted | Dondossola 2019 | the exchange of the dissolved oxygen between sinusoid and cells; without a carrier the limit of the uptake |
| `PS_HB` | fitted | Kassissia 1992, Dondossola 2019 | the transport of the oxygen of a carrier into the cells (facilitated diffusion), against the saturation at the oxygen of the cells |
| `OXPHOS_Vmax`, `TCA_Vmax` | 4 µmol O2/min/g | Dondossola 2019, 2024, Ly 2025, Balis 1999 | the capacity of the mitochondria, not fitted; the TCA cycle just supplies its NADH |
| `P50_OXYGLOBIN` | 4.53 kPa | product information, 34 mmHg | the acellular carrier of Dondossola 2024 (about 22 % met-hemoglobin, which binds no oxygen) |
| `K_O2` | 2.62 | Kassissia 1992 | partition of oxygen between cells and plasma |
| `k_D_O2` | 0.0225 /K | Grote 1977, tumor tissue | temperature dependence of the diffusion of oxygen in tissue, 2.0 to 2.5 %/K |
| `OXPHOS_Km_o2` | 0.0186 mM | Balis 1999, Kassissia 1992 | the K0.5 of rat hepatocytes at the solubility of the database, times the partition |

The oxygen bound to hemoglobin is the perfusate quantity `hbo2`, which flows through the circuit and exchanges with the dissolved oxygen at every site by the Hill curve (`models/reperfusion.py`). The uptake into the cells has two paths, the dissolved oxygen and the oxygen of the carrier, both linear in their gradient, so neither has a maximal rate of its own. In an earlier version the saturable import of the library capped the uptake also at plentiful oxygen.

## Temperature

The rates of a perfused liver fall strongly with the temperature. Fujita 1993 measured the oxygen consumption of hemoglobin-free rat livers at 25, 10 and 5 degC as 47, 16 and 12 % of that at 37 degC, which corresponds to an apparent activation energy of about 48 kJ/mol (calculated for this document from the three values; the model uses 30.9 kJ/mol, a default of the library, and the study is at 37 degC only, see `TODO.md`). Kassissia 1992 found the uptake substantially diminished at 32 degC.

Vairetti 2008 perfused rat livers for 6 h with Krebs-Henseleit solution without a carrier at 4 to 37 degC and found marked enzyme release at 37 degC, less damage at lower temperatures and the best preservation at 20 degC. Berardo 2017 confirms little injury at 20 degC (cumulative bile 29 +- 5 µl/g in 6 h), and Nösser 2020 reports a bile of 18.52 mg/h/g at normothermia against 0.4 at subnormothermia. Berendsen 2012 preserved livers at room temperature without a carrier. The temperature lowers the demand for oxygen and raises its solubility, so a carrier-free perfusion becomes adequate in the cold.

## The reperfusion injury

Reperfusion after ischemia injures the liver through more than the lack of oxygen itself. Chouchani 2014 identified the succinate which accumulates in ischemia as the source of a burst of mitochondrial ROS within minutes of reperfusion. The nuclear protein HMGB1 is a mediator of the injury of the liver (Tsung 2005); hypoxic hepatocytes release it through ROS (Tsung 2007) and necrotic cells release it passively (Scaffidi 2002). Oxidative stress acetylates HMGB1 and shifts it from the nucleus into the cytoplasm (Evankovich 2010). After a warm ischemia of the rat liver HMGB1 leaves the nucleus within 0.5 h and keeps doing so up to 24 h, with a delay also in the lobes which were not ischemic (Liu 2011a, 2011b), a circulating signal.

**The readout of HMGB1.** The study counts the area of hepatocyte nuclei with an HMGB1 signal (about 20 % of the area of a normal liver; Chen 2024, chapters 4.3 and 5.1.3), so only nuclear HMGB1 is visible, and the loss of the signal is the translocation out of the nucleus or the death of the cell. The model has a nuclear (visible) and a cytoplasmic (not visible) pool of every zone; the cells move HMGB1 out of the nucleus when they are hypoxic or under ROS, the cytoplasmic HMGB1 is released into the sinusoid and is the recirculating signal, and a dying cell releases both pools. The content of a cell, 10^6 copies in a hepatocyte of a few pl (about 1 µM), is an estimate of the order of magnitude.

**Death.** Death follows a sustained energy failure under the signal, with a delay: in hypoxic hepatocytes the plasma membrane fails after the blebbing, not at the onset of the energy failure (Lemasters 1987). The signal also kills cells which keep their energy, at a fitted part of the full trigger: at 1 ml/min/g the periportal third of the study dies as well. A cell which is stressed but keeps its energy, as the pericentral cells at 3 ml/min/g which lost their nuclear HMGB1, lives.

The injury of a perfused liver is zonal. Low-flow hypoxia gives early midzonal cell death (Marotto 1988), which then extends towards the pericentral regions (Suematsu 1992), and hypoxia followed by reoxygenation releases enzymes (Lemasters 1983). In the study the damage is largest pericentrally, so the model bounds the oxygen of half its hypoxia (`ROSP_o2`, a smooth switch) around the threshold of the IRI model of the package `tpm`. A lower value moves the injury to the middle of the sinusoid, as in these low-flow studies, but against the histology of the study. The sharp threshold of the IRI model made the injury depend on the number of zones (the pericentral living fraction at 3 ml/min/g was 0.31, 0.21, 0.17 and 0.15 with 10, 15, 20 and 30 zones); with the smooth switch and the delayed death 20 and 30 zones agree within 0.01, and the model has 20 zones.

## Bile, fuel and the restoration after the ischemia

**Bile.** The bile flow of the rat liver has a bile salt-dependent and an independent part. The perfused rat liver takes up taurocholate with a maximal rate of 20.8 nmol/s/g (Reichen 1976), with a Km of 46 µM in basolateral membranes (Zimmerli 1989), secretes it up to 105 to 800 nmol/min/g (Monte 1993, Poupon 1988), and the secreted taurocholate draws 10.6 µl of bile per µmol (De Bandt 1999). The model takes these values; the bile salt-independent flow and the secretion are fitted. The perfusates differ: DMEM has no bile acids, plasma and serum some, and Dondossola 2024 adds 0.2 mg/ml taurocholate. Livers perfused with plasma or taurocholate make 50 to 90 µl/g/h of bile (Tolboom 2009, Dondossola 2024), the livers of the study 2 to 26 (the mean over 6 h).

**Fuel and acid.** Beyond its glycogen the liver burns the fatty acids of its triglycerides (7.3 µmol/g in the rat liver, Kinnula 1978) and forms ketone bodies, about 1.7 µmol/min/g in the perfused livers of starved rats with fatty acids and half of that in fed rats (Krebs 1969). The ketone bodies leave as acids, the source of acid besides the lactate.

**Restoration.** In every perfusion with a carrier the uptake of oxygen is highest in the first hour (3.5 to 3.9 µmol/min/g) and falls to about 2 within 2 to 4 h (Tolboom 2009, Dondossola 2019, 2024, Izamis 2013): the cells restore what the procurement, the cold storage and the ischemia used up. The model has an ATP use of this restoration which ends when it is done, larger after a warm ischemia.

**Succinate.** Ischemia accumulates succinate, which the reperfusion oxidizes within minutes and which drives ROS by the reverse electron transport at complex I (Chouchani 2014). In the model the succinate grows with the warm ischemia time and its ROS move HMGB1 out of the nuclei, so the injury depends on the warm ischemia time of the organ. No value of the succinate of the rat liver was read.

## The donor: warm ischemia, sex and age

**Warm ischemia.** After 1 h of warm ischemia the oxygen uptake of rat livers starts low and recovers within 2 h (Izamis 2013), and ALT and AST rise in the first 3 h (Tolboom 2009). The model scales its ischemic injury with the warm ischemia time of every group (`WIT`, `s_wi`). Mojoudi 2024 and Kim 2023 show further effects of prolonged warm ischemia in rat machine perfusion.

**Bile.** Bile flow in a perfused liver depends on the bile salts. With sodium taurocholate in the perfusate rat livers secrete at a constant rate over 12 h (Dondossola 2024), and hemoglobin-free livers lose bile flow slowly over 3 h (Krell 1984). The bile salt pool of the model (`bs_<zone>`) reflects this, but the adopted fit leaves it nearly full (`TODO.md`).

**Sex.** Female rats are less injured by hepatic ischemia and reperfusion: Lü 2005 found ALT of 370.5 against 668.7 U/L after 40 min of total ischemia and 3 h of reperfusion, a median survival of six against one day, and higher nitric oxide in females. Female sex hormones also change the lactic acidosis of the ischemic liver (Soric 2007). The manuscript of the study reports better function of female livers. The model has no mechanism of sex: the donors of `experiments/donors.py` are scenarios with factors set by hand.

**Age.** The findings on donor age are mixed. Zimmer 2024 found young (3 months) and older (12 months) rat livers similarly viable over 6 h of normothermic perfusion, with older grafts less resilient to oxidative stress. Pietsch 2026 (3 and 12 months after 30 min of warm ischemia) found more acidotic perfusate and more necrosis in older livers after prolonged perfusion, but higher transaminases in younger livers. Jourdan 2004 (3 and 24 months) found bile flow unchanged and urea flux diminished in old livers, Trocha 2007 more damage in older livers (2 and 12 months), and Le Couteur 1994 that aging and nutrition change the response to hypoxia and reoxygenation. The manuscript of the study reports more acidosis and less bile in old livers. The model has no mechanism of age.

## Data in the fit

| table | study | what | conditions |
|---|---|---|---|
| `Izamis2013/.Izamis2013_Fig1A.tsv` | Izamis 2013 | hourly oxygen uptake, fresh and after 1 h of warm ischemia | erythrocytes 18 to 20 %, 1.8 ml/min/g, 37.5 degC, 5 h |
| `Claussen2020/.Claussen2020_Text.tsv` | Claussen 2020 | oxygen uptake at 0, 3 and 6 h, the single vessel group | hematocrit of 20 %, 1 ml/min/g, 37 degC, 6 h |
| `Dondossola2019/.Dondossola2019_Table2.tsv` | Dondossola 2019 | oxygen delivery, bile and ATP with and without erythrocytes | 30 ml/min, 37 degC, 2 h |
| `Dondossola2019/.Dondossola2019_Fig7B.tsv` | Dondossola 2019 | oxygen uptake at 30, 90 and 150 min with and without erythrocytes | as above |
| `Dondossola2024/.Dondossola2024_<source>.tsv` | Dondossola 2024 | oxygen delivery and uptake over 4 h, outflow pO2, bile and ATP | Oxyglobin 5.5 g/dl, 30 ml/min, 37 degC, 100 ml with an exchange of 20 ml/h |
| `Tolboom2009/.Tolboom2009_Fig1.tsv` | Tolboom 2009 | oxygen uptake and cumulative bile of fresh and warm ischemic (1 h) livers | rat erythrocytes 17.8 %, 1.84 ml/min/g, 37.5 degC, dialysis, 5 to 6 h |
| `Nosser2020/.Nosser2020_Fig4.tsv` | Nösser 2020 | bile rate at 3 and 6 h at 21 and 37 degC | rat erythrocytes 6.7 or 13.6 %, 1.0 ml/min/g, 80 or 100 ml |

How the tables were taken is in `data/README.md`.

## Sources read and not used as data

| study | why not |
|---|---|
| Dondossola 2024, the group of 12 h | not simulated yet; the oxidation of the fatty acids of the cells now gives a fuel beyond the glycogen, and the 12 h would test it |
| Ly 2025 | the carrier comparison (Table 2) is of development grafts with mixed perfusates, flows and pO2 and no n; the grafts of 72 h had dialysis, infusions of glucagon, insulin and taurocholate and a pO2 set point; it supports the capacity of the mitochondria |
| Haque 2020 | acellular perfusion of 24 h with a perfusate change at 12 h; its "oxygen consumption" is a pO2 difference, the flow per g is not given; beyond the substrate of the model |
| Zimmer 2024 | young and old donors with dual vessel perfusion (portal vein and hepatic artery), medians; the model has one inflow and no mechanism of age |
| Vairetti 2008 | the temperature series (4 to 37 degC, without a carrier) does not give the flow of the perfusion and no oxygen uptake |
| Nösser 2020, ALT, K and pH | ALT in U/l per ml of perfusate, K and pH with dialysis, which the model has not; the set-ups A and D (cell-free, 250 ml, pressure control; 50 ml with a low-K dialysate) |
| Izamis 2005 | an abstract without the flows of its perfusions |
| Riedel 1983, Sugano 1978, Brauer 1962 | the abstract gives no numbers of the uptake (Brauer 1962 has only a title on PubMed) |
| Matsumura 1983 | rates of regions, and the model has one mitochondrial capacity for all zones |
| Berardo 2017, Vairetti 2008, Fujita 1993 | subnormothermic temperatures, flows not given in what could be read |
| Bornemann 2026, Muth 2025, Pietsch 2026, Li 2022 | only the abstract could be read, without the values of the groups |
| Lü 2005, Soric 2007 | in vivo ischemia and reperfusion, no machine perfusion |
| Jourdan 2004, Trocha 2007, Le Couteur 1994 | shorter perfusions of other design, the model has no mechanism of age |

The most useful next data would be the hematocrit series of Bornemann 2026 and the temperature series of Fujita 1993, in full text, and the flow of the perfusions of Vairetti 2008.

## References

| key | reference | PMID | role |
|---|---|---|---|
| Balis 1999 | Balis UJ et al. Oxygen consumption characteristics of porcine hepatocytes. Metab Eng 1:49-62 | 10935754 | value |
| Berardo 2017 | Berardo C et al. Machine perfusion at 20 degC prevents ischemic injury and reduces hypoxia-inducible factor-1 alpha expression during rat liver preservation. Ann Transplant 22:581-589 | 28959005 | context |
| Berendsen 2012 | Berendsen TA et al. A simplified subnormothermic machine perfusion system restores ischemically damaged liver grafts in a rat model of orthotopic liver transplantation. Transplant Res 1:6 | 23369351 | context |
| Bornemann 2026 | Bornemann JR et al. Impact of hematocrit on normothermic machine perfusion of rat liver grafts and viability testing. Tissue Eng Part A, online ahead of print | 42427015 | context |
| Brauer 1962 | Brauer RW et al. Oxygen consumption by the isolated rat liver: effects of hematocrit, temperature, perfusion rate and oxygen tension. Res Dev Tech Rep | 14015031 | context |
| Chen 2024 | Chen X. Ischemia-reperfusion injury in a rat model of normothermic oxygenated machine perfusion and liver transplantation. Dr. med. dissertation, Jena | - | the study of the package |
| Chouchani 2014 | Chouchani ET et al. Ischaemic accumulation of succinate controls reperfusion injury through mitochondrial ROS. Nature 515:431-435 | 25383517 | context |
| Christmas 2017 | Christmas KM, Bassingthwaighte JB. Equations for O2 and CO2 solubilities in saline and plasma: combining temperature and density dependences. J Appl Physiol 122:1313-1320 | 28235861 | value |
| Claussen 2020 | Claussen F et al. Dual versus single vessel normothermic ex vivo perfusion of rat liver grafts using metamizole for vasodilatation. PLoS One 15:e0235635 | 32614897 | data |
| De Bandt 1999 | De Bandt JP et al. Effects of amino acids on bile acid-dependent and independent bile flow in the isolated perfused rat liver. J Hepatol 30:843-9 | 10365811 | value |
| Dondossola 2019 | Dondossola D et al. Human red blood cells as oxygen carriers to improve ex-situ liver perfusion in a rat model. J Clin Med 8:1918 | 31717387 | data |
| Dondossola 2024 | Dondossola D et al. Twelve-hour normothermic liver perfusion in a rat model. Sci Rep 14:6040 | 38472309 | data |
| Evankovich 2010 | Evankovich J et al. High mobility group box 1 release from hepatocytes during ischemia and reperfusion injury is mediated by decreased histone deacetylase activity. J Biol Chem 285:39888-97 | 20937823 | context |
| Fujita 1993 | Fujita S et al. Isolated perfusion of rat livers: effect of temperature on O2 consumption, enzyme release, energy store, and morphology. Nihon Geka Hokan 62:58-70 | 8239863 | context |
| Grote 1977 | Grote J et al. Oxygen diffusivity in tumor tissue (DS-carcinosarcoma) under temperature conditions within the range of 20-40 degC. Pflugers Arch 372:37-42 | 563582 | value |
| Haque 2020 | Haque O et al. Twenty-four hour ex-vivo normothermic machine perfusion in rat livers. Technology 8:27-36 | 34307768 | context |
| Izamis 2005 | Izamis ML et al. Meeting the oxygen requirements of an isolated perfused rat liver. AIChE annual meeting 2005, abstract 428n | - | context |
| Izamis 2013 | Izamis ML et al. Resuscitation of ischemic donor livers with normothermic machine perfusion: a metabolic flux analysis of treatment in rats. PLoS One 8:e69758 | 23922793 | data |
| Jourdan 2004 | Jourdan M et al. Effect of aging on liver functions: an experimental study in a perfused rat liver model. Exp Gerontol 39:1341-6 | 15489057 | context |
| Jungermann 2000 | Jungermann K, Kietzmann T. Oxygen: modulator of metabolic zonation and disease of the liver. Hepatology 31:255-60 | 10655244 | context |
| Kassissia 1992 | Kassissia I et al. Flow-limited tracer oxygen distribution in the isolated perfused rat liver: effects of temperature and hematocrit. Hepatology 16:763-75 | 1505920 | value |
| Kim 2023 | Kim J et al. Prolonged warm ischemia time increases mitogen-activated protein kinase activity and decreases perfusate cytokine levels in ex vivo rat liver machine perfusion. Front Transplant 2:1215182 | 38993858 | context |
| Kinnula 1978 | Kinnula VL, Hassinen I. Effect of chronic hypoxia on hepatic triacylglycerol concentration and mitochondrial fatty acid oxidizing capacity in liver and heart. Acta Physiol Scand 102:64-73 | 626089 | value |
| Krebs 1969 | Krebs HA et al. Rates of ketone-body formation in the perfused rat liver. Biochem J 112:595-600 | 5822063 | value |
| Krell 1984 | Krell H et al. Bile secretion in hemoglobin-free perfused rat liver. Hoppe Seylers Z Physiol Chem 365:1115-22 | 6500518 | context |
| Le Couteur 1994 | Le Couteur DG et al. The effects of aging and nutritional state on hypoxia-reoxygenation injury in the perfused rat liver. Transplantation 58:531-6 | 8091478 | context |
| Lemasters 1983 | Lemasters JJ et al. Cell surface changes and enzyme release during hypoxia and reoxygenation in the isolated, perfused rat liver. J Cell Biol 97:778-86 | 6684126 | context |
| Lemasters 1987 | Lemasters JJ et al. Blebbing, free Ca2+ and mitochondrial membrane potential preceding cell death in hepatocytes. Nature 325:78-81 | 3099216 | context |
| Li 2022 | Li B et al. Application of polymerized porcine hemoglobin in the ex vivo normothermic machine perfusion of rat livers. Front Bioeng Biotechnol 10:1072950 | 36686244 | context |
| Liu 2011a | Liu A et al. HMGB1 translocation and expression is caused by warm ischemia reperfusion injury, but not by partial hepatectomy in rats. Exp Mol Pathol 91:425-31 | 21640719 | context |
| Liu 2011b | Liu A et al. HMGB1 in ischemic and non-ischemic liver after selective warm ischemia/reperfusion in rat. Histochem Cell Biol 135:443-52 | 21431875 | context |
| Ly 2025 | Ly M et al. Development of a protocol for long-term ex vivo normothermic machine perfusion of rodent livers. Artif Organs 49:1394-1404 | 40386942 | value |
| Lü 2005 | Lü P et al. Gender differences in hepatic ischemic reperfusion injury in rats are associated with endothelial cell nitric oxide synthase-derived nitric oxide. World J Gastroenterol 11:3441-5 | 15948251 | context |
| MacDougall 1967 | MacDougall JD, McCabe M. Diffusion coefficient of oxygen through tissues. Nature 215:1173-4 | 6061810 | context |
| Marotto 1988 | Marotto ME et al. Early midzonal cell death during low-flow hypoxia in the isolated, perfused rat liver: protection by allopurinol. Hepatology 8:585-90 | 3371875 | context |
| Matsumura 1983 | Matsumura T, Thurman RG. Measuring rates of O2 uptake in periportal and pericentral regions of liver lobule: stop-flow experiments with perfused liver. Am J Physiol 244:G656-9 | 6859274 | context |
| Mojoudi 2024 | Mojoudi M et al. Anti-apoptotic treatment of warm ischemic male rat livers in machine perfusion improves symptoms of ischemia-reperfusion injury. Heliyon 10:e29519 | 38660283 | context |
| Monte 1993 | Monte MJ et al. Effects of selective zonal injury on bile acid-induced bile flow in the isolated rat liver. Am J Physiol 264:G1103-11 | 8333538 | value |
| Muth 2025 | Muth V et al. Quality assessment by bile composition in normothermic machine perfusion of rat livers. Tissue Eng Part A 31:244-254 | 38832856 | context |
| Nováková 1976 | Nováková V. The evaluation of synthetic oxygen carriers by perfusion of isolated rat liver. Acta Physiol Scand 98:433-9 | 136866 | context |
| Nösser 2020 | Nösser M et al. Development of a rat liver machine perfusion system for normothermic and subnormothermic conditions. Tissue Eng Part A 26:57-65 | 31364485 | data |
| Pietsch 2026 | Pietsch AS et al. Impact of donor age and prolonged warm ischemia in normothermic machine perfusion of rat livers. Tissue Eng Part A 32:755-767 | 41742696 | context |
| Poupon 1988 | Poupon R et al. Hepatic transport of bile acids in the isolated perfused rat liver. Structure-kinetic relationship. Biochem Pharmacol 37:209-12 | 3342077 | value |
| Quatrini 1993 | Quatrini U et al. Oxygen-haemoglobin dissociation curve in hypoxic rats of first or second generation. Clin Exp Pharmacol Physiol 20:269-74 | 8485927 | value |
| Reichen 1976 | Reichen J, Paumgartner G. Uptake of bile acids by perfused rat liver. Am J Physiol 231:734-42 | 788526 | value |
| Riedel 1983 | Riedel GL et al. Effects of hematocrit on oxygenation of the isolated perfused rat liver. Am J Physiol 245:G769-74 | 6660298 | context |
| Scaffidi 2002 | Scaffidi P et al. Release of chromatin protein HMGB1 by necrotic cells triggers inflammation. Nature 418:191-5 | 12110890 | context |
| Sohlenius-Sternbeck 2006 | Sohlenius-Sternbeck AK. Determination of the hepatocellularity number for human, dog, rabbit, rat and mouse livers. Toxicol In Vitro 20:1582-6 | 16930941 | context |
| Soric 2007 | Soric S et al. Impact of female sex hormones on liver tissue lactic acidosis during ischemia. Transplantation 84:763-70 | 17893610 | context |
| Suematsu 1992 | Suematsu M et al. Topographic dissociation between mitochondrial dysfunction and cell death during low-flow hypoxia in perfused rat liver. Lab Invest 67:434-42 | 1434527 | context |
| Sugano 1978 | Sugano T et al. Biochemical and ultrastructural evaluation of isolated rat liver systems perfused with a hemoglobin-free medium. J Biochem 83:995-1007 | 659397 | context |
| Tolboom 2009 | Tolboom H et al. Recovery of warm ischemic rat liver grafts by normothermic extracorporeal perfusion. Transplantation 87:170-7 | 19155970 | data |
| Trocha 2007 | Trocha M et al. Effect of aging process on liver function in extracorporeal rat liver perfusion. Hepatogastroenterology 54:1207-11 | 17629071 | context |
| Tsung 2005 | Tsung A et al. The nuclear factor HMGB1 mediates hepatic injury after murine liver ischemia-reperfusion. J Exp Med 201:1135-43 | 15795240 | context |
| Tsung 2007 | Tsung A et al. HMGB1 release induced by liver ischemia involves Toll-like receptor 4 dependent reactive oxygen species production and calcium-mediated signaling. J Exp Med 204:2913-23 | 17984303 | context |
| Vairetti 2008 | Vairetti M et al. Correlation between the liver temperature employed during machine perfusion and reperfusion damage: role of Ca2+. Liver Transpl 14:494-503 | 18383108 | context |
| Zimmer 2024 | Zimmer M et al. Distinctive protein expression in elderly livers in a Sprague-Dawley rat model of normothermic ex vivo liver machine perfusion. Eur J Med Res 29:361 | 38992689 | context |
| Zimmerli 1989 | Zimmerli B et al. Multispecificity of Na+-dependent taurocholate uptake in basolateral (sinusoidal) rat liver plasma membrane vesicles. J Pharmacol Exp Ther 250:301-8 | 2746502 | value |
