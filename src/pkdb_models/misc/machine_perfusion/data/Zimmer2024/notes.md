# Zimmer2024

Zimmer M, Hillebrandt KH, Roschke NN, Lippert S, Klein O, Nebrich G, Gassner JMGV, Strobl F, Pratschke J, Krenzien F, Sauer IM, Raschzok N, Moosburner S. Distinctive protein expression in elderly livers in a Sprague-Dawley rat model of normothermic ex vivo liver machine perfusion. Eur J Med Res 2024;29:361. DOI 10.1186/s40001-024-01961-x, PMID 38992689, PMC11238374 (open access, CC BY).

Read: full text (Europe PMC JATS XML), Supplementary Material 1 (PDF from static-content.springer.com: Supplementary Tables 1 and 2, Supplementary Methods). Supplementary Table 2 holds the medians and IQRs of every perfusion parameter, so Figures 2 and 3 (violin plots of the same data) were not digitized.

The Charité (Berlin) rat NMP system, the same group as Nösser 2020, Muth 2025 and Bornemann 2026; this paper's Supplementary Methods describe the system those papers use (Claussen 2020 dual-vessel setup).

## Design

- Animals: male Sprague-Dawley rats (Janvier), 3 months vs 12 months; 4 groups of n = 6 (3M and 12M static cold storage controls without perfusion, 3M|NMP and 12M|NMP). Perfused groups: body weight 538 (526-551) vs 749 (706-793) g, liver weight 17.2 (17.0-17.4) vs 20.2 (19.0-20.2) g (Supplementary Table 2).
- Procurement: isoflurane, buprenorphine, ketamine; bile duct cannulated; 500 IE heparin; aortic blood collection (for the perfusate); flush with 20 ml HTK at 4 degC via the aorta and 20 ml via the portal vein; warm ischemia (blood collection to cold flush) <= 5 min; cold storage in HTK at 4 degC, cold ischemia 52 (50-54) and 41 (38-43) min.
- Perfusate: 50 ml = 35.05 ml modified DMEM (1 g/l glucose, pyruvate, Ala-Gln, pen/strep, glucagon, insulin, heparin, dexamethasone, HEPES) + 10 ml rat erythrocytes + 5 ml rat plasma; plus 1000 IE heparin and 12 mM glycine (Supplementary Table 1). Measured hematocrit about 15 % (14.7 to 15.9), Hb about 4.8 g/dl (printed "mg/dl").
- Dialysis: 500 ml Ci-Ca K2 dialysate + glycine, countercurrent, 10 ml/min each side.
- Oxygenator: silicone membrane (Radnoti, 10 ml), 90 % O2 atmosphere; arterial pO2 435 to 478 mmHg, venous 37 to 44 mmHg.
- Vessels and flow: dual vessel. Total 1.2 ml/min/g liver; portal vein 1.0 ml/min/g, hepatic artery 0.2 ml/min/g (a second roller pump diverts it from the portal circuit); arterial pressure cutoff 110 mmHg with a 100 mg metamizole bolus; heparin 300 IE/h. Recirculating, priming volume 50 ml.
- Temperature 37 degC, 6 h.
- Sampling: arterial, venous and dialysate samples at 0, 3, 6 h (ABL800 FLEX blood gas; ALT, AST, LDH, bilirubin by the clinical laboratory); bile weighed and pH measured hourly; bile LDH at 1, 3, 6 h; pressures continuously.
- Statistics: median (IQR), Kruskal-Wallis.

## Results usable for a model

All from Supplementary Table 2 (median, IQR in `comments`, n = 6 per group), table `.Zimmer2024_TabS2.tsv`:
ALT, AST, LDH, urea (0, 3, 6 h); arterial and venous lactate (mg/dl); pH; K; glucose (mg/dl); HCO3; Hb; hematocrit; arterial and venous pO2 (0, 3, 6 h); bile LDH (1, 3, 6 h); hourly bile weight (mg, 1 to 6 h) and bile pH; portal and arterial pressure (hourly 0 to 6 h); body weight, liver weight, cold ischemia time. Not tabulated: sodium, chloride, calcium, bilirubin (at the detection limit), histology, proteomics.

## Remarks on the source

- Results text: "peak ALT at 226 U/l (3M|NMP vs. 12M|NMP: 272 U/l vs. 200 U/L)"; Supplementary Table 2 has 201 (3M|NMP) vs 272 (12M|NMP), i.e. the text swaps the groups (226 is the overall median).
- LDH: the text says "mean of 5,278 U/l"; this is the overall median of Supplementary Table 2, where the unit is printed "mg/dl".
- Urea is printed in "U/l" in the text and the table (a concentration, probably mg/dl); urea p = 0.036 in the text, 0.029 in the table.
- Hemoglobin printed "mg/dl", values fit g/dl.
- Body and liver weights in the text (530 vs 779 g, 16.9 vs 20.7 g) are of all animals of an age, the table's of the perfused groups.
- The tables keep the published units and say so in `comments`.
