# Ly2025

Ly M, Babekuhl D, Niu A, Yousif P, Wang C, Lau NS, Gorrell MD, McCaughan GW, Crawford M, Pulitano C. Development of a Protocol for Long-Term Ex Vivo Normothermic Machine Perfusion of Rodent Livers. Artif Organs 2025;49(9):1394-1404. DOI 10.1111/aor.15024, PMID 40386942, PMC12548313 (open access).

Read: full text (Europe PMC JATS XML), figures from the NCBI CDN (709 px wide, 96 dpi), Data S1 (Supporting Methods and Data, docx, from the Europe PMC supplementaryFiles REST endpoint; the equations as Office math). Wiley pages are behind a Cloudflare check (not used).

## Design

- Animals: male Wistar rats, 380 to 560 g. Development phase n = 20 (RX1 to RX20; 6 acellular, 14 pRBC perfusates, Supplementary Table 2), validation phase n = 5 (RX21 to RX25). Liver weights not given.
- Donor: DCD model, heparin 50 IU, aortic clamp, 15 min warm ischemia, aortic flush with 40 ml cold saline, portal vein cannula 1.2 mm, bile duct 24 G; cold storage in saline at 4 degC until the perfusate was ready (validation: median cold ischemia 75 min, IQR 38 to 86), flush with 40 ml room temperature saline before reperfusion.
- Perfusate (final protocol): 150 ml Gelofusine + 50 ml Williams E + 100 ml human packed red cells (pRBC) + 20 mg enoxaparin, 1 mg dexamethasone, amino acids, multivitamins, lipid emulsion, 400 mg cefazolin; pRBC added to keep Hb > 60 g/l (hematocrit not reported); volume 250 to 300 ml. Development: acellular perfusates (Williams E or DMEM, albumin).
- Infusions: glucagon (titrated to SVR, glucose, lactate), insulin, dexamethasone, taurocholic acid, amino acids, L-glutamine; 10 % glucose as needed.
- Dialysis: high-flux filter (Polyflux), Hemosol modified with cefazolin and glucose (11.7 mmol/l), dialysate lactate 3.0 mmol/l, KCl added after 1 to 2.5 h; transmembrane pressure for fluid balance.
- Oxygenator: 12 m silicone tubing (3 mm ID, 0.4 mm wall) in a gas chamber (oxygenator D); automated O2/air/CO2 mixer with set points PaO2 200 mmHg, pH 7.25; in-line CDI500 monitor.
- Vessels and flow: portal vein only; 1.6 to 1.7 ml/min/g (validation; development goals 1.8 to 3 ml/min/g); recirculating; 37 degC; 72 h (longest 107 h).
- Sampling: blood gas throughout (RapidPoint 500); oxygen consumption at 2.5, 12, 24, 36, 48, 60, 72 h; biochemistry at 0, 2.5, 24, 48, 72 h; biopsies (ATP) at 48 and 72 h; bile under mineral oil.
- Oxygen consumption (Data S1): (1.34 x Hb/10 x delta saturation + 0.00314 x delta PaO2) / 100 with flow and liver weight, in ml O2/min/g (the printed fraction reads "100 x g-liver x flow" in the denominator, a typesetting slip; the unit is per g). Perfusate oxygen content "DO2" = (1.34 x Hb/10 x saturation + 0.00314 x PaO2)/100 in ml O2/ml.
- Statistics: median (IQR); individual grafts in the figures. Hemolysis made AST, ALT, LDH unusable (Discussion).

## Results usable for a model

| quantity | where | dispersion | table |
|---|---|---|---|
| SVR, oxygen consumption, bile, acellular vs pRBC, 2.5, 12, 24 h | Table 2 | median (IQR in comments) | Tab2 |
| perfusate O2 content and PaO2 at 1 and 2.5 h for 3 oxygenators | Table 3 | median (IQR) | Tab3 |
| SVR, oxygen consumption, bile rate, lactate, glucose per graft at 72 h | Table 4 | individual | Tab4 |
| oxygen consumption and bile rate per graft, 2.5 to 72 h (35 points each) | Figure 4B, 4C, digitized | individual | Fig4 |
| lactate and glucose per graft, 2.5 to 72 h | Figure 5A, 5B, digitized | individual | Fig5 |
| median SVR, bile, oxygen consumption, ATP (48, 72 h, native), cold ischemia, perfusate pH before/after dialysis | Results, Abstract | median (IQR) / mean | Text |

Not extracted: SVR per graft (Figure 4A), pH and PaO2 with automated vs manual control (Figure 3), bile pH and glucose (Figure 6), bile bilirubin/GGT/LDH and perfusate Hb/free Hb (Supplementary Figures 4, 6, images in the docx), survival curves (Figure 2).

## Digitization

ggplot facets on a grey background; the y calibration from the white major/minor gridlines and the axis labels of each facet row, the x calibration from the vertical gridlines (6 h apart) of each facet. Markers: erosion of the facet colour with a 3 px disk; markers on the red dashed threshold line are found with the red pixels as wildcard (and at least 12 marker-coloured pixels around the core) or, where they still fail, from the column profile of the marker edge (noted in `comments`); overlapping markers near 70 to 72 h were separated by column profiles. Scales: Fig 4B 16.5 px per 0.01 ml/min/g, 4C 1.80 px per ul/h/g, 5A 28.3 px per mmol/l, 5B 16.1 px per mmol/l. Times of Fig 4 snapped to the stated sampling times; times of Fig 5 read from the x position (irregular sampling). Check against Table 4 at 72 h: oxygen consumption 0.062/0.094/0.079/0.073/0.084 (digitized 0.0619/0.0942/0.0788/0.0732/0.0839), bile 9.2/8.6/7.9/7.5/44.1 (9.2/8.6/7.6/7.5/44.2), lactate 3.51/3.54/2.05/3.4/1.06 (3.51/3.55/2.08/3.46/1.07), glucose 13.7/12.3/12.6/11.3/12.3 (13.74/12.34/12.65/11.26/12.31).

## Remarks on the source

- Figure 5A draws the lactate threshold at 2.5 mmol/l; the legend, Table 1 and the text give 3.0 mmol/l.
- Table 3 labels the 12 m silicone oxygenator "Oxygenator C (Silicone 12 M)", the text calls it D; the text's B vs D comparison (PaO2 58.9 vs 187.9 mmHg at 1 h) does not match the table's medians (49 vs 184), presumably means.
- Table 1 and the Results write the viability criterion as "> 0.03 mLO2/mL/g-liver" or "mLO2/mL/min/g-liver"; the unit of the measurements is ml O2/min/g.
- The text refers to bile production as Figure 4B and oxygen consumption as 4C; the figure and its legend have B oxygen consumption, C bile.
- ATP at 72 h: the median is written "nmol ATP/mg liver", the IQR "nmol ATP/mg protein"; native tissue is called a "mean" with a range.
- Table 2 gives no unit for oxygen consumption (the Results: mLO2/min/g-liver) and no n per time.
