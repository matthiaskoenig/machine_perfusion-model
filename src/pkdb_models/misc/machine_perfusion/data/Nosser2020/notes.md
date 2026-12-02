# Nosser2020

Nösser M, Gassner JMGV, Moosburner S, Wyrwal D, Claussen F, Hillebrandt KH, Horner R, Tang P, Reutzel-Selke A, Polenz D, Arsenic R, Pratschke J, Sauer IM, Raschzok N. Development of a Rat Liver Machine Perfusion System for Normothermic and Subnormothermic Conditions. Tissue Eng Part A 2020;26(1-2):57-65. DOI 10.1089/ten.tea.2019.0152, PMID 31364485.

Read: the PDF provided by the user (copy in `downloads/Nosser2020_pdf/`). It is the "Just Accepted" manuscript (32 pages, before copyediting; "The final published version may differ"). Figure 4 is an embedded image of 652 x 1100 px.

## Design

- Animals: male Wistar rats (Charité FEM), 398.87 +- 133.12 g; liver 14.15 +- 2.66 g. Procurement as Gassner et al.: PV (16 G), IHCV and bile duct cannulated in situ, heparinized whole blood collected for the perfusate, aortic flush with 20 ml ice-cold HTK; no warm ischemia; cold ischemia (HTK flush to connection) 81.71 +- 28.44 min; flush with 20 ml Ringer via the PV before perfusion.
- Perfusate: DMEM with pen/strep 100 ug/ml, Ala-Gln 4 mM, insulin 1 uM, glucagon 14 ng/ml, dexamethasone 1 uM. Set-up A cell-free; B to D: rat RBC (centrifuged whole blood, buffy coat removed) suspended in DMEM with 500 IU heparin and rat plasma to 10 % of the volume.
- Set-ups (Table 1, each N = 4; B and C have the subgroups 1 = 21 degC, 2 = 37 degC):

| set-up | temperature | volume | RBC / hematocrit | dialysis | control | duration | oxygenator |
|---|---|---|---|---|---|---|---|
| A | 21 degC | 250 ml | none | none | pressure 5.0 mmHg | 6 h | Sorin 'Kids' 0.22 m2, 31 ml priming |
| B1 / B2 | 21 / 37 degC | 80 ml | 8 ml RBC, Hct 6.7 (IQR 2.5) | none | flow 1.0 ml/g/min | 12 h | Sorin 'Kids' |
| C1 / C2 | 21 / 37 degC | 100 ml | 14 ml RBC, Hct 13.6 (IQR 2.5) | Fresenius FX paed 0.2 m2, dialysate = perfusate medium, renewed after 6 h | flow 1.0 ml/g/min | 12 h | Sorin 'Kids' |
| D | 37 degC | 50 ml (40 ml medium + 10 ml RBC) | Hct 14 (IQR 2.4) | Spectrum 115 cm2, 30 kDa; dialysate Ci-Ca K2 (low K) | flow 1.0 ml/g/min | 6 h | Radnoti silicone tube, 10 ml |

- Circuit: glass chamber that is also the reservoir, peristaltic pump, oxygenator with 95 % O2 / 5 % CO2 (DASGIP), bubble trap; recirculating; dialysis circuit 10 ml/min on both sides; incubator at 21 or 37 degC. Inflow portal vein only, outflow IHCV. Heparin: 500 IE bolus at 6 h (B, C), 500 IE/h (D).
- Oxygen: PV inflow pO2 at the start 441.17 +- 114.68 mmHg (all set-ups). No outflow pO2, no oxygen uptake reported (the BGA was sampled pre- and post-hepatic, but only pH and K are shown).
- Sampling: BGA and laboratory every 3 h (A hourly); ALT from the IHCV; bile gravimetrically, hourly (A) or cumulative per 3 h interval (B to D).
- Statistics: median (IQR), Kruskal-Wallis.

## Results usable for a model

| quantity | where | dispersion | table |
|---|---|---|---|
| ALT (U/l per ml perfusate), portal pressure, bile (mg/h/g), K, pH of the 6 set-ups at 0, 3, 6, 9, 12 h | Figure 4A to E, read by eye | median (some lower IQR ends in comments) | Fig4 |
| the medians/IQRs of the Results and the abstract (bile, ALT, K, pH, hematocrit), inflow pO2, weights, cold ischemia | Results, Abstract, Methods | median (IQR width) or mean +- SD | Text |

No lactate, no AST/LDH, no oxygen uptake, no pO2 time course.

## Digitization

Figure 4 has six series in colour with half-filled markers (about 9 px) at 3 h steps, overlapping strongly near the x axis. Calibration from the tick marks of each panel (ALT 3.05 px per U/l/ml, pressure 27.1 px per mmHg, bile 4.88 px per mg/h/g, K 12.2 px per mmol/l, pH 122 px per unit). Colour blobs per series were located with `scripts/markerscan.py` / `scripts/colprobe.py` (A grey 140,138,136; B1 blue 60,130,198; B2 red 238,40,28; C1 light blue 115,206,245; C2 salmon 243,120,115; D black) and every median was read by eye at 4x against an overlaid value grid (`scripts/gridzoom.py`). IQR bars are mostly drawn downward only or hidden; the clear lower ends are in `comments`. Checks against the text: ALT 12 h B2 54.3 (54.3), B1 5.7 (5.7), C2 44.1 (44.0), C1 1.1 (1.2); ALT 6 h C2 16.6 vs 15.75 and D 6.0 vs 5.97 (abstract); bile 6 h B2 12.6 (12.39), B1 4.9 (4.99), A 9.2 (9.19); K D 6 h 4.2 (4.3); pH D 6 h 7.16 (7.17).

## Remarks on the source

- Potassium "after 12 hours" in the Results and abstract (NEVLP set-up B 16.2, set-up C SNEVLP 5.3 and NEVLP 6.2) are the 9 h values of Figure 4D; at 12 h the figure shows 14.0, 5.0 and 5.9.
- The abstract compares bile of "NEVLP" 18.52 with "SNEVLP" 0.4 mg/h/g: these are C2 (with dialysis) and B1 (without dialysis) at 12 h, not one set-up.
- The abstract's transaminases 15.75 vs 5.97 U/l/ml (100 vs 50 ml) are C2 and D at 6 h; the IQR of the 50 ml group (18.07) is three times its median.
- Results: pH of NEVLP set-up C at 6 h 7.66 (IQR 0.14); Figure 4E has 7.34 for C2 at 6 h. pH of set-up D 7.17 with an IQR of 0.96.
- Figure 4 is in the Just Accepted manuscript; the final version may differ.
