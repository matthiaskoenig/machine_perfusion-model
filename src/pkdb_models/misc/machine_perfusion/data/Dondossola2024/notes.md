# Dondossola2024

Dondossola D, Lonati C, Battistin M, Vivona L, Zanella A, Maggioni M, Vaira V, Zizmare L, Trautwein C, Schlegel A, Gatti S. Twelve-hour normothermic liver perfusion in a rat model: characterization of the changes in the ex-situ bio-molecular phenotype and metabolism. Sci Rep 2024;14:6040. DOI 10.1038/s41598-024-56433-3, PMID 38472309, PMC10933381 (open access, CC BY).

Read: full text (Europe PMC JATS XML), Supplementary Information (docx from static-content.springer.com: Supplementary Methods, Tables S1 to S3, Figures S1 to S9), figures as full-size PNG from media.springernature.com.

## Design

- Animals: adult male Sprague-Dawley rats, 354 +- 55 g. Groups (n = 5 each): Native (procured, not perfused), NMP4h, NMP12h.
- Procurement: in situ cold flush with Celsior at 4 degC, procurement as in refs 17, 18 (Dondossola 2019 protocol). No warm ischemia (heart-beating donor). Cold ischemia time not stated in this paper.
- Liver weight: at the end 14.2 +- 1.9 g (NMP4h), 15.1 +- 1.9 g (NMP12h); loss during NMP 0.9 +- 0.5 and 0.6 +- 0.5 g.
- Perfusate: 120 ml = 46.2 ml Oxyglobin (bovine acellular Hb, 13 g/dl stock, 5 g/dl final) + 44.3 ml Williams E + 24 ml human albumin 20 % (4 g/dl) + pen/strep, L-glutamine (0.292 mg/ml), insulin (2.4 ml of 100 U/ml), N-acetylcysteine 0.5 mg/ml, sodium taurocholate 0.2 mg/ml (Supplementary Table 2). Measured Hb 5.2 to 5.6 g/dl, met-Oxyglobin 14 % at priming rising to about 30 %. No erythrocytes, hematocrit 0.
- Volume: 20 ml removed in the first 5 min (wash-out), then 100 ml kept constant with continuous exchange of 20 ml/h (suction and reinfusion pumps). Lactate is infused with the fresh perfusate, 7.99 mmol/h as stated in the Figure 1 legend.
- Circuit: roller pump, Micro-1 rat membrane oxygenator, gas 50 % O2 / 5 % CO2 at 200 ml/min, bubble trap with heating coil, glass reservoir. Recirculating, with the continuous exchange. No dialysis.
- Vessels and flow: portal vein only (16 G), outflow through the vena cava; target portal flow 30 ml/min, max portal pressure 9 mmHg; about 2 ml/min/g at 15 g liver (computed here, not in the paper). Portal pressure about 7 mmHg, resistance about 0.24 mmHg/(ml/min) (Supplementary Figure 1, not tabulated).
- Temperature: 40 min rewarming phase (flow and temperature raised every 5 min), then 37 degC for 4 or 12 h (time 0 = normothermia reached).
- Sampling: perfusate hourly, pre-liver (inflow) and post-liver (inferior vena cava), ABL 800/825 blood gas analyzer; biomarkers at wash-out, 1, 4, 8, 12 h; bile hourly in pre-weighed tubes with vaseline oil; biopsies at the end.
- DO2 and VO2 (Supplementary Methods): C = 1.34 x Hb x HbO2 + 0.003 x pO2 (ml/dl); DO2 = Cpre x flow / 100; VO2 = (Cpre - Cpost) x flow / 100, in ml/min (absolute, not per g).
- Statistics: "mean +- SD or SEM"; the figures of interest (1A, 1B, S3) do not say which.

## Results usable for a model

| quantity | groups, times | where | dispersion | table |
|---|---|---|---|---|
| DO2 (ml/min) | NMP12h 0 to 12 h, NMP4h 0 to 4 h | Fig 1A, digitized | not stated, taken as SD | Fig1 |
| VO2 (ml/min) | same | Fig 1A, digitized | not stated, taken as SD | Fig1 |
| perfusate lactate (mmol/l) | NMP12h 0 to 12 h hourly, NMP4h 0 to 4 h | Fig 1B, digitized | not stated, taken as SD | Fig1 |
| pH, pCO2, pO2, Hb, met-Oxyglobin, K, Na, glucose, lactate, BE, HCO3, pre- and post-liver | priming, 4 h, 12 h | Supplementary Table 1 | mean +- SD | TabS1 |
| bile total, bile rate, liver weight, met-Oxyglobin, lactate and glucose uptake ratios | end of NMP | Results text | +- not stated | Text |
| bile pH, HCO3, glucose, lactate | end of NMP | Table 1 | +- not stated | Text |
| final K, mean HCO3, mean pH | over NMP | Supplementary results | +- not stated | Text |
| ARG1, GSTalpha, 5'NT, SDH released per g | wash-out, 4 h, 12 h | Table 2 (image) | mean +- SEM | Text |
| ALT, LDH released per g liver (U/g) | 0, 1, 4, 8, 12 h | Supplementary Figure 3A, 3B, digitized | not stated | FigS3 |
| tissue ATP (pmol/mg wet tissue) | native, end of NMP4h, NMP12h | Figure 4A, digitized | mean +- SEM | Fig4A |

Not extracted: adenylate kinase and CK18 (Fig 1C, D, arbitrary units), 8-OHdG, MDA, NAD+/NADH (Fig 3), metabolomics (Fig 4B to F), Suzuki score and Ki67 (Fig 2), urea (Supp Fig 3C), glucose time course (Supp Fig 2), portal pressure/resistance (Supp Fig 1).

## Digitization

`scripts/figpoints.py` with the specs in `work/specs/dond_*.json`: filled markers found by binary erosion of the marker colour with a disk (removes lines and bars), open markers as a white disk enclosed by the colour; the value is the centroid against a linear fit of the y tick marks (found as dark runs left of the axis). Error bars: followed along the marker column to the cap, the cap row taken. Scales: Fig 1A 257.0 px per ml/min (about +-0.006 ml/min per 1.5 px), Fig 1B 73.47 px per mmol/l, Supp Fig 3A 116.9 px per U/g, 3B 13.12 px per U/g, Fig 4A 0.287 px per pmol/mg. Where two groups overlap, the bar of the uncovered side was used and the pairs of caps were assigned by symmetry around the marker (noted in `comments`). At 0 h of Fig 1B both lactate markers coincide (5.02 mmol/l); the two error bars (+-0.75, +-0.42) cannot be assigned, so the SD is empty.

From the digitized values the extraction VO2/DO2 falls from about 0.78 at 0 h to about 0.57 at 4 h and 0.49 at 12 h (NMP12h); the outflow pO2 of Supplementary Table 1 (39 to 58 mmHg) is consistent with a largely desaturated outflow. The paper gives no saturations, so the DO2/VO2 of Fig 1A cannot be recomputed from the tables.

## Remarks on the source

- Supplementary Figure 3 legend: "U/g for AST and LDH", the panel is ALT.
- Supplementary Table 1: K+ of NMP12h 12 h post printed "4.8±2" (likely 0.2); NMP4h priming printed "3. 6".
- Table 1: glucose bile/perfusate of NMP12h printed "0.13 ± 0.8".
- No erythrocytes: the oxygen carrier is acellular Oxyglobin at 5 g/dl with about 30 % met-form, so the carrier capacity is far lower than blood.
