# machine perfusion liver model
This archive provides the model of the rat liver in a normothermic machine perfusion (`machine_perfusion_liver`), the circuit of the rat liver NMP flow study (livers of rats after circulatory death perfused for 6 h at a portal flow of 1, 2 or 3 ml/min per g of liver, at 3 ml/min/g also with half of the 500 ml of perfusate, 250 ml, changed once at 3 h or twice at 2 h and 4 h; the reservoir holds 480 ml of it, the rest is in the tubing). The pump drives the perfusate from the reservoir through the membrane oxygenator into the portal vein, through the liver and back into the reservoir. The liver is a chain of 20 zones from periportal to pericentral, each a vascular space with its hepatocytes: glucose and oxygen uptake, glycogenolysis, glycolysis, lactate dehydrogenase, TCA cycle and oxidative phosphorylation, ATP use, the production of reactive oxygen species at low oxygen and their detoxification by glutathione, the export of lactate, the necrosis, a sustained energy failure under the signal of the damaged cells and the injury of the warm ischemia of the donor, with the release of ALT, AST, LDH and potassium into the perfusate, and the bile. The bicarbonate buffer acts at every site of the perfusate, and the rates depend on the temperature (Arrhenius). The model is built with the machine perfusion library of [pkpdsim](https://github.com/matthiaskoenig/pkpdsim) (`pkpdsim.perfusion`).

The model is distributed as [SBML](http://sbml.org). Every zone holds the cellular core as a submodel, so the model comes as the composed [`machine_perfusion_liver.xml`](./models/machine_perfusion_liver.xml) with the cell model it uses, [`machine_perfusion_liver_core.xml`](./models/machine_perfusion_liver_core.xml), and as the flat [`machine_perfusion_liver_flat.xml`](./models/machine_perfusion_liver_flat.xml), which is the one that is simulated, with its [model equations](./models/machine_perfusion_liver_flat.md) and its [antimony](./models/machine_perfusion_liver_flat.ant). Beside them are the liver in its circuit ([`machine_perfusion_liver_anatomy.svg`](./models/machine_perfusion_liver_anatomy.svg)) and the schematic of the circuit ([`machine_perfusion_liver.svg`](./models/machine_perfusion_liver.svg)), and the technical drawing of the setup ([`machine_perfusion_liver_setup.svg`](./models/machine_perfusion_liver_setup.svg)) with its knobs ([`machine_perfusion_liver_setup.json`](./models/machine_perfusion_liver_setup.json)), the control panel of the web app.

The model carries the adopted fit (`NMP`) of the study and of the oxygen uptake of three published rat liver perfusions (Izamis 2013, Claussen 2020, Dondossola 2019; the background and the references are in `LITERATURE.md` of the package). The circuit, the flows, the perfusate volume and the medium changes follow the protocol (Chen 2024); the constants of the cellular core, the glycogen and the fresh perfusate (as effective values) are fitted, with intervals which are 1D cost scans. Still assumed are the volumes of the tubing and the oxygenator, the other constants of the core and the composition of the perfusate. The damage is the reperfusion injury of the package: the signal released by hypoxic and dying cells recirculates with the perfusate and, together with the oxygen gradient, drives the ROS and the necrosis (`models/reperfusion.py`). The factors of the donor on the bile secretion (`f_bile_donor`) and on the rate of the necrosis (`f_nec_donor`) are 1 for the fitted young males; the donors of the manuscript (young females, old males) set their own. The model misses the decline of the bile and the changes of the first hour (see `TODO.md`).

## How to cite

> König, M. (2026).
> *Rat liver model of the machine perfusion.*
> [pkdb_models](https://github.com/matthiaskoenig/pkdb_models), `pkdb_models/misc/machine_perfusion`.

## License

* Source Code: [MIT](https://opensource.org/license/MIT)
* Documentation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
* Models: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

This program is distributed in the hope that it will be useful, but WITHOUT ANY
WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A
PARTICULAR PURPOSE.

## Funding
Matthias König was supported by the Federal Ministry of Research, Technology and Space (BMFTR, Germany) within ATLAS by grant number 031L0304B and by the German Research Foundation (DFG) within the Research Unit Program FOR 5151 QuaLiPerF (Quantifying Liver Perfusion-Function Relationship in Complex Resection - A Systems Medicine Approach) by grant number 436883643 and by grant number 465194077 (Priority Programme SPP 2311, Subproject SimLivA). This work was supported by the BMBF-funded de.NBI Cloud within the German Network for Bioinformatics Infrastructure (de.NBI) (031A537B, 031A533A, 031A538A, 031A533B, 031A535A, 031A537C, 031A534A, 031A532B).

© 2026 Matthias König, [Systems Medicine of the Liver](https://livermetabolism.com)
