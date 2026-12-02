# Vairetti2008

Vairetti M, Ferrigno A, Rizzo V, Boncompagni E, Carraro A, Gringeri E, Milanesi G, Barni S, Freitas I, Cillo U. Correlation between the liver temperature employed during machine perfusion and reperfusion damage: role of Ca2+. Liver Transpl 2008;14(4):494-503. DOI 10.1002/lt.21421, PMID 18383108.

Read: the publisher PDF provided by the user (copy in `downloads/Vairetti2008_pdf/`). Figures 1 to 3 are embedded grayscale images of 600 px width (120 ppi), extracted with pdfimages.

## Design

- Animals: male Wistar rats, 250 to 300 g; pentobarbital, 250 U heparin; bile duct and portal vein (16 G) cannulated; washout with oxygenated KH (2.5 mM CaCl2, 20 mM HEPES, 5 mM glucose, 5 mM N-acetylcysteine, pH 7.4) at 4 ml/min/g. No warm ischemia, no cold ischemia before MP (the liver went from the washout to the machine). Liver weight not reported.
- Machine perfusion (MP): 6 h, recirculating, 200 ml KH medium, roller pump, oxygenated at 600 to 650 mmHg O2, heat exchanger, outflow free via the suprahepatic vena cava into the chamber, portal pressure by water column. Portal vein only. No oxygen carrier at any temperature. No dialysis. The flow during MP is not stated.
- Temperature series (Tables 1, 2): MP at 4, 10, 20, 25, 30, 37 degC with KH 2.5 mM CaCl2, n = 5 each.
- Calcium series (Figures 1 to 3): MP at 20 degC with KH 2.5, 1.25 or 0.25 mM CaCl2, and 2.5 mM + ruthenium red 10 uM; control cold storage in Celsior at 4 degC for 6 h; n = 4 to 6. The calcium levels were varied only at 20 degC, not at the other temperatures.
- Reperfusion: KH, 2 h at 37 degC, flow 1 ml/min/g increased to 4 ml/min/g over 5 min, pressure by gravity.
- Sampling: effluent perfusate for LDH (release rate, mU/min/g) and AST (mU/ml), bile collected in a graduated tube; tissue ATP at the end of reperfusion.
- Statistics: mean +- SE.
- Oxygen uptake was not measured; the Discussion cites Fujita 1993 for an O2 requirement of "0.7 and 2.5 nmol/minute/g" at 20 and 37 degC (the unit is off by about 1000: rat liver uses about 2 umol/min/g at 37 degC).

## Results usable for a model

| quantity | groups | where | dispersion | table |
|---|---|---|---|---|
| AST, LDH release, bile, bile gamma-GT, bile LDH after 6 h MP | 6 temperatures | Table 1 | mean +- SE, n = 5 | Tab1 |
| the same at the end of reperfusion | 6 temperatures | Table 2 | mean +- SE, n = 5 | Tab2 |
| AST and LDH during MP (0 to 6 h, every 0.5 h) | 2.5, 1.25, 0.25 mM, 2.5 mM + RR at 20 degC | Figure 1A, read by eye | mean (SEM not read) | Fig1 |
| AST and LDH during reperfusion (0 to 120 min) | the 4 MP groups and cold storage | Figure 1B, read by eye | mean | Fig1 |
| bile flow during MP (0.5 to 6 h) and reperfusion (30 to 120 min) | 3 Ca levels (+ cold storage in reperfusion) | Figure 2A, read by eye | mean | Fig2 |
| bile gamma-GT and LDH at the end of reperfusion | 3 Ca levels, cold storage | Figure 2B, bars | mean +- SE | Fig2 |
| tissue ATP at the end of reperfusion (nmol/mg protein) | 5 groups | Figure 3, bars | mean +- SE | Fig3 |
| AST values of the text, perfusate pO2, reperfusion flow | | Results, Methods | mean +- SE | Text |

## Digitization

The time courses (black open/filled circles, diamonds, triangles, crosses at 120 ppi) overlap too much for automatic marker detection: they were read by eye at 4x against an overlaid value grid (`scripts/gridzoom.py`, lines every 0.5 mU/ml for AST, 0.2 for LDH, 0.005 and 0.01 ul/min/g for bile) calibrated on the tick marks; the x positions are the Excel category centres. Precision about +-0.15 mU/ml (AST MP, 13.9 px/unit), +-0.3 mU/ml (AST reperfusion, 4.2 px/unit), +-0.05 mU/min/g (LDH), +-0.003 ul/min/g (bile). SEM bars were not read for the time courses. The bars of Figures 2B and 3 were measured from column profiles (bar top, cap row). Checks: AST at 6 h MP 8.5 (1.25 mM) and 10.75 (0.25 mM) vs 8.9 +- 1.5 and 10.1 +- 0.8 in the text; end of reperfusion 20.5 and 17.1 vs 20.5 +- 3 and 17.9 +- 2; 2.5 mM at 20 degC: AST 15.55 at 6 h MP vs 14.8 (Table 1), 40.2 vs 42 (Table 2), LDH 12.04 vs 12 (Table 2); gamma-GT 29.9 vs 30 +- 7.

## Remarks on the source

- The abstract names only 1.25 and 2.5 mM CaCl2; the Methods and Figures 1 to 3 also have 0.25 mM.
- Bile is printed in "uL" in Tables 1 and 2, while the Methods define it per g of liver; Figure 2A (ul/min/g) integrated over 6 h of MP (about 40 ul/g) and 2 h of reperfusion (about 47 ul/g) matches the tables at 20 degC, so the table values are ul/g.
- Text: "AST: 10.8 +- 1.2 and 11.3 +- 10.9" (Table 1: 11.3 +- 0.9); gamma-GT "78 +- 4" and "30 +- 7" vs Table 2 "78 +- 11" and "30 +- 8".
- Tables state n = 5, the Data Analysis 4 to 6.
- The flow during MP is not given (only washout 4 ml/min/g and reperfusion 1 to 4 ml/min/g).
