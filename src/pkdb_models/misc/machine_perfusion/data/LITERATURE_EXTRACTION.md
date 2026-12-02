# Extraction of rat liver machine perfusion studies (2026-11-10)

Tables in the 27-column format of `pkdb_models/misc/machine_perfusion/data`, per study in `<StudyKey>/` with `notes.md`; downloads in `downloads/`, scripts in `scripts/`.

| study | DOI | values | content | varies |
|---|---|---|---|---|
| Dondossola2024 | 10.1038/s41598-024-56433-3 | 187 (5 tables) | O2 delivery and uptake 0-12 h, lactate (digitized); in/outflow blood gases, K, glucose, lactate at 0, 4, 12 h (Supp Table 1); bile, ALT and LDH per g, ATP, liver weight | duration 4 vs 12 h; Oxyglobin 5.5 g/dl, 37 degC, 30 ml/min |
| Haque2020 | 10.1142/s2339547820500028 | 60 (4 tables) | AST, ALT, resistance, K, pO2 difference (mmHg), lactate, pH, glucose at 2-24 h | acellular, 37 degC, 25-30 ml/min, perfusate change at 12 h |
| Ly2025 | 10.1111/aor.15024 | 209 (6 tables) | per graft O2 uptake ml/min/g, bile, lactate, glucose 2.5-72 h; acellular vs pRBC (Table 2); oxygenators; ATP | carrier, oxygenator, duration; 15 min WIT, 1.6-1.7 ml/min/g |
| Zimmer2024 | 10.1186/s40001-024-01961-x | 148 (Supp Table 2) | ALT, AST, LDH, lactate, pH, K, glucose, HCO3, Hb, Hct, arterial/venous pO2 at 0, 3, 6 h; hourly bile | age 3 vs 12 months; rat RBC Hct 15 %, dual vessel |
| Nosser2020 | 10.1089/ten.tea.2019.0152 | 8 (abstract) | K at 12 h with and without dialysis, bile normo vs subnormothermic | abstract only |
| Vairetti2008 | 10.1002/lt.21421 | 0 | design only (abstract) | temperature 4-37 degC |
| Bornemann2026 | 10.1177/19373341261466924 | 0 | design only (abstract) | hematocrit 10-28 % |
| Muth2025 | 10.1089/ten.tea.2024.0048 | 0 | design only (abstract) | perfusate, warm ischemia |

PDFs needed: Nösser 2020, Vairetti 2008, Bornemann 2026, Muth 2025 (publisher sites behind a Cloudflare challenge, not worked around); optionally the Haque 2020 supplement.

Errors in the sources, kept as published and flagged in `comments`: Haque 2020 glucose printed in mmol/l but in mg/dl, "O2 consumption" is a pO2 difference; Ly 2025 threshold line and oxygenator labels; Zimmer 2024 ALT of the age groups swapped in the text, units of LDH, urea and Hb; Dondossola 2024 Supp Fig 3 legend (AST for ALT), one SD of 2 probably 0.2.

Further rat studies named by the review (Bickaite-Bausiene 2026, 10.3748/wjg.v32.i9.111199): temperature: Tolboom 2012, Ferrigno 2015 (open access), Olschewski 2010, Scheuermann 2019, Westerkamp 2015, Carbonell 2016, Berardo 2017, Yamada 2020, Martins 2019, von Horn 2020, 2022, 2024, Schlegel 2014; carrier or hematocrit: Jennings 2022 (open access), Tolboom 2007, Perk 2012, Gassner 2019, Op den Dries 2016, Bruinsma 2013.
