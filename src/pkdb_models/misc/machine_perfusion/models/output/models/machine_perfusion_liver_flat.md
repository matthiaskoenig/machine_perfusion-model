# rat liver in a normothermic machine perfusion

Model `machine_perfusion_liver`, SBML Level 3 Version 2, read from machine\_perfusion\_liver\_flat.xml, written by sbmlsim-core 0.67.1.

Machine perfusion of the liver (li) of the rat with 20 zone(s) in a circuit (pkpdsim.perfusion).

The rat liver in the circuit of the normothermic machine perfusion (NMP) flow study: the pump flow (1, 2 and 3 ml/min per g of liver in the groups of the study), the reservoir of the perfusate of 500 ml, the oxygenator ventilated with carbogen and the liver in 20 zones from periportal to pericentral, built with the machine perfusion library of pkpdsim (pkpdsim.perfusion).

The content of this model has been carefully created in a manual research effort.

Terms of use

Copyright © 2026 Matthias König.

This work is licensed under a Creative Commons Attribution-ShareAlike 4.0 International License.

Redistribution and use of any part of this model, with or without modification, are permitted provided that the following conditions are met:

Redistributions of this SBML file must retain the above copyright notice, this list of conditions and the following disclaimer.

Redistributions in a different form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.

This model is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.

## Units

| Time | Substance | Extent | Volume | Area | Length |
| --- | --- | --- | --- | --- | --- |
| min | mmol | mmol | l | m<sup>2</sup> | m |

## Compartments

| Symbol | Id | Name | Size | Unit | Constant |
| --- | --- | --- | --- | --- | :---: |
| $V_{\mathrm{res}}$ | `V_res` | perfusate in the reservoir | $0.48$ | l | ✓ |
| $V_{\mathrm{in}}$ | `V_in` | perfusate in the inflow tubing | $0.01$ | l | ✓ |
| $V_{\mathrm{out}}$ | `V_out` | perfusate in the outflow tubing | $0.01$ | l | ✓ |
| $V_{\mathrm{vas\_z1}}$ | `V_vas_z1` | vascular space of zone 1 of 20 | $7.59045 \times 10^{-5}$ | l | ✓ |
| $V_{\mathrm{cell\_z1}}$ | `V_cell_z1` | cells of zone 1 of 20 | $0.0002494005$ | l | ✓ |
| $V_{\mathrm{vas\_z2}}$ | `V_vas_z2` | vascular space of zone 2 of 20 | $7.59045 \times 10^{-5}$ | l | ✓ |
| $V_{\mathrm{cell\_z2}}$ | `V_cell_z2` | cells of zone 2 of 20 | $0.0002494005$ | l | ✓ |
| $V_{\mathrm{vas\_z3}}$ | `V_vas_z3` | vascular space of zone 3 of 20 | $7.59045 \times 10^{-5}$ | l | ✓ |
| $V_{\mathrm{cell\_z3}}$ | `V_cell_z3` | cells of zone 3 of 20 | $0.0002494005$ | l | ✓ |
| $V_{\mathrm{vas\_z4}}$ | `V_vas_z4` | vascular space of zone 4 of 20 | $7.59045 \times 10^{-5}$ | l | ✓ |
| $V_{\mathrm{cell\_z4}}$ | `V_cell_z4` | cells of zone 4 of 20 | $0.0002494005$ | l | ✓ |
| $V_{\mathrm{vas\_z5}}$ | `V_vas_z5` | vascular space of zone 5 of 20 | $7.59045 \times 10^{-5}$ | l | ✓ |
| $V_{\mathrm{cell\_z5}}$ | `V_cell_z5` | cells of zone 5 of 20 | $0.0002494005$ | l | ✓ |
| $V_{\mathrm{vas\_z6}}$ | `V_vas_z6` | vascular space of zone 6 of 20 | $7.59045 \times 10^{-5}$ | l | ✓ |
| $V_{\mathrm{cell\_z6}}$ | `V_cell_z6` | cells of zone 6 of 20 | $0.0002494005$ | l | ✓ |
| $V_{\mathrm{vas\_z7}}$ | `V_vas_z7` | vascular space of zone 7 of 20 | $7.59045 \times 10^{-5}$ | l | ✓ |
| $V_{\mathrm{cell\_z7}}$ | `V_cell_z7` | cells of zone 7 of 20 | $0.0002494005$ | l | ✓ |
| $V_{\mathrm{vas\_z8}}$ | `V_vas_z8` | vascular space of zone 8 of 20 | $7.59045 \times 10^{-5}$ | l | ✓ |
| $V_{\mathrm{cell\_z8}}$ | `V_cell_z8` | cells of zone 8 of 20 | $0.0002494005$ | l | ✓ |
| $V_{\mathrm{vas\_z9}}$ | `V_vas_z9` | vascular space of zone 9 of 20 | $7.59045 \times 10^{-5}$ | l | ✓ |
| $V_{\mathrm{cell\_z9}}$ | `V_cell_z9` | cells of zone 9 of 20 | $0.0002494005$ | l | ✓ |
| $V_{\mathrm{vas\_z10}}$ | `V_vas_z10` | vascular space of zone 10 of 20 | $7.59045 \times 10^{-5}$ | l | ✓ |
| $V_{\mathrm{cell\_z10}}$ | `V_cell_z10` | cells of zone 10 of 20 | $0.0002494005$ | l | ✓ |
| $V_{\mathrm{vas\_z11}}$ | `V_vas_z11` | vascular space of zone 11 of 20 | $7.59045 \times 10^{-5}$ | l | ✓ |
| $V_{\mathrm{cell\_z11}}$ | `V_cell_z11` | cells of zone 11 of 20 | $0.0002494005$ | l | ✓ |
| $V_{\mathrm{vas\_z12}}$ | `V_vas_z12` | vascular space of zone 12 of 20 | $7.59045 \times 10^{-5}$ | l | ✓ |
| $V_{\mathrm{cell\_z12}}$ | `V_cell_z12` | cells of zone 12 of 20 | $0.0002494005$ | l | ✓ |
| $V_{\mathrm{vas\_z13}}$ | `V_vas_z13` | vascular space of zone 13 of 20 | $7.59045 \times 10^{-5}$ | l | ✓ |
| $V_{\mathrm{cell\_z13}}$ | `V_cell_z13` | cells of zone 13 of 20 | $0.0002494005$ | l | ✓ |
| $V_{\mathrm{vas\_z14}}$ | `V_vas_z14` | vascular space of zone 14 of 20 | $7.59045 \times 10^{-5}$ | l | ✓ |
| $V_{\mathrm{cell\_z14}}$ | `V_cell_z14` | cells of zone 14 of 20 | $0.0002494005$ | l | ✓ |
| $V_{\mathrm{vas\_z15}}$ | `V_vas_z15` | vascular space of zone 15 of 20 | $7.59045 \times 10^{-5}$ | l | ✓ |
| $V_{\mathrm{cell\_z15}}$ | `V_cell_z15` | cells of zone 15 of 20 | $0.0002494005$ | l | ✓ |
| $V_{\mathrm{vas\_z16}}$ | `V_vas_z16` | vascular space of zone 16 of 20 | $7.59045 \times 10^{-5}$ | l | ✓ |
| $V_{\mathrm{cell\_z16}}$ | `V_cell_z16` | cells of zone 16 of 20 | $0.0002494005$ | l | ✓ |
| $V_{\mathrm{vas\_z17}}$ | `V_vas_z17` | vascular space of zone 17 of 20 | $7.59045 \times 10^{-5}$ | l | ✓ |
| $V_{\mathrm{cell\_z17}}$ | `V_cell_z17` | cells of zone 17 of 20 | $0.0002494005$ | l | ✓ |
| $V_{\mathrm{vas\_z18}}$ | `V_vas_z18` | vascular space of zone 18 of 20 | $7.59045 \times 10^{-5}$ | l | ✓ |
| $V_{\mathrm{cell\_z18}}$ | `V_cell_z18` | cells of zone 18 of 20 | $0.0002494005$ | l | ✓ |
| $V_{\mathrm{vas\_z19}}$ | `V_vas_z19` | vascular space of zone 19 of 20 | $7.59045 \times 10^{-5}$ | l | ✓ |
| $V_{\mathrm{cell\_z19}}$ | `V_cell_z19` | cells of zone 19 of 20 | $0.0002494005$ | l | ✓ |
| $V_{\mathrm{vas\_z20}}$ | `V_vas_z20` | vascular space of zone 20 of 20 | $7.59045 \times 10^{-5}$ | l | ✓ |
| $V_{\mathrm{cell\_z20}}$ | `V_cell_z20` | cells of zone 20 of 20 | $0.0002494005$ | l | ✓ |

## Species

| Symbol | Id | Name | Compartment | Value | Unit | Properties |
| --- | --- | --- | --- | --- | --- | --- |
| $\mathrm{glc}_{\mathrm{res}}$ | `glc_res` | glucose (perfusate res) | $V_{\mathrm{res}}$ | $6.5$ | mmol/l | concentration |
| $\mathrm{o2}_{\mathrm{res}}$ | `o2_res` | oxygen (perfusate res) | $V_{\mathrm{res}}$ | $0.4732$ | mmol/l | concentration |
| $\mathrm{lac}_{\mathrm{res}}$ | `lac_res` | lactate (perfusate res) | $V_{\mathrm{res}}$ | $1$ | mmol/l | concentration |
| $\mathrm{co2}_{\mathrm{res}}$ | `co2_res` | CO2 (perfusate res) | $V_{\mathrm{res}}$ |  | mmol/l | concentration |
| $\mathrm{hco3}_{\mathrm{res}}$ | `hco3_res` | bicarbonate (perfusate res) | $V_{\mathrm{res}}$ | $17.76$ | mmol/l | concentration |
| $h_{\mathrm{res}}$ | `h_res` | protons (perfusate res) | $V_{\mathrm{res}}$ | $4.78630092322638 \times 10^{-5}$ | mmol/l | concentration |
| $k_{\mathrm{res}}$ | `k_res` | potassium (perfusate res) | $V_{\mathrm{res}}$ | $6.11$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{res}}$ | `alt_res` | ALT (perfusate res) | $V_{\mathrm{res}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{res}}$ | `ast_res` | AST (perfusate res) | $V_{\mathrm{res}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{res}}$ | `ldh_res` | LDH (perfusate res) | $V_{\mathrm{res}}$ | $0$ | mmol/l | concentration |
| $\mathrm{damp}_{\mathrm{res}}$ | `damp_res` | tracer damp (perfusate res) | $V_{\mathrm{res}}$ | $0$ | mmol/l | concentration |
| $\mathrm{hbo2}_{\mathrm{res}}$ | `hbo2_res` | tracer hbo2 (perfusate res) | $V_{\mathrm{res}}$ | $0$ | mmol/l | concentration |
| $\mathrm{tca}_{\mathrm{res}}$ | `tca_res` | tracer tca (perfusate res) | $V_{\mathrm{res}}$ | $0$ | mmol/l | concentration |
| $\mathrm{glc}_{\mathrm{in}}$ | `glc_in` | glucose (perfusate in) | $V_{\mathrm{in}}$ | $6.5$ | mmol/l | concentration |
| $\mathrm{o2}_{\mathrm{in}}$ | `o2_in` | oxygen (perfusate in) | $V_{\mathrm{in}}$ | $0.4732$ | mmol/l | concentration |
| $\mathrm{lac}_{\mathrm{in}}$ | `lac_in` | lactate (perfusate in) | $V_{\mathrm{in}}$ | $1$ | mmol/l | concentration |
| $\mathrm{co2}_{\mathrm{in}}$ | `co2_in` | CO2 (perfusate in) | $V_{\mathrm{in}}$ |  | mmol/l | concentration |
| $\mathrm{hco3}_{\mathrm{in}}$ | `hco3_in` | bicarbonate (perfusate in) | $V_{\mathrm{in}}$ | $17.76$ | mmol/l | concentration |
| $h_{\mathrm{in}}$ | `h_in` | protons (perfusate in) | $V_{\mathrm{in}}$ | $4.78630092322638 \times 10^{-5}$ | mmol/l | concentration |
| $k_{\mathrm{in}}$ | `k_in` | potassium (perfusate in) | $V_{\mathrm{in}}$ | $6.11$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{in}}$ | `alt_in` | ALT (perfusate in) | $V_{\mathrm{in}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{in}}$ | `ast_in` | AST (perfusate in) | $V_{\mathrm{in}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{in}}$ | `ldh_in` | LDH (perfusate in) | $V_{\mathrm{in}}$ | $0$ | mmol/l | concentration |
| $\mathrm{damp}_{\mathrm{in}}$ | `damp_in` | tracer damp (perfusate in) | $V_{\mathrm{in}}$ | $0$ | mmol/l | concentration |
| $\mathrm{hbo2}_{\mathrm{in}}$ | `hbo2_in` | tracer hbo2 (perfusate in) | $V_{\mathrm{in}}$ | $0$ | mmol/l | concentration |
| $\mathrm{tca}_{\mathrm{in}}$ | `tca_in` | tracer tca (perfusate in) | $V_{\mathrm{in}}$ | $0$ | mmol/l | concentration |
| $\mathrm{glc}_{\mathrm{out}}$ | `glc_out` | glucose (perfusate out) | $V_{\mathrm{out}}$ | $6.5$ | mmol/l | concentration |
| $\mathrm{o2}_{\mathrm{out}}$ | `o2_out` | oxygen (perfusate out) | $V_{\mathrm{out}}$ | $0.4732$ | mmol/l | concentration |
| $\mathrm{lac}_{\mathrm{out}}$ | `lac_out` | lactate (perfusate out) | $V_{\mathrm{out}}$ | $1$ | mmol/l | concentration |
| $\mathrm{co2}_{\mathrm{out}}$ | `co2_out` | CO2 (perfusate out) | $V_{\mathrm{out}}$ |  | mmol/l | concentration |
| $\mathrm{hco3}_{\mathrm{out}}$ | `hco3_out` | bicarbonate (perfusate out) | $V_{\mathrm{out}}$ | $17.76$ | mmol/l | concentration |
| $h_{\mathrm{out}}$ | `h_out` | protons (perfusate out) | $V_{\mathrm{out}}$ | $4.78630092322638 \times 10^{-5}$ | mmol/l | concentration |
| $k_{\mathrm{out}}$ | `k_out` | potassium (perfusate out) | $V_{\mathrm{out}}$ | $6.11$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{out}}$ | `alt_out` | ALT (perfusate out) | $V_{\mathrm{out}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{out}}$ | `ast_out` | AST (perfusate out) | $V_{\mathrm{out}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{out}}$ | `ldh_out` | LDH (perfusate out) | $V_{\mathrm{out}}$ | $0$ | mmol/l | concentration |
| $\mathrm{damp}_{\mathrm{out}}$ | `damp_out` | tracer damp (perfusate out) | $V_{\mathrm{out}}$ | $0$ | mmol/l | concentration |
| $\mathrm{hbo2}_{\mathrm{out}}$ | `hbo2_out` | tracer hbo2 (perfusate out) | $V_{\mathrm{out}}$ | $0$ | mmol/l | concentration |
| $\mathrm{tca}_{\mathrm{out}}$ | `tca_out` | tracer tca (perfusate out) | $V_{\mathrm{out}}$ | $0$ | mmol/l | concentration |
| $\mathrm{glc}_{\mathrm{vas\_z1}}$ | `glc_vas_z1` | glucose (perfusate z1) | $V_{\mathrm{vas\_z1}}$ | $6.5$ | mmol/l | concentration |
| $\mathrm{glc}_{\mathrm{vas\_z2}}$ | `glc_vas_z2` | glucose (perfusate z2) | $V_{\mathrm{vas\_z2}}$ | $6.5$ | mmol/l | concentration |
| $\mathrm{glc}_{\mathrm{vas\_z3}}$ | `glc_vas_z3` | glucose (perfusate z3) | $V_{\mathrm{vas\_z3}}$ | $6.5$ | mmol/l | concentration |
| $\mathrm{glc}_{\mathrm{vas\_z4}}$ | `glc_vas_z4` | glucose (perfusate z4) | $V_{\mathrm{vas\_z4}}$ | $6.5$ | mmol/l | concentration |
| $\mathrm{glc}_{\mathrm{vas\_z5}}$ | `glc_vas_z5` | glucose (perfusate z5) | $V_{\mathrm{vas\_z5}}$ | $6.5$ | mmol/l | concentration |
| $\mathrm{glc}_{\mathrm{vas\_z6}}$ | `glc_vas_z6` | glucose (perfusate z6) | $V_{\mathrm{vas\_z6}}$ | $6.5$ | mmol/l | concentration |
| $\mathrm{glc}_{\mathrm{vas\_z7}}$ | `glc_vas_z7` | glucose (perfusate z7) | $V_{\mathrm{vas\_z7}}$ | $6.5$ | mmol/l | concentration |
| $\mathrm{glc}_{\mathrm{vas\_z8}}$ | `glc_vas_z8` | glucose (perfusate z8) | $V_{\mathrm{vas\_z8}}$ | $6.5$ | mmol/l | concentration |
| $\mathrm{glc}_{\mathrm{vas\_z9}}$ | `glc_vas_z9` | glucose (perfusate z9) | $V_{\mathrm{vas\_z9}}$ | $6.5$ | mmol/l | concentration |
| $\mathrm{glc}_{\mathrm{vas\_z10}}$ | `glc_vas_z10` | glucose (perfusate z10) | $V_{\mathrm{vas\_z10}}$ | $6.5$ | mmol/l | concentration |
| $\mathrm{glc}_{\mathrm{vas\_z11}}$ | `glc_vas_z11` | glucose (perfusate z11) | $V_{\mathrm{vas\_z11}}$ | $6.5$ | mmol/l | concentration |
| $\mathrm{glc}_{\mathrm{vas\_z12}}$ | `glc_vas_z12` | glucose (perfusate z12) | $V_{\mathrm{vas\_z12}}$ | $6.5$ | mmol/l | concentration |
| $\mathrm{glc}_{\mathrm{vas\_z13}}$ | `glc_vas_z13` | glucose (perfusate z13) | $V_{\mathrm{vas\_z13}}$ | $6.5$ | mmol/l | concentration |
| $\mathrm{glc}_{\mathrm{vas\_z14}}$ | `glc_vas_z14` | glucose (perfusate z14) | $V_{\mathrm{vas\_z14}}$ | $6.5$ | mmol/l | concentration |
| $\mathrm{glc}_{\mathrm{vas\_z15}}$ | `glc_vas_z15` | glucose (perfusate z15) | $V_{\mathrm{vas\_z15}}$ | $6.5$ | mmol/l | concentration |
| $\mathrm{glc}_{\mathrm{vas\_z16}}$ | `glc_vas_z16` | glucose (perfusate z16) | $V_{\mathrm{vas\_z16}}$ | $6.5$ | mmol/l | concentration |
| $\mathrm{glc}_{\mathrm{vas\_z17}}$ | `glc_vas_z17` | glucose (perfusate z17) | $V_{\mathrm{vas\_z17}}$ | $6.5$ | mmol/l | concentration |
| $\mathrm{glc}_{\mathrm{vas\_z18}}$ | `glc_vas_z18` | glucose (perfusate z18) | $V_{\mathrm{vas\_z18}}$ | $6.5$ | mmol/l | concentration |
| $\mathrm{glc}_{\mathrm{vas\_z19}}$ | `glc_vas_z19` | glucose (perfusate z19) | $V_{\mathrm{vas\_z19}}$ | $6.5$ | mmol/l | concentration |
| $\mathrm{glc}_{\mathrm{vas\_z20}}$ | `glc_vas_z20` | glucose (perfusate z20) | $V_{\mathrm{vas\_z20}}$ | $6.5$ | mmol/l | concentration |
| $\mathrm{o2}_{\mathrm{vas\_z1}}$ | `o2_vas_z1` | oxygen (perfusate z1) | $V_{\mathrm{vas\_z1}}$ | $0.4732$ | mmol/l | concentration |
| $\mathrm{o2}_{\mathrm{vas\_z2}}$ | `o2_vas_z2` | oxygen (perfusate z2) | $V_{\mathrm{vas\_z2}}$ | $0.4732$ | mmol/l | concentration |
| $\mathrm{o2}_{\mathrm{vas\_z3}}$ | `o2_vas_z3` | oxygen (perfusate z3) | $V_{\mathrm{vas\_z3}}$ | $0.4732$ | mmol/l | concentration |
| $\mathrm{o2}_{\mathrm{vas\_z4}}$ | `o2_vas_z4` | oxygen (perfusate z4) | $V_{\mathrm{vas\_z4}}$ | $0.4732$ | mmol/l | concentration |
| $\mathrm{o2}_{\mathrm{vas\_z5}}$ | `o2_vas_z5` | oxygen (perfusate z5) | $V_{\mathrm{vas\_z5}}$ | $0.4732$ | mmol/l | concentration |
| $\mathrm{o2}_{\mathrm{vas\_z6}}$ | `o2_vas_z6` | oxygen (perfusate z6) | $V_{\mathrm{vas\_z6}}$ | $0.4732$ | mmol/l | concentration |
| $\mathrm{o2}_{\mathrm{vas\_z7}}$ | `o2_vas_z7` | oxygen (perfusate z7) | $V_{\mathrm{vas\_z7}}$ | $0.4732$ | mmol/l | concentration |
| $\mathrm{o2}_{\mathrm{vas\_z8}}$ | `o2_vas_z8` | oxygen (perfusate z8) | $V_{\mathrm{vas\_z8}}$ | $0.4732$ | mmol/l | concentration |
| $\mathrm{o2}_{\mathrm{vas\_z9}}$ | `o2_vas_z9` | oxygen (perfusate z9) | $V_{\mathrm{vas\_z9}}$ | $0.4732$ | mmol/l | concentration |
| $\mathrm{o2}_{\mathrm{vas\_z10}}$ | `o2_vas_z10` | oxygen (perfusate z10) | $V_{\mathrm{vas\_z10}}$ | $0.4732$ | mmol/l | concentration |
| $\mathrm{o2}_{\mathrm{vas\_z11}}$ | `o2_vas_z11` | oxygen (perfusate z11) | $V_{\mathrm{vas\_z11}}$ | $0.4732$ | mmol/l | concentration |
| $\mathrm{o2}_{\mathrm{vas\_z12}}$ | `o2_vas_z12` | oxygen (perfusate z12) | $V_{\mathrm{vas\_z12}}$ | $0.4732$ | mmol/l | concentration |
| $\mathrm{o2}_{\mathrm{vas\_z13}}$ | `o2_vas_z13` | oxygen (perfusate z13) | $V_{\mathrm{vas\_z13}}$ | $0.4732$ | mmol/l | concentration |
| $\mathrm{o2}_{\mathrm{vas\_z14}}$ | `o2_vas_z14` | oxygen (perfusate z14) | $V_{\mathrm{vas\_z14}}$ | $0.4732$ | mmol/l | concentration |
| $\mathrm{o2}_{\mathrm{vas\_z15}}$ | `o2_vas_z15` | oxygen (perfusate z15) | $V_{\mathrm{vas\_z15}}$ | $0.4732$ | mmol/l | concentration |
| $\mathrm{o2}_{\mathrm{vas\_z16}}$ | `o2_vas_z16` | oxygen (perfusate z16) | $V_{\mathrm{vas\_z16}}$ | $0.4732$ | mmol/l | concentration |
| $\mathrm{o2}_{\mathrm{vas\_z17}}$ | `o2_vas_z17` | oxygen (perfusate z17) | $V_{\mathrm{vas\_z17}}$ | $0.4732$ | mmol/l | concentration |
| $\mathrm{o2}_{\mathrm{vas\_z18}}$ | `o2_vas_z18` | oxygen (perfusate z18) | $V_{\mathrm{vas\_z18}}$ | $0.4732$ | mmol/l | concentration |
| $\mathrm{o2}_{\mathrm{vas\_z19}}$ | `o2_vas_z19` | oxygen (perfusate z19) | $V_{\mathrm{vas\_z19}}$ | $0.4732$ | mmol/l | concentration |
| $\mathrm{o2}_{\mathrm{vas\_z20}}$ | `o2_vas_z20` | oxygen (perfusate z20) | $V_{\mathrm{vas\_z20}}$ | $0.4732$ | mmol/l | concentration |
| $\mathrm{lac}_{\mathrm{vas\_z1}}$ | `lac_vas_z1` | lactate (perfusate z1) | $V_{\mathrm{vas\_z1}}$ | $1$ | mmol/l | concentration |
| $\mathrm{lac}_{\mathrm{vas\_z2}}$ | `lac_vas_z2` | lactate (perfusate z2) | $V_{\mathrm{vas\_z2}}$ | $1$ | mmol/l | concentration |
| $\mathrm{lac}_{\mathrm{vas\_z3}}$ | `lac_vas_z3` | lactate (perfusate z3) | $V_{\mathrm{vas\_z3}}$ | $1$ | mmol/l | concentration |
| $\mathrm{lac}_{\mathrm{vas\_z4}}$ | `lac_vas_z4` | lactate (perfusate z4) | $V_{\mathrm{vas\_z4}}$ | $1$ | mmol/l | concentration |
| $\mathrm{lac}_{\mathrm{vas\_z5}}$ | `lac_vas_z5` | lactate (perfusate z5) | $V_{\mathrm{vas\_z5}}$ | $1$ | mmol/l | concentration |
| $\mathrm{lac}_{\mathrm{vas\_z6}}$ | `lac_vas_z6` | lactate (perfusate z6) | $V_{\mathrm{vas\_z6}}$ | $1$ | mmol/l | concentration |
| $\mathrm{lac}_{\mathrm{vas\_z7}}$ | `lac_vas_z7` | lactate (perfusate z7) | $V_{\mathrm{vas\_z7}}$ | $1$ | mmol/l | concentration |
| $\mathrm{lac}_{\mathrm{vas\_z8}}$ | `lac_vas_z8` | lactate (perfusate z8) | $V_{\mathrm{vas\_z8}}$ | $1$ | mmol/l | concentration |
| $\mathrm{lac}_{\mathrm{vas\_z9}}$ | `lac_vas_z9` | lactate (perfusate z9) | $V_{\mathrm{vas\_z9}}$ | $1$ | mmol/l | concentration |
| $\mathrm{lac}_{\mathrm{vas\_z10}}$ | `lac_vas_z10` | lactate (perfusate z10) | $V_{\mathrm{vas\_z10}}$ | $1$ | mmol/l | concentration |
| $\mathrm{lac}_{\mathrm{vas\_z11}}$ | `lac_vas_z11` | lactate (perfusate z11) | $V_{\mathrm{vas\_z11}}$ | $1$ | mmol/l | concentration |
| $\mathrm{lac}_{\mathrm{vas\_z12}}$ | `lac_vas_z12` | lactate (perfusate z12) | $V_{\mathrm{vas\_z12}}$ | $1$ | mmol/l | concentration |
| $\mathrm{lac}_{\mathrm{vas\_z13}}$ | `lac_vas_z13` | lactate (perfusate z13) | $V_{\mathrm{vas\_z13}}$ | $1$ | mmol/l | concentration |
| $\mathrm{lac}_{\mathrm{vas\_z14}}$ | `lac_vas_z14` | lactate (perfusate z14) | $V_{\mathrm{vas\_z14}}$ | $1$ | mmol/l | concentration |
| $\mathrm{lac}_{\mathrm{vas\_z15}}$ | `lac_vas_z15` | lactate (perfusate z15) | $V_{\mathrm{vas\_z15}}$ | $1$ | mmol/l | concentration |
| $\mathrm{lac}_{\mathrm{vas\_z16}}$ | `lac_vas_z16` | lactate (perfusate z16) | $V_{\mathrm{vas\_z16}}$ | $1$ | mmol/l | concentration |
| $\mathrm{lac}_{\mathrm{vas\_z17}}$ | `lac_vas_z17` | lactate (perfusate z17) | $V_{\mathrm{vas\_z17}}$ | $1$ | mmol/l | concentration |
| $\mathrm{lac}_{\mathrm{vas\_z18}}$ | `lac_vas_z18` | lactate (perfusate z18) | $V_{\mathrm{vas\_z18}}$ | $1$ | mmol/l | concentration |
| $\mathrm{lac}_{\mathrm{vas\_z19}}$ | `lac_vas_z19` | lactate (perfusate z19) | $V_{\mathrm{vas\_z19}}$ | $1$ | mmol/l | concentration |
| $\mathrm{lac}_{\mathrm{vas\_z20}}$ | `lac_vas_z20` | lactate (perfusate z20) | $V_{\mathrm{vas\_z20}}$ | $1$ | mmol/l | concentration |
| $\mathrm{co2}_{\mathrm{vas\_z1}}$ | `co2_vas_z1` | CO2 (perfusate z1) | $V_{\mathrm{vas\_z1}}$ | $1.07014582486806$ | mmol/l | concentration |
| $\mathrm{co2}_{\mathrm{vas\_z2}}$ | `co2_vas_z2` | CO2 (perfusate z2) | $V_{\mathrm{vas\_z2}}$ | $1.07014582486806$ | mmol/l | concentration |
| $\mathrm{co2}_{\mathrm{vas\_z3}}$ | `co2_vas_z3` | CO2 (perfusate z3) | $V_{\mathrm{vas\_z3}}$ | $1.07014582486806$ | mmol/l | concentration |
| $\mathrm{co2}_{\mathrm{vas\_z4}}$ | `co2_vas_z4` | CO2 (perfusate z4) | $V_{\mathrm{vas\_z4}}$ | $1.07014582486806$ | mmol/l | concentration |
| $\mathrm{co2}_{\mathrm{vas\_z5}}$ | `co2_vas_z5` | CO2 (perfusate z5) | $V_{\mathrm{vas\_z5}}$ | $1.07014582486806$ | mmol/l | concentration |
| $\mathrm{co2}_{\mathrm{vas\_z6}}$ | `co2_vas_z6` | CO2 (perfusate z6) | $V_{\mathrm{vas\_z6}}$ | $1.07014582486806$ | mmol/l | concentration |
| $\mathrm{co2}_{\mathrm{vas\_z7}}$ | `co2_vas_z7` | CO2 (perfusate z7) | $V_{\mathrm{vas\_z7}}$ | $1.07014582486806$ | mmol/l | concentration |
| $\mathrm{co2}_{\mathrm{vas\_z8}}$ | `co2_vas_z8` | CO2 (perfusate z8) | $V_{\mathrm{vas\_z8}}$ | $1.07014582486806$ | mmol/l | concentration |
| $\mathrm{co2}_{\mathrm{vas\_z9}}$ | `co2_vas_z9` | CO2 (perfusate z9) | $V_{\mathrm{vas\_z9}}$ | $1.07014582486806$ | mmol/l | concentration |
| $\mathrm{co2}_{\mathrm{vas\_z10}}$ | `co2_vas_z10` | CO2 (perfusate z10) | $V_{\mathrm{vas\_z10}}$ | $1.07014582486806$ | mmol/l | concentration |
| $\mathrm{co2}_{\mathrm{vas\_z11}}$ | `co2_vas_z11` | CO2 (perfusate z11) | $V_{\mathrm{vas\_z11}}$ | $1.07014582486806$ | mmol/l | concentration |
| $\mathrm{co2}_{\mathrm{vas\_z12}}$ | `co2_vas_z12` | CO2 (perfusate z12) | $V_{\mathrm{vas\_z12}}$ | $1.07014582486806$ | mmol/l | concentration |
| $\mathrm{co2}_{\mathrm{vas\_z13}}$ | `co2_vas_z13` | CO2 (perfusate z13) | $V_{\mathrm{vas\_z13}}$ | $1.07014582486806$ | mmol/l | concentration |
| $\mathrm{co2}_{\mathrm{vas\_z14}}$ | `co2_vas_z14` | CO2 (perfusate z14) | $V_{\mathrm{vas\_z14}}$ | $1.07014582486806$ | mmol/l | concentration |
| $\mathrm{co2}_{\mathrm{vas\_z15}}$ | `co2_vas_z15` | CO2 (perfusate z15) | $V_{\mathrm{vas\_z15}}$ | $1.07014582486806$ | mmol/l | concentration |
| $\mathrm{co2}_{\mathrm{vas\_z16}}$ | `co2_vas_z16` | CO2 (perfusate z16) | $V_{\mathrm{vas\_z16}}$ | $1.07014582486806$ | mmol/l | concentration |
| $\mathrm{co2}_{\mathrm{vas\_z17}}$ | `co2_vas_z17` | CO2 (perfusate z17) | $V_{\mathrm{vas\_z17}}$ | $1.07014582486806$ | mmol/l | concentration |
| $\mathrm{co2}_{\mathrm{vas\_z18}}$ | `co2_vas_z18` | CO2 (perfusate z18) | $V_{\mathrm{vas\_z18}}$ | $1.07014582486806$ | mmol/l | concentration |
| $\mathrm{co2}_{\mathrm{vas\_z19}}$ | `co2_vas_z19` | CO2 (perfusate z19) | $V_{\mathrm{vas\_z19}}$ | $1.07014582486806$ | mmol/l | concentration |
| $\mathrm{co2}_{\mathrm{vas\_z20}}$ | `co2_vas_z20` | CO2 (perfusate z20) | $V_{\mathrm{vas\_z20}}$ | $1.07014582486806$ | mmol/l | concentration |
| $\mathrm{hco3}_{\mathrm{vas\_z1}}$ | `hco3_vas_z1` | bicarbonate (perfusate z1) | $V_{\mathrm{vas\_z1}}$ | $17.76$ | mmol/l | concentration |
| $\mathrm{hco3}_{\mathrm{vas\_z2}}$ | `hco3_vas_z2` | bicarbonate (perfusate z2) | $V_{\mathrm{vas\_z2}}$ | $17.76$ | mmol/l | concentration |
| $\mathrm{hco3}_{\mathrm{vas\_z3}}$ | `hco3_vas_z3` | bicarbonate (perfusate z3) | $V_{\mathrm{vas\_z3}}$ | $17.76$ | mmol/l | concentration |
| $\mathrm{hco3}_{\mathrm{vas\_z4}}$ | `hco3_vas_z4` | bicarbonate (perfusate z4) | $V_{\mathrm{vas\_z4}}$ | $17.76$ | mmol/l | concentration |
| $\mathrm{hco3}_{\mathrm{vas\_z5}}$ | `hco3_vas_z5` | bicarbonate (perfusate z5) | $V_{\mathrm{vas\_z5}}$ | $17.76$ | mmol/l | concentration |
| $\mathrm{hco3}_{\mathrm{vas\_z6}}$ | `hco3_vas_z6` | bicarbonate (perfusate z6) | $V_{\mathrm{vas\_z6}}$ | $17.76$ | mmol/l | concentration |
| $\mathrm{hco3}_{\mathrm{vas\_z7}}$ | `hco3_vas_z7` | bicarbonate (perfusate z7) | $V_{\mathrm{vas\_z7}}$ | $17.76$ | mmol/l | concentration |
| $\mathrm{hco3}_{\mathrm{vas\_z8}}$ | `hco3_vas_z8` | bicarbonate (perfusate z8) | $V_{\mathrm{vas\_z8}}$ | $17.76$ | mmol/l | concentration |
| $\mathrm{hco3}_{\mathrm{vas\_z9}}$ | `hco3_vas_z9` | bicarbonate (perfusate z9) | $V_{\mathrm{vas\_z9}}$ | $17.76$ | mmol/l | concentration |
| $\mathrm{hco3}_{\mathrm{vas\_z10}}$ | `hco3_vas_z10` | bicarbonate (perfusate z10) | $V_{\mathrm{vas\_z10}}$ | $17.76$ | mmol/l | concentration |
| $\mathrm{hco3}_{\mathrm{vas\_z11}}$ | `hco3_vas_z11` | bicarbonate (perfusate z11) | $V_{\mathrm{vas\_z11}}$ | $17.76$ | mmol/l | concentration |
| $\mathrm{hco3}_{\mathrm{vas\_z12}}$ | `hco3_vas_z12` | bicarbonate (perfusate z12) | $V_{\mathrm{vas\_z12}}$ | $17.76$ | mmol/l | concentration |
| $\mathrm{hco3}_{\mathrm{vas\_z13}}$ | `hco3_vas_z13` | bicarbonate (perfusate z13) | $V_{\mathrm{vas\_z13}}$ | $17.76$ | mmol/l | concentration |
| $\mathrm{hco3}_{\mathrm{vas\_z14}}$ | `hco3_vas_z14` | bicarbonate (perfusate z14) | $V_{\mathrm{vas\_z14}}$ | $17.76$ | mmol/l | concentration |
| $\mathrm{hco3}_{\mathrm{vas\_z15}}$ | `hco3_vas_z15` | bicarbonate (perfusate z15) | $V_{\mathrm{vas\_z15}}$ | $17.76$ | mmol/l | concentration |
| $\mathrm{hco3}_{\mathrm{vas\_z16}}$ | `hco3_vas_z16` | bicarbonate (perfusate z16) | $V_{\mathrm{vas\_z16}}$ | $17.76$ | mmol/l | concentration |
| $\mathrm{hco3}_{\mathrm{vas\_z17}}$ | `hco3_vas_z17` | bicarbonate (perfusate z17) | $V_{\mathrm{vas\_z17}}$ | $17.76$ | mmol/l | concentration |
| $\mathrm{hco3}_{\mathrm{vas\_z18}}$ | `hco3_vas_z18` | bicarbonate (perfusate z18) | $V_{\mathrm{vas\_z18}}$ | $17.76$ | mmol/l | concentration |
| $\mathrm{hco3}_{\mathrm{vas\_z19}}$ | `hco3_vas_z19` | bicarbonate (perfusate z19) | $V_{\mathrm{vas\_z19}}$ | $17.76$ | mmol/l | concentration |
| $\mathrm{hco3}_{\mathrm{vas\_z20}}$ | `hco3_vas_z20` | bicarbonate (perfusate z20) | $V_{\mathrm{vas\_z20}}$ | $17.76$ | mmol/l | concentration |
| $h_{\mathrm{vas\_z1}}$ | `h_vas_z1` | protons (perfusate z1) | $V_{\mathrm{vas\_z1}}$ | $4.78630092322638 \times 10^{-5}$ | mmol/l | concentration |
| $h_{\mathrm{vas\_z2}}$ | `h_vas_z2` | protons (perfusate z2) | $V_{\mathrm{vas\_z2}}$ | $4.78630092322638 \times 10^{-5}$ | mmol/l | concentration |
| $h_{\mathrm{vas\_z3}}$ | `h_vas_z3` | protons (perfusate z3) | $V_{\mathrm{vas\_z3}}$ | $4.78630092322638 \times 10^{-5}$ | mmol/l | concentration |
| $h_{\mathrm{vas\_z4}}$ | `h_vas_z4` | protons (perfusate z4) | $V_{\mathrm{vas\_z4}}$ | $4.78630092322638 \times 10^{-5}$ | mmol/l | concentration |
| $h_{\mathrm{vas\_z5}}$ | `h_vas_z5` | protons (perfusate z5) | $V_{\mathrm{vas\_z5}}$ | $4.78630092322638 \times 10^{-5}$ | mmol/l | concentration |
| $h_{\mathrm{vas\_z6}}$ | `h_vas_z6` | protons (perfusate z6) | $V_{\mathrm{vas\_z6}}$ | $4.78630092322638 \times 10^{-5}$ | mmol/l | concentration |
| $h_{\mathrm{vas\_z7}}$ | `h_vas_z7` | protons (perfusate z7) | $V_{\mathrm{vas\_z7}}$ | $4.78630092322638 \times 10^{-5}$ | mmol/l | concentration |
| $h_{\mathrm{vas\_z8}}$ | `h_vas_z8` | protons (perfusate z8) | $V_{\mathrm{vas\_z8}}$ | $4.78630092322638 \times 10^{-5}$ | mmol/l | concentration |
| $h_{\mathrm{vas\_z9}}$ | `h_vas_z9` | protons (perfusate z9) | $V_{\mathrm{vas\_z9}}$ | $4.78630092322638 \times 10^{-5}$ | mmol/l | concentration |
| $h_{\mathrm{vas\_z10}}$ | `h_vas_z10` | protons (perfusate z10) | $V_{\mathrm{vas\_z10}}$ | $4.78630092322638 \times 10^{-5}$ | mmol/l | concentration |
| $h_{\mathrm{vas\_z11}}$ | `h_vas_z11` | protons (perfusate z11) | $V_{\mathrm{vas\_z11}}$ | $4.78630092322638 \times 10^{-5}$ | mmol/l | concentration |
| $h_{\mathrm{vas\_z12}}$ | `h_vas_z12` | protons (perfusate z12) | $V_{\mathrm{vas\_z12}}$ | $4.78630092322638 \times 10^{-5}$ | mmol/l | concentration |
| $h_{\mathrm{vas\_z13}}$ | `h_vas_z13` | protons (perfusate z13) | $V_{\mathrm{vas\_z13}}$ | $4.78630092322638 \times 10^{-5}$ | mmol/l | concentration |
| $h_{\mathrm{vas\_z14}}$ | `h_vas_z14` | protons (perfusate z14) | $V_{\mathrm{vas\_z14}}$ | $4.78630092322638 \times 10^{-5}$ | mmol/l | concentration |
| $h_{\mathrm{vas\_z15}}$ | `h_vas_z15` | protons (perfusate z15) | $V_{\mathrm{vas\_z15}}$ | $4.78630092322638 \times 10^{-5}$ | mmol/l | concentration |
| $h_{\mathrm{vas\_z16}}$ | `h_vas_z16` | protons (perfusate z16) | $V_{\mathrm{vas\_z16}}$ | $4.78630092322638 \times 10^{-5}$ | mmol/l | concentration |
| $h_{\mathrm{vas\_z17}}$ | `h_vas_z17` | protons (perfusate z17) | $V_{\mathrm{vas\_z17}}$ | $4.78630092322638 \times 10^{-5}$ | mmol/l | concentration |
| $h_{\mathrm{vas\_z18}}$ | `h_vas_z18` | protons (perfusate z18) | $V_{\mathrm{vas\_z18}}$ | $4.78630092322638 \times 10^{-5}$ | mmol/l | concentration |
| $h_{\mathrm{vas\_z19}}$ | `h_vas_z19` | protons (perfusate z19) | $V_{\mathrm{vas\_z19}}$ | $4.78630092322638 \times 10^{-5}$ | mmol/l | concentration |
| $h_{\mathrm{vas\_z20}}$ | `h_vas_z20` | protons (perfusate z20) | $V_{\mathrm{vas\_z20}}$ | $4.78630092322638 \times 10^{-5}$ | mmol/l | concentration |
| $k_{\mathrm{vas\_z1}}$ | `k_vas_z1` | potassium (perfusate z1) | $V_{\mathrm{vas\_z1}}$ | $6.11$ | mmol/l | concentration |
| $k_{\mathrm{vas\_z2}}$ | `k_vas_z2` | potassium (perfusate z2) | $V_{\mathrm{vas\_z2}}$ | $6.11$ | mmol/l | concentration |
| $k_{\mathrm{vas\_z3}}$ | `k_vas_z3` | potassium (perfusate z3) | $V_{\mathrm{vas\_z3}}$ | $6.11$ | mmol/l | concentration |
| $k_{\mathrm{vas\_z4}}$ | `k_vas_z4` | potassium (perfusate z4) | $V_{\mathrm{vas\_z4}}$ | $6.11$ | mmol/l | concentration |
| $k_{\mathrm{vas\_z5}}$ | `k_vas_z5` | potassium (perfusate z5) | $V_{\mathrm{vas\_z5}}$ | $6.11$ | mmol/l | concentration |
| $k_{\mathrm{vas\_z6}}$ | `k_vas_z6` | potassium (perfusate z6) | $V_{\mathrm{vas\_z6}}$ | $6.11$ | mmol/l | concentration |
| $k_{\mathrm{vas\_z7}}$ | `k_vas_z7` | potassium (perfusate z7) | $V_{\mathrm{vas\_z7}}$ | $6.11$ | mmol/l | concentration |
| $k_{\mathrm{vas\_z8}}$ | `k_vas_z8` | potassium (perfusate z8) | $V_{\mathrm{vas\_z8}}$ | $6.11$ | mmol/l | concentration |
| $k_{\mathrm{vas\_z9}}$ | `k_vas_z9` | potassium (perfusate z9) | $V_{\mathrm{vas\_z9}}$ | $6.11$ | mmol/l | concentration |
| $k_{\mathrm{vas\_z10}}$ | `k_vas_z10` | potassium (perfusate z10) | $V_{\mathrm{vas\_z10}}$ | $6.11$ | mmol/l | concentration |
| $k_{\mathrm{vas\_z11}}$ | `k_vas_z11` | potassium (perfusate z11) | $V_{\mathrm{vas\_z11}}$ | $6.11$ | mmol/l | concentration |
| $k_{\mathrm{vas\_z12}}$ | `k_vas_z12` | potassium (perfusate z12) | $V_{\mathrm{vas\_z12}}$ | $6.11$ | mmol/l | concentration |
| $k_{\mathrm{vas\_z13}}$ | `k_vas_z13` | potassium (perfusate z13) | $V_{\mathrm{vas\_z13}}$ | $6.11$ | mmol/l | concentration |
| $k_{\mathrm{vas\_z14}}$ | `k_vas_z14` | potassium (perfusate z14) | $V_{\mathrm{vas\_z14}}$ | $6.11$ | mmol/l | concentration |
| $k_{\mathrm{vas\_z15}}$ | `k_vas_z15` | potassium (perfusate z15) | $V_{\mathrm{vas\_z15}}$ | $6.11$ | mmol/l | concentration |
| $k_{\mathrm{vas\_z16}}$ | `k_vas_z16` | potassium (perfusate z16) | $V_{\mathrm{vas\_z16}}$ | $6.11$ | mmol/l | concentration |
| $k_{\mathrm{vas\_z17}}$ | `k_vas_z17` | potassium (perfusate z17) | $V_{\mathrm{vas\_z17}}$ | $6.11$ | mmol/l | concentration |
| $k_{\mathrm{vas\_z18}}$ | `k_vas_z18` | potassium (perfusate z18) | $V_{\mathrm{vas\_z18}}$ | $6.11$ | mmol/l | concentration |
| $k_{\mathrm{vas\_z19}}$ | `k_vas_z19` | potassium (perfusate z19) | $V_{\mathrm{vas\_z19}}$ | $6.11$ | mmol/l | concentration |
| $k_{\mathrm{vas\_z20}}$ | `k_vas_z20` | potassium (perfusate z20) | $V_{\mathrm{vas\_z20}}$ | $6.11$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{vas\_z1}}$ | `alt_vas_z1` | ALT (perfusate z1) | $V_{\mathrm{vas\_z1}}$ | $0$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{vas\_z2}}$ | `alt_vas_z2` | ALT (perfusate z2) | $V_{\mathrm{vas\_z2}}$ | $0$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{vas\_z3}}$ | `alt_vas_z3` | ALT (perfusate z3) | $V_{\mathrm{vas\_z3}}$ | $0$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{vas\_z4}}$ | `alt_vas_z4` | ALT (perfusate z4) | $V_{\mathrm{vas\_z4}}$ | $0$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{vas\_z5}}$ | `alt_vas_z5` | ALT (perfusate z5) | $V_{\mathrm{vas\_z5}}$ | $0$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{vas\_z6}}$ | `alt_vas_z6` | ALT (perfusate z6) | $V_{\mathrm{vas\_z6}}$ | $0$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{vas\_z7}}$ | `alt_vas_z7` | ALT (perfusate z7) | $V_{\mathrm{vas\_z7}}$ | $0$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{vas\_z8}}$ | `alt_vas_z8` | ALT (perfusate z8) | $V_{\mathrm{vas\_z8}}$ | $0$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{vas\_z9}}$ | `alt_vas_z9` | ALT (perfusate z9) | $V_{\mathrm{vas\_z9}}$ | $0$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{vas\_z10}}$ | `alt_vas_z10` | ALT (perfusate z10) | $V_{\mathrm{vas\_z10}}$ | $0$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{vas\_z11}}$ | `alt_vas_z11` | ALT (perfusate z11) | $V_{\mathrm{vas\_z11}}$ | $0$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{vas\_z12}}$ | `alt_vas_z12` | ALT (perfusate z12) | $V_{\mathrm{vas\_z12}}$ | $0$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{vas\_z13}}$ | `alt_vas_z13` | ALT (perfusate z13) | $V_{\mathrm{vas\_z13}}$ | $0$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{vas\_z14}}$ | `alt_vas_z14` | ALT (perfusate z14) | $V_{\mathrm{vas\_z14}}$ | $0$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{vas\_z15}}$ | `alt_vas_z15` | ALT (perfusate z15) | $V_{\mathrm{vas\_z15}}$ | $0$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{vas\_z16}}$ | `alt_vas_z16` | ALT (perfusate z16) | $V_{\mathrm{vas\_z16}}$ | $0$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{vas\_z17}}$ | `alt_vas_z17` | ALT (perfusate z17) | $V_{\mathrm{vas\_z17}}$ | $0$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{vas\_z18}}$ | `alt_vas_z18` | ALT (perfusate z18) | $V_{\mathrm{vas\_z18}}$ | $0$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{vas\_z19}}$ | `alt_vas_z19` | ALT (perfusate z19) | $V_{\mathrm{vas\_z19}}$ | $0$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{vas\_z20}}$ | `alt_vas_z20` | ALT (perfusate z20) | $V_{\mathrm{vas\_z20}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{vas\_z1}}$ | `ast_vas_z1` | AST (perfusate z1) | $V_{\mathrm{vas\_z1}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{vas\_z2}}$ | `ast_vas_z2` | AST (perfusate z2) | $V_{\mathrm{vas\_z2}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{vas\_z3}}$ | `ast_vas_z3` | AST (perfusate z3) | $V_{\mathrm{vas\_z3}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{vas\_z4}}$ | `ast_vas_z4` | AST (perfusate z4) | $V_{\mathrm{vas\_z4}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{vas\_z5}}$ | `ast_vas_z5` | AST (perfusate z5) | $V_{\mathrm{vas\_z5}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{vas\_z6}}$ | `ast_vas_z6` | AST (perfusate z6) | $V_{\mathrm{vas\_z6}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{vas\_z7}}$ | `ast_vas_z7` | AST (perfusate z7) | $V_{\mathrm{vas\_z7}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{vas\_z8}}$ | `ast_vas_z8` | AST (perfusate z8) | $V_{\mathrm{vas\_z8}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{vas\_z9}}$ | `ast_vas_z9` | AST (perfusate z9) | $V_{\mathrm{vas\_z9}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{vas\_z10}}$ | `ast_vas_z10` | AST (perfusate z10) | $V_{\mathrm{vas\_z10}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{vas\_z11}}$ | `ast_vas_z11` | AST (perfusate z11) | $V_{\mathrm{vas\_z11}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{vas\_z12}}$ | `ast_vas_z12` | AST (perfusate z12) | $V_{\mathrm{vas\_z12}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{vas\_z13}}$ | `ast_vas_z13` | AST (perfusate z13) | $V_{\mathrm{vas\_z13}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{vas\_z14}}$ | `ast_vas_z14` | AST (perfusate z14) | $V_{\mathrm{vas\_z14}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{vas\_z15}}$ | `ast_vas_z15` | AST (perfusate z15) | $V_{\mathrm{vas\_z15}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{vas\_z16}}$ | `ast_vas_z16` | AST (perfusate z16) | $V_{\mathrm{vas\_z16}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{vas\_z17}}$ | `ast_vas_z17` | AST (perfusate z17) | $V_{\mathrm{vas\_z17}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{vas\_z18}}$ | `ast_vas_z18` | AST (perfusate z18) | $V_{\mathrm{vas\_z18}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{vas\_z19}}$ | `ast_vas_z19` | AST (perfusate z19) | $V_{\mathrm{vas\_z19}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{vas\_z20}}$ | `ast_vas_z20` | AST (perfusate z20) | $V_{\mathrm{vas\_z20}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{vas\_z1}}$ | `ldh_vas_z1` | LDH (perfusate z1) | $V_{\mathrm{vas\_z1}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{vas\_z2}}$ | `ldh_vas_z2` | LDH (perfusate z2) | $V_{\mathrm{vas\_z2}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{vas\_z3}}$ | `ldh_vas_z3` | LDH (perfusate z3) | $V_{\mathrm{vas\_z3}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{vas\_z4}}$ | `ldh_vas_z4` | LDH (perfusate z4) | $V_{\mathrm{vas\_z4}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{vas\_z5}}$ | `ldh_vas_z5` | LDH (perfusate z5) | $V_{\mathrm{vas\_z5}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{vas\_z6}}$ | `ldh_vas_z6` | LDH (perfusate z6) | $V_{\mathrm{vas\_z6}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{vas\_z7}}$ | `ldh_vas_z7` | LDH (perfusate z7) | $V_{\mathrm{vas\_z7}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{vas\_z8}}$ | `ldh_vas_z8` | LDH (perfusate z8) | $V_{\mathrm{vas\_z8}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{vas\_z9}}$ | `ldh_vas_z9` | LDH (perfusate z9) | $V_{\mathrm{vas\_z9}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{vas\_z10}}$ | `ldh_vas_z10` | LDH (perfusate z10) | $V_{\mathrm{vas\_z10}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{vas\_z11}}$ | `ldh_vas_z11` | LDH (perfusate z11) | $V_{\mathrm{vas\_z11}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{vas\_z12}}$ | `ldh_vas_z12` | LDH (perfusate z12) | $V_{\mathrm{vas\_z12}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{vas\_z13}}$ | `ldh_vas_z13` | LDH (perfusate z13) | $V_{\mathrm{vas\_z13}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{vas\_z14}}$ | `ldh_vas_z14` | LDH (perfusate z14) | $V_{\mathrm{vas\_z14}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{vas\_z15}}$ | `ldh_vas_z15` | LDH (perfusate z15) | $V_{\mathrm{vas\_z15}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{vas\_z16}}$ | `ldh_vas_z16` | LDH (perfusate z16) | $V_{\mathrm{vas\_z16}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{vas\_z17}}$ | `ldh_vas_z17` | LDH (perfusate z17) | $V_{\mathrm{vas\_z17}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{vas\_z18}}$ | `ldh_vas_z18` | LDH (perfusate z18) | $V_{\mathrm{vas\_z18}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{vas\_z19}}$ | `ldh_vas_z19` | LDH (perfusate z19) | $V_{\mathrm{vas\_z19}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{vas\_z20}}$ | `ldh_vas_z20` | LDH (perfusate z20) | $V_{\mathrm{vas\_z20}}$ | $0$ | mmol/l | concentration |
| $\mathrm{damp}_{\mathrm{vas\_z1}}$ | `damp_vas_z1` | tracer damp (perfusate z1) | $V_{\mathrm{vas\_z1}}$ | $0$ | mmol/l | concentration |
| $\mathrm{damp}_{\mathrm{vas\_z2}}$ | `damp_vas_z2` | tracer damp (perfusate z2) | $V_{\mathrm{vas\_z2}}$ | $0$ | mmol/l | concentration |
| $\mathrm{damp}_{\mathrm{vas\_z3}}$ | `damp_vas_z3` | tracer damp (perfusate z3) | $V_{\mathrm{vas\_z3}}$ | $0$ | mmol/l | concentration |
| $\mathrm{damp}_{\mathrm{vas\_z4}}$ | `damp_vas_z4` | tracer damp (perfusate z4) | $V_{\mathrm{vas\_z4}}$ | $0$ | mmol/l | concentration |
| $\mathrm{damp}_{\mathrm{vas\_z5}}$ | `damp_vas_z5` | tracer damp (perfusate z5) | $V_{\mathrm{vas\_z5}}$ | $0$ | mmol/l | concentration |
| $\mathrm{damp}_{\mathrm{vas\_z6}}$ | `damp_vas_z6` | tracer damp (perfusate z6) | $V_{\mathrm{vas\_z6}}$ | $0$ | mmol/l | concentration |
| $\mathrm{damp}_{\mathrm{vas\_z7}}$ | `damp_vas_z7` | tracer damp (perfusate z7) | $V_{\mathrm{vas\_z7}}$ | $0$ | mmol/l | concentration |
| $\mathrm{damp}_{\mathrm{vas\_z8}}$ | `damp_vas_z8` | tracer damp (perfusate z8) | $V_{\mathrm{vas\_z8}}$ | $0$ | mmol/l | concentration |
| $\mathrm{damp}_{\mathrm{vas\_z9}}$ | `damp_vas_z9` | tracer damp (perfusate z9) | $V_{\mathrm{vas\_z9}}$ | $0$ | mmol/l | concentration |
| $\mathrm{damp}_{\mathrm{vas\_z10}}$ | `damp_vas_z10` | tracer damp (perfusate z10) | $V_{\mathrm{vas\_z10}}$ | $0$ | mmol/l | concentration |
| $\mathrm{damp}_{\mathrm{vas\_z11}}$ | `damp_vas_z11` | tracer damp (perfusate z11) | $V_{\mathrm{vas\_z11}}$ | $0$ | mmol/l | concentration |
| $\mathrm{damp}_{\mathrm{vas\_z12}}$ | `damp_vas_z12` | tracer damp (perfusate z12) | $V_{\mathrm{vas\_z12}}$ | $0$ | mmol/l | concentration |
| $\mathrm{damp}_{\mathrm{vas\_z13}}$ | `damp_vas_z13` | tracer damp (perfusate z13) | $V_{\mathrm{vas\_z13}}$ | $0$ | mmol/l | concentration |
| $\mathrm{damp}_{\mathrm{vas\_z14}}$ | `damp_vas_z14` | tracer damp (perfusate z14) | $V_{\mathrm{vas\_z14}}$ | $0$ | mmol/l | concentration |
| $\mathrm{damp}_{\mathrm{vas\_z15}}$ | `damp_vas_z15` | tracer damp (perfusate z15) | $V_{\mathrm{vas\_z15}}$ | $0$ | mmol/l | concentration |
| $\mathrm{damp}_{\mathrm{vas\_z16}}$ | `damp_vas_z16` | tracer damp (perfusate z16) | $V_{\mathrm{vas\_z16}}$ | $0$ | mmol/l | concentration |
| $\mathrm{damp}_{\mathrm{vas\_z17}}$ | `damp_vas_z17` | tracer damp (perfusate z17) | $V_{\mathrm{vas\_z17}}$ | $0$ | mmol/l | concentration |
| $\mathrm{damp}_{\mathrm{vas\_z18}}$ | `damp_vas_z18` | tracer damp (perfusate z18) | $V_{\mathrm{vas\_z18}}$ | $0$ | mmol/l | concentration |
| $\mathrm{damp}_{\mathrm{vas\_z19}}$ | `damp_vas_z19` | tracer damp (perfusate z19) | $V_{\mathrm{vas\_z19}}$ | $0$ | mmol/l | concentration |
| $\mathrm{damp}_{\mathrm{vas\_z20}}$ | `damp_vas_z20` | tracer damp (perfusate z20) | $V_{\mathrm{vas\_z20}}$ | $0$ | mmol/l | concentration |
| $\mathrm{hbo2}_{\mathrm{vas\_z1}}$ | `hbo2_vas_z1` | tracer hbo2 (perfusate z1) | $V_{\mathrm{vas\_z1}}$ | $0$ | mmol/l | concentration |
| $\mathrm{hbo2}_{\mathrm{vas\_z2}}$ | `hbo2_vas_z2` | tracer hbo2 (perfusate z2) | $V_{\mathrm{vas\_z2}}$ | $0$ | mmol/l | concentration |
| $\mathrm{hbo2}_{\mathrm{vas\_z3}}$ | `hbo2_vas_z3` | tracer hbo2 (perfusate z3) | $V_{\mathrm{vas\_z3}}$ | $0$ | mmol/l | concentration |
| $\mathrm{hbo2}_{\mathrm{vas\_z4}}$ | `hbo2_vas_z4` | tracer hbo2 (perfusate z4) | $V_{\mathrm{vas\_z4}}$ | $0$ | mmol/l | concentration |
| $\mathrm{hbo2}_{\mathrm{vas\_z5}}$ | `hbo2_vas_z5` | tracer hbo2 (perfusate z5) | $V_{\mathrm{vas\_z5}}$ | $0$ | mmol/l | concentration |
| $\mathrm{hbo2}_{\mathrm{vas\_z6}}$ | `hbo2_vas_z6` | tracer hbo2 (perfusate z6) | $V_{\mathrm{vas\_z6}}$ | $0$ | mmol/l | concentration |
| $\mathrm{hbo2}_{\mathrm{vas\_z7}}$ | `hbo2_vas_z7` | tracer hbo2 (perfusate z7) | $V_{\mathrm{vas\_z7}}$ | $0$ | mmol/l | concentration |
| $\mathrm{hbo2}_{\mathrm{vas\_z8}}$ | `hbo2_vas_z8` | tracer hbo2 (perfusate z8) | $V_{\mathrm{vas\_z8}}$ | $0$ | mmol/l | concentration |
| $\mathrm{hbo2}_{\mathrm{vas\_z9}}$ | `hbo2_vas_z9` | tracer hbo2 (perfusate z9) | $V_{\mathrm{vas\_z9}}$ | $0$ | mmol/l | concentration |
| $\mathrm{hbo2}_{\mathrm{vas\_z10}}$ | `hbo2_vas_z10` | tracer hbo2 (perfusate z10) | $V_{\mathrm{vas\_z10}}$ | $0$ | mmol/l | concentration |
| $\mathrm{hbo2}_{\mathrm{vas\_z11}}$ | `hbo2_vas_z11` | tracer hbo2 (perfusate z11) | $V_{\mathrm{vas\_z11}}$ | $0$ | mmol/l | concentration |
| $\mathrm{hbo2}_{\mathrm{vas\_z12}}$ | `hbo2_vas_z12` | tracer hbo2 (perfusate z12) | $V_{\mathrm{vas\_z12}}$ | $0$ | mmol/l | concentration |
| $\mathrm{hbo2}_{\mathrm{vas\_z13}}$ | `hbo2_vas_z13` | tracer hbo2 (perfusate z13) | $V_{\mathrm{vas\_z13}}$ | $0$ | mmol/l | concentration |
| $\mathrm{hbo2}_{\mathrm{vas\_z14}}$ | `hbo2_vas_z14` | tracer hbo2 (perfusate z14) | $V_{\mathrm{vas\_z14}}$ | $0$ | mmol/l | concentration |
| $\mathrm{hbo2}_{\mathrm{vas\_z15}}$ | `hbo2_vas_z15` | tracer hbo2 (perfusate z15) | $V_{\mathrm{vas\_z15}}$ | $0$ | mmol/l | concentration |
| $\mathrm{hbo2}_{\mathrm{vas\_z16}}$ | `hbo2_vas_z16` | tracer hbo2 (perfusate z16) | $V_{\mathrm{vas\_z16}}$ | $0$ | mmol/l | concentration |
| $\mathrm{hbo2}_{\mathrm{vas\_z17}}$ | `hbo2_vas_z17` | tracer hbo2 (perfusate z17) | $V_{\mathrm{vas\_z17}}$ | $0$ | mmol/l | concentration |
| $\mathrm{hbo2}_{\mathrm{vas\_z18}}$ | `hbo2_vas_z18` | tracer hbo2 (perfusate z18) | $V_{\mathrm{vas\_z18}}$ | $0$ | mmol/l | concentration |
| $\mathrm{hbo2}_{\mathrm{vas\_z19}}$ | `hbo2_vas_z19` | tracer hbo2 (perfusate z19) | $V_{\mathrm{vas\_z19}}$ | $0$ | mmol/l | concentration |
| $\mathrm{hbo2}_{\mathrm{vas\_z20}}$ | `hbo2_vas_z20` | tracer hbo2 (perfusate z20) | $V_{\mathrm{vas\_z20}}$ | $0$ | mmol/l | concentration |
| $\mathrm{tca}_{\mathrm{vas\_z1}}$ | `tca_vas_z1` | tracer tca (perfusate z1) | $V_{\mathrm{vas\_z1}}$ | $0$ | mmol/l | concentration |
| $\mathrm{tca}_{\mathrm{vas\_z2}}$ | `tca_vas_z2` | tracer tca (perfusate z2) | $V_{\mathrm{vas\_z2}}$ | $0$ | mmol/l | concentration |
| $\mathrm{tca}_{\mathrm{vas\_z3}}$ | `tca_vas_z3` | tracer tca (perfusate z3) | $V_{\mathrm{vas\_z3}}$ | $0$ | mmol/l | concentration |
| $\mathrm{tca}_{\mathrm{vas\_z4}}$ | `tca_vas_z4` | tracer tca (perfusate z4) | $V_{\mathrm{vas\_z4}}$ | $0$ | mmol/l | concentration |
| $\mathrm{tca}_{\mathrm{vas\_z5}}$ | `tca_vas_z5` | tracer tca (perfusate z5) | $V_{\mathrm{vas\_z5}}$ | $0$ | mmol/l | concentration |
| $\mathrm{tca}_{\mathrm{vas\_z6}}$ | `tca_vas_z6` | tracer tca (perfusate z6) | $V_{\mathrm{vas\_z6}}$ | $0$ | mmol/l | concentration |
| $\mathrm{tca}_{\mathrm{vas\_z7}}$ | `tca_vas_z7` | tracer tca (perfusate z7) | $V_{\mathrm{vas\_z7}}$ | $0$ | mmol/l | concentration |
| $\mathrm{tca}_{\mathrm{vas\_z8}}$ | `tca_vas_z8` | tracer tca (perfusate z8) | $V_{\mathrm{vas\_z8}}$ | $0$ | mmol/l | concentration |
| $\mathrm{tca}_{\mathrm{vas\_z9}}$ | `tca_vas_z9` | tracer tca (perfusate z9) | $V_{\mathrm{vas\_z9}}$ | $0$ | mmol/l | concentration |
| $\mathrm{tca}_{\mathrm{vas\_z10}}$ | `tca_vas_z10` | tracer tca (perfusate z10) | $V_{\mathrm{vas\_z10}}$ | $0$ | mmol/l | concentration |
| $\mathrm{tca}_{\mathrm{vas\_z11}}$ | `tca_vas_z11` | tracer tca (perfusate z11) | $V_{\mathrm{vas\_z11}}$ | $0$ | mmol/l | concentration |
| $\mathrm{tca}_{\mathrm{vas\_z12}}$ | `tca_vas_z12` | tracer tca (perfusate z12) | $V_{\mathrm{vas\_z12}}$ | $0$ | mmol/l | concentration |
| $\mathrm{tca}_{\mathrm{vas\_z13}}$ | `tca_vas_z13` | tracer tca (perfusate z13) | $V_{\mathrm{vas\_z13}}$ | $0$ | mmol/l | concentration |
| $\mathrm{tca}_{\mathrm{vas\_z14}}$ | `tca_vas_z14` | tracer tca (perfusate z14) | $V_{\mathrm{vas\_z14}}$ | $0$ | mmol/l | concentration |
| $\mathrm{tca}_{\mathrm{vas\_z15}}$ | `tca_vas_z15` | tracer tca (perfusate z15) | $V_{\mathrm{vas\_z15}}$ | $0$ | mmol/l | concentration |
| $\mathrm{tca}_{\mathrm{vas\_z16}}$ | `tca_vas_z16` | tracer tca (perfusate z16) | $V_{\mathrm{vas\_z16}}$ | $0$ | mmol/l | concentration |
| $\mathrm{tca}_{\mathrm{vas\_z17}}$ | `tca_vas_z17` | tracer tca (perfusate z17) | $V_{\mathrm{vas\_z17}}$ | $0$ | mmol/l | concentration |
| $\mathrm{tca}_{\mathrm{vas\_z18}}$ | `tca_vas_z18` | tracer tca (perfusate z18) | $V_{\mathrm{vas\_z18}}$ | $0$ | mmol/l | concentration |
| $\mathrm{tca}_{\mathrm{vas\_z19}}$ | `tca_vas_z19` | tracer tca (perfusate z19) | $V_{\mathrm{vas\_z19}}$ | $0$ | mmol/l | concentration |
| $\mathrm{tca}_{\mathrm{vas\_z20}}$ | `tca_vas_z20` | tracer tca (perfusate z20) | $V_{\mathrm{vas\_z20}}$ | $0$ | mmol/l | concentration |
| $\mathrm{glc}_{\mathrm{z1\_cell}}$ | `glc_z1_cell` | glucose (cells) | $V_{\mathrm{cell\_z1}}$ | $5$ | mmol/l | concentration |
| $\mathrm{glyc}_{\mathrm{z1\_cell}}$ | `glyc_z1_cell` | glycogen (cells) | $V_{\mathrm{cell\_z1}}$ | $291.972104569388$ | mmol/l | concentration |
| $\mathrm{o2}_{\mathrm{z1\_cell}}$ | `o2_z1_cell` | oxygen (cells) | $V_{\mathrm{cell\_z1}}$ | $0.085$ | mmol/l | concentration |
| $\mathrm{pyr}_{\mathrm{z1\_cell}}$ | `pyr_z1_cell` | pyruvate (cells) | $V_{\mathrm{cell\_z1}}$ | $0.8$ | mmol/l | concentration |
| $\mathrm{lac}_{\mathrm{z1\_cell}}$ | `lac_z1_cell` | lactate (cells) | $V_{\mathrm{cell\_z1}}$ | $1$ | mmol/l | concentration |
| $\mathrm{atp}_{\mathrm{z1\_cell}}$ | `atp_z1_cell` | ATP (cells) | $V_{\mathrm{cell\_z1}}$ | $3$ | mmol/l | concentration |
| $\mathrm{adp}_{\mathrm{z1\_cell}}$ | `adp_z1_cell` | ADP (cells) | $V_{\mathrm{cell\_z1}}$ | $1$ | mmol/l | concentration |
| $\mathrm{nad}_{\mathrm{z1\_cell}}$ | `nad_z1_cell` | NAD (cells) | $V_{\mathrm{cell\_z1}}$ | $0.1$ | mmol/l | concentration |
| $\mathrm{nadh}_{\mathrm{z1\_cell}}$ | `nadh_z1_cell` | NADH (cells) | $V_{\mathrm{cell\_z1}}$ | $3.9$ | mmol/l | concentration |
| $\mathrm{nadp}_{\mathrm{z1\_cell}}$ | `nadp_z1_cell` | NADP (cells) | $V_{\mathrm{cell\_z1}}$ | $0.03$ | mmol/l | concentration |
| $\mathrm{nadph}_{\mathrm{z1\_cell}}$ | `nadph_z1_cell` | NADPH (cells) | $V_{\mathrm{cell\_z1}}$ | $0.3$ | mmol/l | concentration |
| $\mathrm{ros}_{\mathrm{z1\_cell}}$ | `ros_z1_cell` | ROS (cells) | $V_{\mathrm{cell\_z1}}$ | $0$ | mmol/l | concentration |
| $\mathrm{gsh}_{\mathrm{z1\_cell}}$ | `gsh_z1_cell` | glutathione (cells) | $V_{\mathrm{cell\_z1}}$ | $1$ | mmol/l | concentration |
| $\mathrm{gssg}_{\mathrm{z1\_cell}}$ | `gssg_z1_cell` | glutathione disulfide (cells) | $V_{\mathrm{cell\_z1}}$ | $0$ | mmol/l | concentration |
| $k_{\mathrm{z1\_cell}}$ | `k_z1_cell` | potassium (cells) | $V_{\mathrm{cell\_z1}}$ | $140$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{z1\_cell}}$ | `alt_z1_cell` | ALT (cells) | $V_{\mathrm{cell\_z1}}$ | $1516.41272407661$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{z1\_cell}}$ | `ast_z1_cell` | AST (cells) | $V_{\mathrm{cell\_z1}}$ | $2047.26510124219$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{z1\_cell}}$ | `ldh_z1_cell` | LDH (cells) | $V_{\mathrm{cell\_z1}}$ | $1847.11187644981$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{z1\_dead}}$ | `alt_z1_dead` | ALT (necrotic cells) | $V_{\mathrm{cell\_z1}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{z1\_dead}}$ | `ast_z1_dead` | AST (necrotic cells) | $V_{\mathrm{cell\_z1}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{z1\_dead}}$ | `ldh_z1_dead` | LDH (necrotic cells) | $V_{\mathrm{cell\_z1}}$ | $0$ | mmol/l | concentration |
| $k_{\mathrm{z1\_dead}}$ | `k_z1_dead` | potassium (necrotic cells) | $V_{\mathrm{cell\_z1}}$ | $0$ | mmol/l | concentration |
| $\mathrm{hmgb1}_{\mathrm{z1\_cell}}$ | `hmgb1_z1_cell` | nuclear HMGB1 (cells) | $V_{\mathrm{cell\_z1}}$ | $0.001$ | mmol/l | concentration |
| $\mathrm{hmgb1c}_{\mathrm{z1\_cell}}$ | `hmgb1c_z1_cell` | cytoplasmic HMGB1 (cells) | $V_{\mathrm{cell\_z1}}$ | $0$ | mmol/l | concentration |
| $\mathrm{bsc}_{\mathrm{z1\_cell}}$ | `bsc_z1_cell` | bile salts (cells) | $V_{\mathrm{cell\_z1}}$ | $0.05$ | mmol/l | concentration |
| $\mathrm{suc}_{\mathrm{z1\_cell}}$ | `suc_z1_cell` | succinate of the ischemia (cells) | $V_{\mathrm{cell\_z1}}$ | $0$ | mmol/l | concentration |
| $\mathrm{fa}_{\mathrm{z1\_cell}}$ | `fa_z1_cell` | fatty acids (cells) | $V_{\mathrm{cell\_z1}}$ | $0$ | mmol/l | concentration |
| $\mathrm{glc}_{\mathrm{z2\_cell}}$ | `glc_z2_cell` | glucose (cells) | $V_{\mathrm{cell\_z2}}$ | $5$ | mmol/l | concentration |
| $\mathrm{glyc}_{\mathrm{z2\_cell}}$ | `glyc_z2_cell` | glycogen (cells) | $V_{\mathrm{cell\_z2}}$ | $291.972104569388$ | mmol/l | concentration |
| $\mathrm{o2}_{\mathrm{z2\_cell}}$ | `o2_z2_cell` | oxygen (cells) | $V_{\mathrm{cell\_z2}}$ | $0.085$ | mmol/l | concentration |
| $\mathrm{pyr}_{\mathrm{z2\_cell}}$ | `pyr_z2_cell` | pyruvate (cells) | $V_{\mathrm{cell\_z2}}$ | $0.8$ | mmol/l | concentration |
| $\mathrm{lac}_{\mathrm{z2\_cell}}$ | `lac_z2_cell` | lactate (cells) | $V_{\mathrm{cell\_z2}}$ | $1$ | mmol/l | concentration |
| $\mathrm{atp}_{\mathrm{z2\_cell}}$ | `atp_z2_cell` | ATP (cells) | $V_{\mathrm{cell\_z2}}$ | $3$ | mmol/l | concentration |
| $\mathrm{adp}_{\mathrm{z2\_cell}}$ | `adp_z2_cell` | ADP (cells) | $V_{\mathrm{cell\_z2}}$ | $1$ | mmol/l | concentration |
| $\mathrm{nad}_{\mathrm{z2\_cell}}$ | `nad_z2_cell` | NAD (cells) | $V_{\mathrm{cell\_z2}}$ | $0.1$ | mmol/l | concentration |
| $\mathrm{nadh}_{\mathrm{z2\_cell}}$ | `nadh_z2_cell` | NADH (cells) | $V_{\mathrm{cell\_z2}}$ | $3.9$ | mmol/l | concentration |
| $\mathrm{nadp}_{\mathrm{z2\_cell}}$ | `nadp_z2_cell` | NADP (cells) | $V_{\mathrm{cell\_z2}}$ | $0.03$ | mmol/l | concentration |
| $\mathrm{nadph}_{\mathrm{z2\_cell}}$ | `nadph_z2_cell` | NADPH (cells) | $V_{\mathrm{cell\_z2}}$ | $0.3$ | mmol/l | concentration |
| $\mathrm{ros}_{\mathrm{z2\_cell}}$ | `ros_z2_cell` | ROS (cells) | $V_{\mathrm{cell\_z2}}$ | $0$ | mmol/l | concentration |
| $\mathrm{gsh}_{\mathrm{z2\_cell}}$ | `gsh_z2_cell` | glutathione (cells) | $V_{\mathrm{cell\_z2}}$ | $1$ | mmol/l | concentration |
| $\mathrm{gssg}_{\mathrm{z2\_cell}}$ | `gssg_z2_cell` | glutathione disulfide (cells) | $V_{\mathrm{cell\_z2}}$ | $0$ | mmol/l | concentration |
| $k_{\mathrm{z2\_cell}}$ | `k_z2_cell` | potassium (cells) | $V_{\mathrm{cell\_z2}}$ | $140$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{z2\_cell}}$ | `alt_z2_cell` | ALT (cells) | $V_{\mathrm{cell\_z2}}$ | $1516.41272407661$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{z2\_cell}}$ | `ast_z2_cell` | AST (cells) | $V_{\mathrm{cell\_z2}}$ | $2047.26510124219$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{z2\_cell}}$ | `ldh_z2_cell` | LDH (cells) | $V_{\mathrm{cell\_z2}}$ | $1847.11187644981$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{z2\_dead}}$ | `alt_z2_dead` | ALT (necrotic cells) | $V_{\mathrm{cell\_z2}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{z2\_dead}}$ | `ast_z2_dead` | AST (necrotic cells) | $V_{\mathrm{cell\_z2}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{z2\_dead}}$ | `ldh_z2_dead` | LDH (necrotic cells) | $V_{\mathrm{cell\_z2}}$ | $0$ | mmol/l | concentration |
| $k_{\mathrm{z2\_dead}}$ | `k_z2_dead` | potassium (necrotic cells) | $V_{\mathrm{cell\_z2}}$ | $0$ | mmol/l | concentration |
| $\mathrm{hmgb1}_{\mathrm{z2\_cell}}$ | `hmgb1_z2_cell` | nuclear HMGB1 (cells) | $V_{\mathrm{cell\_z2}}$ | $0.001$ | mmol/l | concentration |
| $\mathrm{hmgb1c}_{\mathrm{z2\_cell}}$ | `hmgb1c_z2_cell` | cytoplasmic HMGB1 (cells) | $V_{\mathrm{cell\_z2}}$ | $0$ | mmol/l | concentration |
| $\mathrm{bsc}_{\mathrm{z2\_cell}}$ | `bsc_z2_cell` | bile salts (cells) | $V_{\mathrm{cell\_z2}}$ | $0.05$ | mmol/l | concentration |
| $\mathrm{suc}_{\mathrm{z2\_cell}}$ | `suc_z2_cell` | succinate of the ischemia (cells) | $V_{\mathrm{cell\_z2}}$ | $0$ | mmol/l | concentration |
| $\mathrm{fa}_{\mathrm{z2\_cell}}$ | `fa_z2_cell` | fatty acids (cells) | $V_{\mathrm{cell\_z2}}$ | $0$ | mmol/l | concentration |
| $\mathrm{glc}_{\mathrm{z3\_cell}}$ | `glc_z3_cell` | glucose (cells) | $V_{\mathrm{cell\_z3}}$ | $5$ | mmol/l | concentration |
| $\mathrm{glyc}_{\mathrm{z3\_cell}}$ | `glyc_z3_cell` | glycogen (cells) | $V_{\mathrm{cell\_z3}}$ | $291.972104569388$ | mmol/l | concentration |
| $\mathrm{o2}_{\mathrm{z3\_cell}}$ | `o2_z3_cell` | oxygen (cells) | $V_{\mathrm{cell\_z3}}$ | $0.085$ | mmol/l | concentration |
| $\mathrm{pyr}_{\mathrm{z3\_cell}}$ | `pyr_z3_cell` | pyruvate (cells) | $V_{\mathrm{cell\_z3}}$ | $0.8$ | mmol/l | concentration |
| $\mathrm{lac}_{\mathrm{z3\_cell}}$ | `lac_z3_cell` | lactate (cells) | $V_{\mathrm{cell\_z3}}$ | $1$ | mmol/l | concentration |
| $\mathrm{atp}_{\mathrm{z3\_cell}}$ | `atp_z3_cell` | ATP (cells) | $V_{\mathrm{cell\_z3}}$ | $3$ | mmol/l | concentration |
| $\mathrm{adp}_{\mathrm{z3\_cell}}$ | `adp_z3_cell` | ADP (cells) | $V_{\mathrm{cell\_z3}}$ | $1$ | mmol/l | concentration |
| $\mathrm{nad}_{\mathrm{z3\_cell}}$ | `nad_z3_cell` | NAD (cells) | $V_{\mathrm{cell\_z3}}$ | $0.1$ | mmol/l | concentration |
| $\mathrm{nadh}_{\mathrm{z3\_cell}}$ | `nadh_z3_cell` | NADH (cells) | $V_{\mathrm{cell\_z3}}$ | $3.9$ | mmol/l | concentration |
| $\mathrm{nadp}_{\mathrm{z3\_cell}}$ | `nadp_z3_cell` | NADP (cells) | $V_{\mathrm{cell\_z3}}$ | $0.03$ | mmol/l | concentration |
| $\mathrm{nadph}_{\mathrm{z3\_cell}}$ | `nadph_z3_cell` | NADPH (cells) | $V_{\mathrm{cell\_z3}}$ | $0.3$ | mmol/l | concentration |
| $\mathrm{ros}_{\mathrm{z3\_cell}}$ | `ros_z3_cell` | ROS (cells) | $V_{\mathrm{cell\_z3}}$ | $0$ | mmol/l | concentration |
| $\mathrm{gsh}_{\mathrm{z3\_cell}}$ | `gsh_z3_cell` | glutathione (cells) | $V_{\mathrm{cell\_z3}}$ | $1$ | mmol/l | concentration |
| $\mathrm{gssg}_{\mathrm{z3\_cell}}$ | `gssg_z3_cell` | glutathione disulfide (cells) | $V_{\mathrm{cell\_z3}}$ | $0$ | mmol/l | concentration |
| $k_{\mathrm{z3\_cell}}$ | `k_z3_cell` | potassium (cells) | $V_{\mathrm{cell\_z3}}$ | $140$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{z3\_cell}}$ | `alt_z3_cell` | ALT (cells) | $V_{\mathrm{cell\_z3}}$ | $1516.41272407661$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{z3\_cell}}$ | `ast_z3_cell` | AST (cells) | $V_{\mathrm{cell\_z3}}$ | $2047.26510124219$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{z3\_cell}}$ | `ldh_z3_cell` | LDH (cells) | $V_{\mathrm{cell\_z3}}$ | $1847.11187644981$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{z3\_dead}}$ | `alt_z3_dead` | ALT (necrotic cells) | $V_{\mathrm{cell\_z3}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{z3\_dead}}$ | `ast_z3_dead` | AST (necrotic cells) | $V_{\mathrm{cell\_z3}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{z3\_dead}}$ | `ldh_z3_dead` | LDH (necrotic cells) | $V_{\mathrm{cell\_z3}}$ | $0$ | mmol/l | concentration |
| $k_{\mathrm{z3\_dead}}$ | `k_z3_dead` | potassium (necrotic cells) | $V_{\mathrm{cell\_z3}}$ | $0$ | mmol/l | concentration |
| $\mathrm{hmgb1}_{\mathrm{z3\_cell}}$ | `hmgb1_z3_cell` | nuclear HMGB1 (cells) | $V_{\mathrm{cell\_z3}}$ | $0.001$ | mmol/l | concentration |
| $\mathrm{hmgb1c}_{\mathrm{z3\_cell}}$ | `hmgb1c_z3_cell` | cytoplasmic HMGB1 (cells) | $V_{\mathrm{cell\_z3}}$ | $0$ | mmol/l | concentration |
| $\mathrm{bsc}_{\mathrm{z3\_cell}}$ | `bsc_z3_cell` | bile salts (cells) | $V_{\mathrm{cell\_z3}}$ | $0.05$ | mmol/l | concentration |
| $\mathrm{suc}_{\mathrm{z3\_cell}}$ | `suc_z3_cell` | succinate of the ischemia (cells) | $V_{\mathrm{cell\_z3}}$ | $0$ | mmol/l | concentration |
| $\mathrm{fa}_{\mathrm{z3\_cell}}$ | `fa_z3_cell` | fatty acids (cells) | $V_{\mathrm{cell\_z3}}$ | $0$ | mmol/l | concentration |
| $\mathrm{glc}_{\mathrm{z4\_cell}}$ | `glc_z4_cell` | glucose (cells) | $V_{\mathrm{cell\_z4}}$ | $5$ | mmol/l | concentration |
| $\mathrm{glyc}_{\mathrm{z4\_cell}}$ | `glyc_z4_cell` | glycogen (cells) | $V_{\mathrm{cell\_z4}}$ | $291.972104569388$ | mmol/l | concentration |
| $\mathrm{o2}_{\mathrm{z4\_cell}}$ | `o2_z4_cell` | oxygen (cells) | $V_{\mathrm{cell\_z4}}$ | $0.085$ | mmol/l | concentration |
| $\mathrm{pyr}_{\mathrm{z4\_cell}}$ | `pyr_z4_cell` | pyruvate (cells) | $V_{\mathrm{cell\_z4}}$ | $0.8$ | mmol/l | concentration |
| $\mathrm{lac}_{\mathrm{z4\_cell}}$ | `lac_z4_cell` | lactate (cells) | $V_{\mathrm{cell\_z4}}$ | $1$ | mmol/l | concentration |
| $\mathrm{atp}_{\mathrm{z4\_cell}}$ | `atp_z4_cell` | ATP (cells) | $V_{\mathrm{cell\_z4}}$ | $3$ | mmol/l | concentration |
| $\mathrm{adp}_{\mathrm{z4\_cell}}$ | `adp_z4_cell` | ADP (cells) | $V_{\mathrm{cell\_z4}}$ | $1$ | mmol/l | concentration |
| $\mathrm{nad}_{\mathrm{z4\_cell}}$ | `nad_z4_cell` | NAD (cells) | $V_{\mathrm{cell\_z4}}$ | $0.1$ | mmol/l | concentration |
| $\mathrm{nadh}_{\mathrm{z4\_cell}}$ | `nadh_z4_cell` | NADH (cells) | $V_{\mathrm{cell\_z4}}$ | $3.9$ | mmol/l | concentration |
| $\mathrm{nadp}_{\mathrm{z4\_cell}}$ | `nadp_z4_cell` | NADP (cells) | $V_{\mathrm{cell\_z4}}$ | $0.03$ | mmol/l | concentration |
| $\mathrm{nadph}_{\mathrm{z4\_cell}}$ | `nadph_z4_cell` | NADPH (cells) | $V_{\mathrm{cell\_z4}}$ | $0.3$ | mmol/l | concentration |
| $\mathrm{ros}_{\mathrm{z4\_cell}}$ | `ros_z4_cell` | ROS (cells) | $V_{\mathrm{cell\_z4}}$ | $0$ | mmol/l | concentration |
| $\mathrm{gsh}_{\mathrm{z4\_cell}}$ | `gsh_z4_cell` | glutathione (cells) | $V_{\mathrm{cell\_z4}}$ | $1$ | mmol/l | concentration |
| $\mathrm{gssg}_{\mathrm{z4\_cell}}$ | `gssg_z4_cell` | glutathione disulfide (cells) | $V_{\mathrm{cell\_z4}}$ | $0$ | mmol/l | concentration |
| $k_{\mathrm{z4\_cell}}$ | `k_z4_cell` | potassium (cells) | $V_{\mathrm{cell\_z4}}$ | $140$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{z4\_cell}}$ | `alt_z4_cell` | ALT (cells) | $V_{\mathrm{cell\_z4}}$ | $1516.41272407661$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{z4\_cell}}$ | `ast_z4_cell` | AST (cells) | $V_{\mathrm{cell\_z4}}$ | $2047.26510124219$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{z4\_cell}}$ | `ldh_z4_cell` | LDH (cells) | $V_{\mathrm{cell\_z4}}$ | $1847.11187644981$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{z4\_dead}}$ | `alt_z4_dead` | ALT (necrotic cells) | $V_{\mathrm{cell\_z4}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{z4\_dead}}$ | `ast_z4_dead` | AST (necrotic cells) | $V_{\mathrm{cell\_z4}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{z4\_dead}}$ | `ldh_z4_dead` | LDH (necrotic cells) | $V_{\mathrm{cell\_z4}}$ | $0$ | mmol/l | concentration |
| $k_{\mathrm{z4\_dead}}$ | `k_z4_dead` | potassium (necrotic cells) | $V_{\mathrm{cell\_z4}}$ | $0$ | mmol/l | concentration |
| $\mathrm{hmgb1}_{\mathrm{z4\_cell}}$ | `hmgb1_z4_cell` | nuclear HMGB1 (cells) | $V_{\mathrm{cell\_z4}}$ | $0.001$ | mmol/l | concentration |
| $\mathrm{hmgb1c}_{\mathrm{z4\_cell}}$ | `hmgb1c_z4_cell` | cytoplasmic HMGB1 (cells) | $V_{\mathrm{cell\_z4}}$ | $0$ | mmol/l | concentration |
| $\mathrm{bsc}_{\mathrm{z4\_cell}}$ | `bsc_z4_cell` | bile salts (cells) | $V_{\mathrm{cell\_z4}}$ | $0.05$ | mmol/l | concentration |
| $\mathrm{suc}_{\mathrm{z4\_cell}}$ | `suc_z4_cell` | succinate of the ischemia (cells) | $V_{\mathrm{cell\_z4}}$ | $0$ | mmol/l | concentration |
| $\mathrm{fa}_{\mathrm{z4\_cell}}$ | `fa_z4_cell` | fatty acids (cells) | $V_{\mathrm{cell\_z4}}$ | $0$ | mmol/l | concentration |
| $\mathrm{glc}_{\mathrm{z5\_cell}}$ | `glc_z5_cell` | glucose (cells) | $V_{\mathrm{cell\_z5}}$ | $5$ | mmol/l | concentration |
| $\mathrm{glyc}_{\mathrm{z5\_cell}}$ | `glyc_z5_cell` | glycogen (cells) | $V_{\mathrm{cell\_z5}}$ | $291.972104569388$ | mmol/l | concentration |
| $\mathrm{o2}_{\mathrm{z5\_cell}}$ | `o2_z5_cell` | oxygen (cells) | $V_{\mathrm{cell\_z5}}$ | $0.085$ | mmol/l | concentration |
| $\mathrm{pyr}_{\mathrm{z5\_cell}}$ | `pyr_z5_cell` | pyruvate (cells) | $V_{\mathrm{cell\_z5}}$ | $0.8$ | mmol/l | concentration |
| $\mathrm{lac}_{\mathrm{z5\_cell}}$ | `lac_z5_cell` | lactate (cells) | $V_{\mathrm{cell\_z5}}$ | $1$ | mmol/l | concentration |
| $\mathrm{atp}_{\mathrm{z5\_cell}}$ | `atp_z5_cell` | ATP (cells) | $V_{\mathrm{cell\_z5}}$ | $3$ | mmol/l | concentration |
| $\mathrm{adp}_{\mathrm{z5\_cell}}$ | `adp_z5_cell` | ADP (cells) | $V_{\mathrm{cell\_z5}}$ | $1$ | mmol/l | concentration |
| $\mathrm{nad}_{\mathrm{z5\_cell}}$ | `nad_z5_cell` | NAD (cells) | $V_{\mathrm{cell\_z5}}$ | $0.1$ | mmol/l | concentration |
| $\mathrm{nadh}_{\mathrm{z5\_cell}}$ | `nadh_z5_cell` | NADH (cells) | $V_{\mathrm{cell\_z5}}$ | $3.9$ | mmol/l | concentration |
| $\mathrm{nadp}_{\mathrm{z5\_cell}}$ | `nadp_z5_cell` | NADP (cells) | $V_{\mathrm{cell\_z5}}$ | $0.03$ | mmol/l | concentration |
| $\mathrm{nadph}_{\mathrm{z5\_cell}}$ | `nadph_z5_cell` | NADPH (cells) | $V_{\mathrm{cell\_z5}}$ | $0.3$ | mmol/l | concentration |
| $\mathrm{ros}_{\mathrm{z5\_cell}}$ | `ros_z5_cell` | ROS (cells) | $V_{\mathrm{cell\_z5}}$ | $0$ | mmol/l | concentration |
| $\mathrm{gsh}_{\mathrm{z5\_cell}}$ | `gsh_z5_cell` | glutathione (cells) | $V_{\mathrm{cell\_z5}}$ | $1$ | mmol/l | concentration |
| $\mathrm{gssg}_{\mathrm{z5\_cell}}$ | `gssg_z5_cell` | glutathione disulfide (cells) | $V_{\mathrm{cell\_z5}}$ | $0$ | mmol/l | concentration |
| $k_{\mathrm{z5\_cell}}$ | `k_z5_cell` | potassium (cells) | $V_{\mathrm{cell\_z5}}$ | $140$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{z5\_cell}}$ | `alt_z5_cell` | ALT (cells) | $V_{\mathrm{cell\_z5}}$ | $1516.41272407661$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{z5\_cell}}$ | `ast_z5_cell` | AST (cells) | $V_{\mathrm{cell\_z5}}$ | $2047.26510124219$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{z5\_cell}}$ | `ldh_z5_cell` | LDH (cells) | $V_{\mathrm{cell\_z5}}$ | $1847.11187644981$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{z5\_dead}}$ | `alt_z5_dead` | ALT (necrotic cells) | $V_{\mathrm{cell\_z5}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{z5\_dead}}$ | `ast_z5_dead` | AST (necrotic cells) | $V_{\mathrm{cell\_z5}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{z5\_dead}}$ | `ldh_z5_dead` | LDH (necrotic cells) | $V_{\mathrm{cell\_z5}}$ | $0$ | mmol/l | concentration |
| $k_{\mathrm{z5\_dead}}$ | `k_z5_dead` | potassium (necrotic cells) | $V_{\mathrm{cell\_z5}}$ | $0$ | mmol/l | concentration |
| $\mathrm{hmgb1}_{\mathrm{z5\_cell}}$ | `hmgb1_z5_cell` | nuclear HMGB1 (cells) | $V_{\mathrm{cell\_z5}}$ | $0.001$ | mmol/l | concentration |
| $\mathrm{hmgb1c}_{\mathrm{z5\_cell}}$ | `hmgb1c_z5_cell` | cytoplasmic HMGB1 (cells) | $V_{\mathrm{cell\_z5}}$ | $0$ | mmol/l | concentration |
| $\mathrm{bsc}_{\mathrm{z5\_cell}}$ | `bsc_z5_cell` | bile salts (cells) | $V_{\mathrm{cell\_z5}}$ | $0.05$ | mmol/l | concentration |
| $\mathrm{suc}_{\mathrm{z5\_cell}}$ | `suc_z5_cell` | succinate of the ischemia (cells) | $V_{\mathrm{cell\_z5}}$ | $0$ | mmol/l | concentration |
| $\mathrm{fa}_{\mathrm{z5\_cell}}$ | `fa_z5_cell` | fatty acids (cells) | $V_{\mathrm{cell\_z5}}$ | $0$ | mmol/l | concentration |
| $\mathrm{glc}_{\mathrm{z6\_cell}}$ | `glc_z6_cell` | glucose (cells) | $V_{\mathrm{cell\_z6}}$ | $5$ | mmol/l | concentration |
| $\mathrm{glyc}_{\mathrm{z6\_cell}}$ | `glyc_z6_cell` | glycogen (cells) | $V_{\mathrm{cell\_z6}}$ | $291.972104569388$ | mmol/l | concentration |
| $\mathrm{o2}_{\mathrm{z6\_cell}}$ | `o2_z6_cell` | oxygen (cells) | $V_{\mathrm{cell\_z6}}$ | $0.085$ | mmol/l | concentration |
| $\mathrm{pyr}_{\mathrm{z6\_cell}}$ | `pyr_z6_cell` | pyruvate (cells) | $V_{\mathrm{cell\_z6}}$ | $0.8$ | mmol/l | concentration |
| $\mathrm{lac}_{\mathrm{z6\_cell}}$ | `lac_z6_cell` | lactate (cells) | $V_{\mathrm{cell\_z6}}$ | $1$ | mmol/l | concentration |
| $\mathrm{atp}_{\mathrm{z6\_cell}}$ | `atp_z6_cell` | ATP (cells) | $V_{\mathrm{cell\_z6}}$ | $3$ | mmol/l | concentration |
| $\mathrm{adp}_{\mathrm{z6\_cell}}$ | `adp_z6_cell` | ADP (cells) | $V_{\mathrm{cell\_z6}}$ | $1$ | mmol/l | concentration |
| $\mathrm{nad}_{\mathrm{z6\_cell}}$ | `nad_z6_cell` | NAD (cells) | $V_{\mathrm{cell\_z6}}$ | $0.1$ | mmol/l | concentration |
| $\mathrm{nadh}_{\mathrm{z6\_cell}}$ | `nadh_z6_cell` | NADH (cells) | $V_{\mathrm{cell\_z6}}$ | $3.9$ | mmol/l | concentration |
| $\mathrm{nadp}_{\mathrm{z6\_cell}}$ | `nadp_z6_cell` | NADP (cells) | $V_{\mathrm{cell\_z6}}$ | $0.03$ | mmol/l | concentration |
| $\mathrm{nadph}_{\mathrm{z6\_cell}}$ | `nadph_z6_cell` | NADPH (cells) | $V_{\mathrm{cell\_z6}}$ | $0.3$ | mmol/l | concentration |
| $\mathrm{ros}_{\mathrm{z6\_cell}}$ | `ros_z6_cell` | ROS (cells) | $V_{\mathrm{cell\_z6}}$ | $0$ | mmol/l | concentration |
| $\mathrm{gsh}_{\mathrm{z6\_cell}}$ | `gsh_z6_cell` | glutathione (cells) | $V_{\mathrm{cell\_z6}}$ | $1$ | mmol/l | concentration |
| $\mathrm{gssg}_{\mathrm{z6\_cell}}$ | `gssg_z6_cell` | glutathione disulfide (cells) | $V_{\mathrm{cell\_z6}}$ | $0$ | mmol/l | concentration |
| $k_{\mathrm{z6\_cell}}$ | `k_z6_cell` | potassium (cells) | $V_{\mathrm{cell\_z6}}$ | $140$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{z6\_cell}}$ | `alt_z6_cell` | ALT (cells) | $V_{\mathrm{cell\_z6}}$ | $1516.41272407661$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{z6\_cell}}$ | `ast_z6_cell` | AST (cells) | $V_{\mathrm{cell\_z6}}$ | $2047.26510124219$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{z6\_cell}}$ | `ldh_z6_cell` | LDH (cells) | $V_{\mathrm{cell\_z6}}$ | $1847.11187644981$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{z6\_dead}}$ | `alt_z6_dead` | ALT (necrotic cells) | $V_{\mathrm{cell\_z6}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{z6\_dead}}$ | `ast_z6_dead` | AST (necrotic cells) | $V_{\mathrm{cell\_z6}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{z6\_dead}}$ | `ldh_z6_dead` | LDH (necrotic cells) | $V_{\mathrm{cell\_z6}}$ | $0$ | mmol/l | concentration |
| $k_{\mathrm{z6\_dead}}$ | `k_z6_dead` | potassium (necrotic cells) | $V_{\mathrm{cell\_z6}}$ | $0$ | mmol/l | concentration |
| $\mathrm{hmgb1}_{\mathrm{z6\_cell}}$ | `hmgb1_z6_cell` | nuclear HMGB1 (cells) | $V_{\mathrm{cell\_z6}}$ | $0.001$ | mmol/l | concentration |
| $\mathrm{hmgb1c}_{\mathrm{z6\_cell}}$ | `hmgb1c_z6_cell` | cytoplasmic HMGB1 (cells) | $V_{\mathrm{cell\_z6}}$ | $0$ | mmol/l | concentration |
| $\mathrm{bsc}_{\mathrm{z6\_cell}}$ | `bsc_z6_cell` | bile salts (cells) | $V_{\mathrm{cell\_z6}}$ | $0.05$ | mmol/l | concentration |
| $\mathrm{suc}_{\mathrm{z6\_cell}}$ | `suc_z6_cell` | succinate of the ischemia (cells) | $V_{\mathrm{cell\_z6}}$ | $0$ | mmol/l | concentration |
| $\mathrm{fa}_{\mathrm{z6\_cell}}$ | `fa_z6_cell` | fatty acids (cells) | $V_{\mathrm{cell\_z6}}$ | $0$ | mmol/l | concentration |
| $\mathrm{glc}_{\mathrm{z7\_cell}}$ | `glc_z7_cell` | glucose (cells) | $V_{\mathrm{cell\_z7}}$ | $5$ | mmol/l | concentration |
| $\mathrm{glyc}_{\mathrm{z7\_cell}}$ | `glyc_z7_cell` | glycogen (cells) | $V_{\mathrm{cell\_z7}}$ | $291.972104569388$ | mmol/l | concentration |
| $\mathrm{o2}_{\mathrm{z7\_cell}}$ | `o2_z7_cell` | oxygen (cells) | $V_{\mathrm{cell\_z7}}$ | $0.085$ | mmol/l | concentration |
| $\mathrm{pyr}_{\mathrm{z7\_cell}}$ | `pyr_z7_cell` | pyruvate (cells) | $V_{\mathrm{cell\_z7}}$ | $0.8$ | mmol/l | concentration |
| $\mathrm{lac}_{\mathrm{z7\_cell}}$ | `lac_z7_cell` | lactate (cells) | $V_{\mathrm{cell\_z7}}$ | $1$ | mmol/l | concentration |
| $\mathrm{atp}_{\mathrm{z7\_cell}}$ | `atp_z7_cell` | ATP (cells) | $V_{\mathrm{cell\_z7}}$ | $3$ | mmol/l | concentration |
| $\mathrm{adp}_{\mathrm{z7\_cell}}$ | `adp_z7_cell` | ADP (cells) | $V_{\mathrm{cell\_z7}}$ | $1$ | mmol/l | concentration |
| $\mathrm{nad}_{\mathrm{z7\_cell}}$ | `nad_z7_cell` | NAD (cells) | $V_{\mathrm{cell\_z7}}$ | $0.1$ | mmol/l | concentration |
| $\mathrm{nadh}_{\mathrm{z7\_cell}}$ | `nadh_z7_cell` | NADH (cells) | $V_{\mathrm{cell\_z7}}$ | $3.9$ | mmol/l | concentration |
| $\mathrm{nadp}_{\mathrm{z7\_cell}}$ | `nadp_z7_cell` | NADP (cells) | $V_{\mathrm{cell\_z7}}$ | $0.03$ | mmol/l | concentration |
| $\mathrm{nadph}_{\mathrm{z7\_cell}}$ | `nadph_z7_cell` | NADPH (cells) | $V_{\mathrm{cell\_z7}}$ | $0.3$ | mmol/l | concentration |
| $\mathrm{ros}_{\mathrm{z7\_cell}}$ | `ros_z7_cell` | ROS (cells) | $V_{\mathrm{cell\_z7}}$ | $0$ | mmol/l | concentration |
| $\mathrm{gsh}_{\mathrm{z7\_cell}}$ | `gsh_z7_cell` | glutathione (cells) | $V_{\mathrm{cell\_z7}}$ | $1$ | mmol/l | concentration |
| $\mathrm{gssg}_{\mathrm{z7\_cell}}$ | `gssg_z7_cell` | glutathione disulfide (cells) | $V_{\mathrm{cell\_z7}}$ | $0$ | mmol/l | concentration |
| $k_{\mathrm{z7\_cell}}$ | `k_z7_cell` | potassium (cells) | $V_{\mathrm{cell\_z7}}$ | $140$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{z7\_cell}}$ | `alt_z7_cell` | ALT (cells) | $V_{\mathrm{cell\_z7}}$ | $1516.41272407661$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{z7\_cell}}$ | `ast_z7_cell` | AST (cells) | $V_{\mathrm{cell\_z7}}$ | $2047.26510124219$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{z7\_cell}}$ | `ldh_z7_cell` | LDH (cells) | $V_{\mathrm{cell\_z7}}$ | $1847.11187644981$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{z7\_dead}}$ | `alt_z7_dead` | ALT (necrotic cells) | $V_{\mathrm{cell\_z7}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{z7\_dead}}$ | `ast_z7_dead` | AST (necrotic cells) | $V_{\mathrm{cell\_z7}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{z7\_dead}}$ | `ldh_z7_dead` | LDH (necrotic cells) | $V_{\mathrm{cell\_z7}}$ | $0$ | mmol/l | concentration |
| $k_{\mathrm{z7\_dead}}$ | `k_z7_dead` | potassium (necrotic cells) | $V_{\mathrm{cell\_z7}}$ | $0$ | mmol/l | concentration |
| $\mathrm{hmgb1}_{\mathrm{z7\_cell}}$ | `hmgb1_z7_cell` | nuclear HMGB1 (cells) | $V_{\mathrm{cell\_z7}}$ | $0.001$ | mmol/l | concentration |
| $\mathrm{hmgb1c}_{\mathrm{z7\_cell}}$ | `hmgb1c_z7_cell` | cytoplasmic HMGB1 (cells) | $V_{\mathrm{cell\_z7}}$ | $0$ | mmol/l | concentration |
| $\mathrm{bsc}_{\mathrm{z7\_cell}}$ | `bsc_z7_cell` | bile salts (cells) | $V_{\mathrm{cell\_z7}}$ | $0.05$ | mmol/l | concentration |
| $\mathrm{suc}_{\mathrm{z7\_cell}}$ | `suc_z7_cell` | succinate of the ischemia (cells) | $V_{\mathrm{cell\_z7}}$ | $0$ | mmol/l | concentration |
| $\mathrm{fa}_{\mathrm{z7\_cell}}$ | `fa_z7_cell` | fatty acids (cells) | $V_{\mathrm{cell\_z7}}$ | $0$ | mmol/l | concentration |
| $\mathrm{glc}_{\mathrm{z8\_cell}}$ | `glc_z8_cell` | glucose (cells) | $V_{\mathrm{cell\_z8}}$ | $5$ | mmol/l | concentration |
| $\mathrm{glyc}_{\mathrm{z8\_cell}}$ | `glyc_z8_cell` | glycogen (cells) | $V_{\mathrm{cell\_z8}}$ | $291.972104569388$ | mmol/l | concentration |
| $\mathrm{o2}_{\mathrm{z8\_cell}}$ | `o2_z8_cell` | oxygen (cells) | $V_{\mathrm{cell\_z8}}$ | $0.085$ | mmol/l | concentration |
| $\mathrm{pyr}_{\mathrm{z8\_cell}}$ | `pyr_z8_cell` | pyruvate (cells) | $V_{\mathrm{cell\_z8}}$ | $0.8$ | mmol/l | concentration |
| $\mathrm{lac}_{\mathrm{z8\_cell}}$ | `lac_z8_cell` | lactate (cells) | $V_{\mathrm{cell\_z8}}$ | $1$ | mmol/l | concentration |
| $\mathrm{atp}_{\mathrm{z8\_cell}}$ | `atp_z8_cell` | ATP (cells) | $V_{\mathrm{cell\_z8}}$ | $3$ | mmol/l | concentration |
| $\mathrm{adp}_{\mathrm{z8\_cell}}$ | `adp_z8_cell` | ADP (cells) | $V_{\mathrm{cell\_z8}}$ | $1$ | mmol/l | concentration |
| $\mathrm{nad}_{\mathrm{z8\_cell}}$ | `nad_z8_cell` | NAD (cells) | $V_{\mathrm{cell\_z8}}$ | $0.1$ | mmol/l | concentration |
| $\mathrm{nadh}_{\mathrm{z8\_cell}}$ | `nadh_z8_cell` | NADH (cells) | $V_{\mathrm{cell\_z8}}$ | $3.9$ | mmol/l | concentration |
| $\mathrm{nadp}_{\mathrm{z8\_cell}}$ | `nadp_z8_cell` | NADP (cells) | $V_{\mathrm{cell\_z8}}$ | $0.03$ | mmol/l | concentration |
| $\mathrm{nadph}_{\mathrm{z8\_cell}}$ | `nadph_z8_cell` | NADPH (cells) | $V_{\mathrm{cell\_z8}}$ | $0.3$ | mmol/l | concentration |
| $\mathrm{ros}_{\mathrm{z8\_cell}}$ | `ros_z8_cell` | ROS (cells) | $V_{\mathrm{cell\_z8}}$ | $0$ | mmol/l | concentration |
| $\mathrm{gsh}_{\mathrm{z8\_cell}}$ | `gsh_z8_cell` | glutathione (cells) | $V_{\mathrm{cell\_z8}}$ | $1$ | mmol/l | concentration |
| $\mathrm{gssg}_{\mathrm{z8\_cell}}$ | `gssg_z8_cell` | glutathione disulfide (cells) | $V_{\mathrm{cell\_z8}}$ | $0$ | mmol/l | concentration |
| $k_{\mathrm{z8\_cell}}$ | `k_z8_cell` | potassium (cells) | $V_{\mathrm{cell\_z8}}$ | $140$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{z8\_cell}}$ | `alt_z8_cell` | ALT (cells) | $V_{\mathrm{cell\_z8}}$ | $1516.41272407661$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{z8\_cell}}$ | `ast_z8_cell` | AST (cells) | $V_{\mathrm{cell\_z8}}$ | $2047.26510124219$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{z8\_cell}}$ | `ldh_z8_cell` | LDH (cells) | $V_{\mathrm{cell\_z8}}$ | $1847.11187644981$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{z8\_dead}}$ | `alt_z8_dead` | ALT (necrotic cells) | $V_{\mathrm{cell\_z8}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{z8\_dead}}$ | `ast_z8_dead` | AST (necrotic cells) | $V_{\mathrm{cell\_z8}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{z8\_dead}}$ | `ldh_z8_dead` | LDH (necrotic cells) | $V_{\mathrm{cell\_z8}}$ | $0$ | mmol/l | concentration |
| $k_{\mathrm{z8\_dead}}$ | `k_z8_dead` | potassium (necrotic cells) | $V_{\mathrm{cell\_z8}}$ | $0$ | mmol/l | concentration |
| $\mathrm{hmgb1}_{\mathrm{z8\_cell}}$ | `hmgb1_z8_cell` | nuclear HMGB1 (cells) | $V_{\mathrm{cell\_z8}}$ | $0.001$ | mmol/l | concentration |
| $\mathrm{hmgb1c}_{\mathrm{z8\_cell}}$ | `hmgb1c_z8_cell` | cytoplasmic HMGB1 (cells) | $V_{\mathrm{cell\_z8}}$ | $0$ | mmol/l | concentration |
| $\mathrm{bsc}_{\mathrm{z8\_cell}}$ | `bsc_z8_cell` | bile salts (cells) | $V_{\mathrm{cell\_z8}}$ | $0.05$ | mmol/l | concentration |
| $\mathrm{suc}_{\mathrm{z8\_cell}}$ | `suc_z8_cell` | succinate of the ischemia (cells) | $V_{\mathrm{cell\_z8}}$ | $0$ | mmol/l | concentration |
| $\mathrm{fa}_{\mathrm{z8\_cell}}$ | `fa_z8_cell` | fatty acids (cells) | $V_{\mathrm{cell\_z8}}$ | $0$ | mmol/l | concentration |
| $\mathrm{glc}_{\mathrm{z9\_cell}}$ | `glc_z9_cell` | glucose (cells) | $V_{\mathrm{cell\_z9}}$ | $5$ | mmol/l | concentration |
| $\mathrm{glyc}_{\mathrm{z9\_cell}}$ | `glyc_z9_cell` | glycogen (cells) | $V_{\mathrm{cell\_z9}}$ | $291.972104569388$ | mmol/l | concentration |
| $\mathrm{o2}_{\mathrm{z9\_cell}}$ | `o2_z9_cell` | oxygen (cells) | $V_{\mathrm{cell\_z9}}$ | $0.085$ | mmol/l | concentration |
| $\mathrm{pyr}_{\mathrm{z9\_cell}}$ | `pyr_z9_cell` | pyruvate (cells) | $V_{\mathrm{cell\_z9}}$ | $0.8$ | mmol/l | concentration |
| $\mathrm{lac}_{\mathrm{z9\_cell}}$ | `lac_z9_cell` | lactate (cells) | $V_{\mathrm{cell\_z9}}$ | $1$ | mmol/l | concentration |
| $\mathrm{atp}_{\mathrm{z9\_cell}}$ | `atp_z9_cell` | ATP (cells) | $V_{\mathrm{cell\_z9}}$ | $3$ | mmol/l | concentration |
| $\mathrm{adp}_{\mathrm{z9\_cell}}$ | `adp_z9_cell` | ADP (cells) | $V_{\mathrm{cell\_z9}}$ | $1$ | mmol/l | concentration |
| $\mathrm{nad}_{\mathrm{z9\_cell}}$ | `nad_z9_cell` | NAD (cells) | $V_{\mathrm{cell\_z9}}$ | $0.1$ | mmol/l | concentration |
| $\mathrm{nadh}_{\mathrm{z9\_cell}}$ | `nadh_z9_cell` | NADH (cells) | $V_{\mathrm{cell\_z9}}$ | $3.9$ | mmol/l | concentration |
| $\mathrm{nadp}_{\mathrm{z9\_cell}}$ | `nadp_z9_cell` | NADP (cells) | $V_{\mathrm{cell\_z9}}$ | $0.03$ | mmol/l | concentration |
| $\mathrm{nadph}_{\mathrm{z9\_cell}}$ | `nadph_z9_cell` | NADPH (cells) | $V_{\mathrm{cell\_z9}}$ | $0.3$ | mmol/l | concentration |
| $\mathrm{ros}_{\mathrm{z9\_cell}}$ | `ros_z9_cell` | ROS (cells) | $V_{\mathrm{cell\_z9}}$ | $0$ | mmol/l | concentration |
| $\mathrm{gsh}_{\mathrm{z9\_cell}}$ | `gsh_z9_cell` | glutathione (cells) | $V_{\mathrm{cell\_z9}}$ | $1$ | mmol/l | concentration |
| $\mathrm{gssg}_{\mathrm{z9\_cell}}$ | `gssg_z9_cell` | glutathione disulfide (cells) | $V_{\mathrm{cell\_z9}}$ | $0$ | mmol/l | concentration |
| $k_{\mathrm{z9\_cell}}$ | `k_z9_cell` | potassium (cells) | $V_{\mathrm{cell\_z9}}$ | $140$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{z9\_cell}}$ | `alt_z9_cell` | ALT (cells) | $V_{\mathrm{cell\_z9}}$ | $1516.41272407661$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{z9\_cell}}$ | `ast_z9_cell` | AST (cells) | $V_{\mathrm{cell\_z9}}$ | $2047.26510124219$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{z9\_cell}}$ | `ldh_z9_cell` | LDH (cells) | $V_{\mathrm{cell\_z9}}$ | $1847.11187644981$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{z9\_dead}}$ | `alt_z9_dead` | ALT (necrotic cells) | $V_{\mathrm{cell\_z9}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{z9\_dead}}$ | `ast_z9_dead` | AST (necrotic cells) | $V_{\mathrm{cell\_z9}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{z9\_dead}}$ | `ldh_z9_dead` | LDH (necrotic cells) | $V_{\mathrm{cell\_z9}}$ | $0$ | mmol/l | concentration |
| $k_{\mathrm{z9\_dead}}$ | `k_z9_dead` | potassium (necrotic cells) | $V_{\mathrm{cell\_z9}}$ | $0$ | mmol/l | concentration |
| $\mathrm{hmgb1}_{\mathrm{z9\_cell}}$ | `hmgb1_z9_cell` | nuclear HMGB1 (cells) | $V_{\mathrm{cell\_z9}}$ | $0.001$ | mmol/l | concentration |
| $\mathrm{hmgb1c}_{\mathrm{z9\_cell}}$ | `hmgb1c_z9_cell` | cytoplasmic HMGB1 (cells) | $V_{\mathrm{cell\_z9}}$ | $0$ | mmol/l | concentration |
| $\mathrm{bsc}_{\mathrm{z9\_cell}}$ | `bsc_z9_cell` | bile salts (cells) | $V_{\mathrm{cell\_z9}}$ | $0.05$ | mmol/l | concentration |
| $\mathrm{suc}_{\mathrm{z9\_cell}}$ | `suc_z9_cell` | succinate of the ischemia (cells) | $V_{\mathrm{cell\_z9}}$ | $0$ | mmol/l | concentration |
| $\mathrm{fa}_{\mathrm{z9\_cell}}$ | `fa_z9_cell` | fatty acids (cells) | $V_{\mathrm{cell\_z9}}$ | $0$ | mmol/l | concentration |
| $\mathrm{glc}_{\mathrm{z10\_cell}}$ | `glc_z10_cell` | glucose (cells) | $V_{\mathrm{cell\_z10}}$ | $5$ | mmol/l | concentration |
| $\mathrm{glyc}_{\mathrm{z10\_cell}}$ | `glyc_z10_cell` | glycogen (cells) | $V_{\mathrm{cell\_z10}}$ | $291.972104569388$ | mmol/l | concentration |
| $\mathrm{o2}_{\mathrm{z10\_cell}}$ | `o2_z10_cell` | oxygen (cells) | $V_{\mathrm{cell\_z10}}$ | $0.085$ | mmol/l | concentration |
| $\mathrm{pyr}_{\mathrm{z10\_cell}}$ | `pyr_z10_cell` | pyruvate (cells) | $V_{\mathrm{cell\_z10}}$ | $0.8$ | mmol/l | concentration |
| $\mathrm{lac}_{\mathrm{z10\_cell}}$ | `lac_z10_cell` | lactate (cells) | $V_{\mathrm{cell\_z10}}$ | $1$ | mmol/l | concentration |
| $\mathrm{atp}_{\mathrm{z10\_cell}}$ | `atp_z10_cell` | ATP (cells) | $V_{\mathrm{cell\_z10}}$ | $3$ | mmol/l | concentration |
| $\mathrm{adp}_{\mathrm{z10\_cell}}$ | `adp_z10_cell` | ADP (cells) | $V_{\mathrm{cell\_z10}}$ | $1$ | mmol/l | concentration |
| $\mathrm{nad}_{\mathrm{z10\_cell}}$ | `nad_z10_cell` | NAD (cells) | $V_{\mathrm{cell\_z10}}$ | $0.1$ | mmol/l | concentration |
| $\mathrm{nadh}_{\mathrm{z10\_cell}}$ | `nadh_z10_cell` | NADH (cells) | $V_{\mathrm{cell\_z10}}$ | $3.9$ | mmol/l | concentration |
| $\mathrm{nadp}_{\mathrm{z10\_cell}}$ | `nadp_z10_cell` | NADP (cells) | $V_{\mathrm{cell\_z10}}$ | $0.03$ | mmol/l | concentration |
| $\mathrm{nadph}_{\mathrm{z10\_cell}}$ | `nadph_z10_cell` | NADPH (cells) | $V_{\mathrm{cell\_z10}}$ | $0.3$ | mmol/l | concentration |
| $\mathrm{ros}_{\mathrm{z10\_cell}}$ | `ros_z10_cell` | ROS (cells) | $V_{\mathrm{cell\_z10}}$ | $0$ | mmol/l | concentration |
| $\mathrm{gsh}_{\mathrm{z10\_cell}}$ | `gsh_z10_cell` | glutathione (cells) | $V_{\mathrm{cell\_z10}}$ | $1$ | mmol/l | concentration |
| $\mathrm{gssg}_{\mathrm{z10\_cell}}$ | `gssg_z10_cell` | glutathione disulfide (cells) | $V_{\mathrm{cell\_z10}}$ | $0$ | mmol/l | concentration |
| $k_{\mathrm{z10\_cell}}$ | `k_z10_cell` | potassium (cells) | $V_{\mathrm{cell\_z10}}$ | $140$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{z10\_cell}}$ | `alt_z10_cell` | ALT (cells) | $V_{\mathrm{cell\_z10}}$ | $1516.41272407661$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{z10\_cell}}$ | `ast_z10_cell` | AST (cells) | $V_{\mathrm{cell\_z10}}$ | $2047.26510124219$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{z10\_cell}}$ | `ldh_z10_cell` | LDH (cells) | $V_{\mathrm{cell\_z10}}$ | $1847.11187644981$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{z10\_dead}}$ | `alt_z10_dead` | ALT (necrotic cells) | $V_{\mathrm{cell\_z10}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{z10\_dead}}$ | `ast_z10_dead` | AST (necrotic cells) | $V_{\mathrm{cell\_z10}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{z10\_dead}}$ | `ldh_z10_dead` | LDH (necrotic cells) | $V_{\mathrm{cell\_z10}}$ | $0$ | mmol/l | concentration |
| $k_{\mathrm{z10\_dead}}$ | `k_z10_dead` | potassium (necrotic cells) | $V_{\mathrm{cell\_z10}}$ | $0$ | mmol/l | concentration |
| $\mathrm{hmgb1}_{\mathrm{z10\_cell}}$ | `hmgb1_z10_cell` | nuclear HMGB1 (cells) | $V_{\mathrm{cell\_z10}}$ | $0.001$ | mmol/l | concentration |
| $\mathrm{hmgb1c}_{\mathrm{z10\_cell}}$ | `hmgb1c_z10_cell` | cytoplasmic HMGB1 (cells) | $V_{\mathrm{cell\_z10}}$ | $0$ | mmol/l | concentration |
| $\mathrm{bsc}_{\mathrm{z10\_cell}}$ | `bsc_z10_cell` | bile salts (cells) | $V_{\mathrm{cell\_z10}}$ | $0.05$ | mmol/l | concentration |
| $\mathrm{suc}_{\mathrm{z10\_cell}}$ | `suc_z10_cell` | succinate of the ischemia (cells) | $V_{\mathrm{cell\_z10}}$ | $0$ | mmol/l | concentration |
| $\mathrm{fa}_{\mathrm{z10\_cell}}$ | `fa_z10_cell` | fatty acids (cells) | $V_{\mathrm{cell\_z10}}$ | $0$ | mmol/l | concentration |
| $\mathrm{glc}_{\mathrm{z11\_cell}}$ | `glc_z11_cell` | glucose (cells) | $V_{\mathrm{cell\_z11}}$ | $5$ | mmol/l | concentration |
| $\mathrm{glyc}_{\mathrm{z11\_cell}}$ | `glyc_z11_cell` | glycogen (cells) | $V_{\mathrm{cell\_z11}}$ | $291.972104569388$ | mmol/l | concentration |
| $\mathrm{o2}_{\mathrm{z11\_cell}}$ | `o2_z11_cell` | oxygen (cells) | $V_{\mathrm{cell\_z11}}$ | $0.085$ | mmol/l | concentration |
| $\mathrm{pyr}_{\mathrm{z11\_cell}}$ | `pyr_z11_cell` | pyruvate (cells) | $V_{\mathrm{cell\_z11}}$ | $0.8$ | mmol/l | concentration |
| $\mathrm{lac}_{\mathrm{z11\_cell}}$ | `lac_z11_cell` | lactate (cells) | $V_{\mathrm{cell\_z11}}$ | $1$ | mmol/l | concentration |
| $\mathrm{atp}_{\mathrm{z11\_cell}}$ | `atp_z11_cell` | ATP (cells) | $V_{\mathrm{cell\_z11}}$ | $3$ | mmol/l | concentration |
| $\mathrm{adp}_{\mathrm{z11\_cell}}$ | `adp_z11_cell` | ADP (cells) | $V_{\mathrm{cell\_z11}}$ | $1$ | mmol/l | concentration |
| $\mathrm{nad}_{\mathrm{z11\_cell}}$ | `nad_z11_cell` | NAD (cells) | $V_{\mathrm{cell\_z11}}$ | $0.1$ | mmol/l | concentration |
| $\mathrm{nadh}_{\mathrm{z11\_cell}}$ | `nadh_z11_cell` | NADH (cells) | $V_{\mathrm{cell\_z11}}$ | $3.9$ | mmol/l | concentration |
| $\mathrm{nadp}_{\mathrm{z11\_cell}}$ | `nadp_z11_cell` | NADP (cells) | $V_{\mathrm{cell\_z11}}$ | $0.03$ | mmol/l | concentration |
| $\mathrm{nadph}_{\mathrm{z11\_cell}}$ | `nadph_z11_cell` | NADPH (cells) | $V_{\mathrm{cell\_z11}}$ | $0.3$ | mmol/l | concentration |
| $\mathrm{ros}_{\mathrm{z11\_cell}}$ | `ros_z11_cell` | ROS (cells) | $V_{\mathrm{cell\_z11}}$ | $0$ | mmol/l | concentration |
| $\mathrm{gsh}_{\mathrm{z11\_cell}}$ | `gsh_z11_cell` | glutathione (cells) | $V_{\mathrm{cell\_z11}}$ | $1$ | mmol/l | concentration |
| $\mathrm{gssg}_{\mathrm{z11\_cell}}$ | `gssg_z11_cell` | glutathione disulfide (cells) | $V_{\mathrm{cell\_z11}}$ | $0$ | mmol/l | concentration |
| $k_{\mathrm{z11\_cell}}$ | `k_z11_cell` | potassium (cells) | $V_{\mathrm{cell\_z11}}$ | $140$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{z11\_cell}}$ | `alt_z11_cell` | ALT (cells) | $V_{\mathrm{cell\_z11}}$ | $1516.41272407661$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{z11\_cell}}$ | `ast_z11_cell` | AST (cells) | $V_{\mathrm{cell\_z11}}$ | $2047.26510124219$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{z11\_cell}}$ | `ldh_z11_cell` | LDH (cells) | $V_{\mathrm{cell\_z11}}$ | $1847.11187644981$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{z11\_dead}}$ | `alt_z11_dead` | ALT (necrotic cells) | $V_{\mathrm{cell\_z11}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{z11\_dead}}$ | `ast_z11_dead` | AST (necrotic cells) | $V_{\mathrm{cell\_z11}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{z11\_dead}}$ | `ldh_z11_dead` | LDH (necrotic cells) | $V_{\mathrm{cell\_z11}}$ | $0$ | mmol/l | concentration |
| $k_{\mathrm{z11\_dead}}$ | `k_z11_dead` | potassium (necrotic cells) | $V_{\mathrm{cell\_z11}}$ | $0$ | mmol/l | concentration |
| $\mathrm{hmgb1}_{\mathrm{z11\_cell}}$ | `hmgb1_z11_cell` | nuclear HMGB1 (cells) | $V_{\mathrm{cell\_z11}}$ | $0.001$ | mmol/l | concentration |
| $\mathrm{hmgb1c}_{\mathrm{z11\_cell}}$ | `hmgb1c_z11_cell` | cytoplasmic HMGB1 (cells) | $V_{\mathrm{cell\_z11}}$ | $0$ | mmol/l | concentration |
| $\mathrm{bsc}_{\mathrm{z11\_cell}}$ | `bsc_z11_cell` | bile salts (cells) | $V_{\mathrm{cell\_z11}}$ | $0.05$ | mmol/l | concentration |
| $\mathrm{suc}_{\mathrm{z11\_cell}}$ | `suc_z11_cell` | succinate of the ischemia (cells) | $V_{\mathrm{cell\_z11}}$ | $0$ | mmol/l | concentration |
| $\mathrm{fa}_{\mathrm{z11\_cell}}$ | `fa_z11_cell` | fatty acids (cells) | $V_{\mathrm{cell\_z11}}$ | $0$ | mmol/l | concentration |
| $\mathrm{glc}_{\mathrm{z12\_cell}}$ | `glc_z12_cell` | glucose (cells) | $V_{\mathrm{cell\_z12}}$ | $5$ | mmol/l | concentration |
| $\mathrm{glyc}_{\mathrm{z12\_cell}}$ | `glyc_z12_cell` | glycogen (cells) | $V_{\mathrm{cell\_z12}}$ | $291.972104569388$ | mmol/l | concentration |
| $\mathrm{o2}_{\mathrm{z12\_cell}}$ | `o2_z12_cell` | oxygen (cells) | $V_{\mathrm{cell\_z12}}$ | $0.085$ | mmol/l | concentration |
| $\mathrm{pyr}_{\mathrm{z12\_cell}}$ | `pyr_z12_cell` | pyruvate (cells) | $V_{\mathrm{cell\_z12}}$ | $0.8$ | mmol/l | concentration |
| $\mathrm{lac}_{\mathrm{z12\_cell}}$ | `lac_z12_cell` | lactate (cells) | $V_{\mathrm{cell\_z12}}$ | $1$ | mmol/l | concentration |
| $\mathrm{atp}_{\mathrm{z12\_cell}}$ | `atp_z12_cell` | ATP (cells) | $V_{\mathrm{cell\_z12}}$ | $3$ | mmol/l | concentration |
| $\mathrm{adp}_{\mathrm{z12\_cell}}$ | `adp_z12_cell` | ADP (cells) | $V_{\mathrm{cell\_z12}}$ | $1$ | mmol/l | concentration |
| $\mathrm{nad}_{\mathrm{z12\_cell}}$ | `nad_z12_cell` | NAD (cells) | $V_{\mathrm{cell\_z12}}$ | $0.1$ | mmol/l | concentration |
| $\mathrm{nadh}_{\mathrm{z12\_cell}}$ | `nadh_z12_cell` | NADH (cells) | $V_{\mathrm{cell\_z12}}$ | $3.9$ | mmol/l | concentration |
| $\mathrm{nadp}_{\mathrm{z12\_cell}}$ | `nadp_z12_cell` | NADP (cells) | $V_{\mathrm{cell\_z12}}$ | $0.03$ | mmol/l | concentration |
| $\mathrm{nadph}_{\mathrm{z12\_cell}}$ | `nadph_z12_cell` | NADPH (cells) | $V_{\mathrm{cell\_z12}}$ | $0.3$ | mmol/l | concentration |
| $\mathrm{ros}_{\mathrm{z12\_cell}}$ | `ros_z12_cell` | ROS (cells) | $V_{\mathrm{cell\_z12}}$ | $0$ | mmol/l | concentration |
| $\mathrm{gsh}_{\mathrm{z12\_cell}}$ | `gsh_z12_cell` | glutathione (cells) | $V_{\mathrm{cell\_z12}}$ | $1$ | mmol/l | concentration |
| $\mathrm{gssg}_{\mathrm{z12\_cell}}$ | `gssg_z12_cell` | glutathione disulfide (cells) | $V_{\mathrm{cell\_z12}}$ | $0$ | mmol/l | concentration |
| $k_{\mathrm{z12\_cell}}$ | `k_z12_cell` | potassium (cells) | $V_{\mathrm{cell\_z12}}$ | $140$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{z12\_cell}}$ | `alt_z12_cell` | ALT (cells) | $V_{\mathrm{cell\_z12}}$ | $1516.41272407661$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{z12\_cell}}$ | `ast_z12_cell` | AST (cells) | $V_{\mathrm{cell\_z12}}$ | $2047.26510124219$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{z12\_cell}}$ | `ldh_z12_cell` | LDH (cells) | $V_{\mathrm{cell\_z12}}$ | $1847.11187644981$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{z12\_dead}}$ | `alt_z12_dead` | ALT (necrotic cells) | $V_{\mathrm{cell\_z12}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{z12\_dead}}$ | `ast_z12_dead` | AST (necrotic cells) | $V_{\mathrm{cell\_z12}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{z12\_dead}}$ | `ldh_z12_dead` | LDH (necrotic cells) | $V_{\mathrm{cell\_z12}}$ | $0$ | mmol/l | concentration |
| $k_{\mathrm{z12\_dead}}$ | `k_z12_dead` | potassium (necrotic cells) | $V_{\mathrm{cell\_z12}}$ | $0$ | mmol/l | concentration |
| $\mathrm{hmgb1}_{\mathrm{z12\_cell}}$ | `hmgb1_z12_cell` | nuclear HMGB1 (cells) | $V_{\mathrm{cell\_z12}}$ | $0.001$ | mmol/l | concentration |
| $\mathrm{hmgb1c}_{\mathrm{z12\_cell}}$ | `hmgb1c_z12_cell` | cytoplasmic HMGB1 (cells) | $V_{\mathrm{cell\_z12}}$ | $0$ | mmol/l | concentration |
| $\mathrm{bsc}_{\mathrm{z12\_cell}}$ | `bsc_z12_cell` | bile salts (cells) | $V_{\mathrm{cell\_z12}}$ | $0.05$ | mmol/l | concentration |
| $\mathrm{suc}_{\mathrm{z12\_cell}}$ | `suc_z12_cell` | succinate of the ischemia (cells) | $V_{\mathrm{cell\_z12}}$ | $0$ | mmol/l | concentration |
| $\mathrm{fa}_{\mathrm{z12\_cell}}$ | `fa_z12_cell` | fatty acids (cells) | $V_{\mathrm{cell\_z12}}$ | $0$ | mmol/l | concentration |
| $\mathrm{glc}_{\mathrm{z13\_cell}}$ | `glc_z13_cell` | glucose (cells) | $V_{\mathrm{cell\_z13}}$ | $5$ | mmol/l | concentration |
| $\mathrm{glyc}_{\mathrm{z13\_cell}}$ | `glyc_z13_cell` | glycogen (cells) | $V_{\mathrm{cell\_z13}}$ | $291.972104569388$ | mmol/l | concentration |
| $\mathrm{o2}_{\mathrm{z13\_cell}}$ | `o2_z13_cell` | oxygen (cells) | $V_{\mathrm{cell\_z13}}$ | $0.085$ | mmol/l | concentration |
| $\mathrm{pyr}_{\mathrm{z13\_cell}}$ | `pyr_z13_cell` | pyruvate (cells) | $V_{\mathrm{cell\_z13}}$ | $0.8$ | mmol/l | concentration |
| $\mathrm{lac}_{\mathrm{z13\_cell}}$ | `lac_z13_cell` | lactate (cells) | $V_{\mathrm{cell\_z13}}$ | $1$ | mmol/l | concentration |
| $\mathrm{atp}_{\mathrm{z13\_cell}}$ | `atp_z13_cell` | ATP (cells) | $V_{\mathrm{cell\_z13}}$ | $3$ | mmol/l | concentration |
| $\mathrm{adp}_{\mathrm{z13\_cell}}$ | `adp_z13_cell` | ADP (cells) | $V_{\mathrm{cell\_z13}}$ | $1$ | mmol/l | concentration |
| $\mathrm{nad}_{\mathrm{z13\_cell}}$ | `nad_z13_cell` | NAD (cells) | $V_{\mathrm{cell\_z13}}$ | $0.1$ | mmol/l | concentration |
| $\mathrm{nadh}_{\mathrm{z13\_cell}}$ | `nadh_z13_cell` | NADH (cells) | $V_{\mathrm{cell\_z13}}$ | $3.9$ | mmol/l | concentration |
| $\mathrm{nadp}_{\mathrm{z13\_cell}}$ | `nadp_z13_cell` | NADP (cells) | $V_{\mathrm{cell\_z13}}$ | $0.03$ | mmol/l | concentration |
| $\mathrm{nadph}_{\mathrm{z13\_cell}}$ | `nadph_z13_cell` | NADPH (cells) | $V_{\mathrm{cell\_z13}}$ | $0.3$ | mmol/l | concentration |
| $\mathrm{ros}_{\mathrm{z13\_cell}}$ | `ros_z13_cell` | ROS (cells) | $V_{\mathrm{cell\_z13}}$ | $0$ | mmol/l | concentration |
| $\mathrm{gsh}_{\mathrm{z13\_cell}}$ | `gsh_z13_cell` | glutathione (cells) | $V_{\mathrm{cell\_z13}}$ | $1$ | mmol/l | concentration |
| $\mathrm{gssg}_{\mathrm{z13\_cell}}$ | `gssg_z13_cell` | glutathione disulfide (cells) | $V_{\mathrm{cell\_z13}}$ | $0$ | mmol/l | concentration |
| $k_{\mathrm{z13\_cell}}$ | `k_z13_cell` | potassium (cells) | $V_{\mathrm{cell\_z13}}$ | $140$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{z13\_cell}}$ | `alt_z13_cell` | ALT (cells) | $V_{\mathrm{cell\_z13}}$ | $1516.41272407661$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{z13\_cell}}$ | `ast_z13_cell` | AST (cells) | $V_{\mathrm{cell\_z13}}$ | $2047.26510124219$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{z13\_cell}}$ | `ldh_z13_cell` | LDH (cells) | $V_{\mathrm{cell\_z13}}$ | $1847.11187644981$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{z13\_dead}}$ | `alt_z13_dead` | ALT (necrotic cells) | $V_{\mathrm{cell\_z13}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{z13\_dead}}$ | `ast_z13_dead` | AST (necrotic cells) | $V_{\mathrm{cell\_z13}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{z13\_dead}}$ | `ldh_z13_dead` | LDH (necrotic cells) | $V_{\mathrm{cell\_z13}}$ | $0$ | mmol/l | concentration |
| $k_{\mathrm{z13\_dead}}$ | `k_z13_dead` | potassium (necrotic cells) | $V_{\mathrm{cell\_z13}}$ | $0$ | mmol/l | concentration |
| $\mathrm{hmgb1}_{\mathrm{z13\_cell}}$ | `hmgb1_z13_cell` | nuclear HMGB1 (cells) | $V_{\mathrm{cell\_z13}}$ | $0.001$ | mmol/l | concentration |
| $\mathrm{hmgb1c}_{\mathrm{z13\_cell}}$ | `hmgb1c_z13_cell` | cytoplasmic HMGB1 (cells) | $V_{\mathrm{cell\_z13}}$ | $0$ | mmol/l | concentration |
| $\mathrm{bsc}_{\mathrm{z13\_cell}}$ | `bsc_z13_cell` | bile salts (cells) | $V_{\mathrm{cell\_z13}}$ | $0.05$ | mmol/l | concentration |
| $\mathrm{suc}_{\mathrm{z13\_cell}}$ | `suc_z13_cell` | succinate of the ischemia (cells) | $V_{\mathrm{cell\_z13}}$ | $0$ | mmol/l | concentration |
| $\mathrm{fa}_{\mathrm{z13\_cell}}$ | `fa_z13_cell` | fatty acids (cells) | $V_{\mathrm{cell\_z13}}$ | $0$ | mmol/l | concentration |
| $\mathrm{glc}_{\mathrm{z14\_cell}}$ | `glc_z14_cell` | glucose (cells) | $V_{\mathrm{cell\_z14}}$ | $5$ | mmol/l | concentration |
| $\mathrm{glyc}_{\mathrm{z14\_cell}}$ | `glyc_z14_cell` | glycogen (cells) | $V_{\mathrm{cell\_z14}}$ | $291.972104569388$ | mmol/l | concentration |
| $\mathrm{o2}_{\mathrm{z14\_cell}}$ | `o2_z14_cell` | oxygen (cells) | $V_{\mathrm{cell\_z14}}$ | $0.085$ | mmol/l | concentration |
| $\mathrm{pyr}_{\mathrm{z14\_cell}}$ | `pyr_z14_cell` | pyruvate (cells) | $V_{\mathrm{cell\_z14}}$ | $0.8$ | mmol/l | concentration |
| $\mathrm{lac}_{\mathrm{z14\_cell}}$ | `lac_z14_cell` | lactate (cells) | $V_{\mathrm{cell\_z14}}$ | $1$ | mmol/l | concentration |
| $\mathrm{atp}_{\mathrm{z14\_cell}}$ | `atp_z14_cell` | ATP (cells) | $V_{\mathrm{cell\_z14}}$ | $3$ | mmol/l | concentration |
| $\mathrm{adp}_{\mathrm{z14\_cell}}$ | `adp_z14_cell` | ADP (cells) | $V_{\mathrm{cell\_z14}}$ | $1$ | mmol/l | concentration |
| $\mathrm{nad}_{\mathrm{z14\_cell}}$ | `nad_z14_cell` | NAD (cells) | $V_{\mathrm{cell\_z14}}$ | $0.1$ | mmol/l | concentration |
| $\mathrm{nadh}_{\mathrm{z14\_cell}}$ | `nadh_z14_cell` | NADH (cells) | $V_{\mathrm{cell\_z14}}$ | $3.9$ | mmol/l | concentration |
| $\mathrm{nadp}_{\mathrm{z14\_cell}}$ | `nadp_z14_cell` | NADP (cells) | $V_{\mathrm{cell\_z14}}$ | $0.03$ | mmol/l | concentration |
| $\mathrm{nadph}_{\mathrm{z14\_cell}}$ | `nadph_z14_cell` | NADPH (cells) | $V_{\mathrm{cell\_z14}}$ | $0.3$ | mmol/l | concentration |
| $\mathrm{ros}_{\mathrm{z14\_cell}}$ | `ros_z14_cell` | ROS (cells) | $V_{\mathrm{cell\_z14}}$ | $0$ | mmol/l | concentration |
| $\mathrm{gsh}_{\mathrm{z14\_cell}}$ | `gsh_z14_cell` | glutathione (cells) | $V_{\mathrm{cell\_z14}}$ | $1$ | mmol/l | concentration |
| $\mathrm{gssg}_{\mathrm{z14\_cell}}$ | `gssg_z14_cell` | glutathione disulfide (cells) | $V_{\mathrm{cell\_z14}}$ | $0$ | mmol/l | concentration |
| $k_{\mathrm{z14\_cell}}$ | `k_z14_cell` | potassium (cells) | $V_{\mathrm{cell\_z14}}$ | $140$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{z14\_cell}}$ | `alt_z14_cell` | ALT (cells) | $V_{\mathrm{cell\_z14}}$ | $1516.41272407661$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{z14\_cell}}$ | `ast_z14_cell` | AST (cells) | $V_{\mathrm{cell\_z14}}$ | $2047.26510124219$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{z14\_cell}}$ | `ldh_z14_cell` | LDH (cells) | $V_{\mathrm{cell\_z14}}$ | $1847.11187644981$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{z14\_dead}}$ | `alt_z14_dead` | ALT (necrotic cells) | $V_{\mathrm{cell\_z14}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{z14\_dead}}$ | `ast_z14_dead` | AST (necrotic cells) | $V_{\mathrm{cell\_z14}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{z14\_dead}}$ | `ldh_z14_dead` | LDH (necrotic cells) | $V_{\mathrm{cell\_z14}}$ | $0$ | mmol/l | concentration |
| $k_{\mathrm{z14\_dead}}$ | `k_z14_dead` | potassium (necrotic cells) | $V_{\mathrm{cell\_z14}}$ | $0$ | mmol/l | concentration |
| $\mathrm{hmgb1}_{\mathrm{z14\_cell}}$ | `hmgb1_z14_cell` | nuclear HMGB1 (cells) | $V_{\mathrm{cell\_z14}}$ | $0.001$ | mmol/l | concentration |
| $\mathrm{hmgb1c}_{\mathrm{z14\_cell}}$ | `hmgb1c_z14_cell` | cytoplasmic HMGB1 (cells) | $V_{\mathrm{cell\_z14}}$ | $0$ | mmol/l | concentration |
| $\mathrm{bsc}_{\mathrm{z14\_cell}}$ | `bsc_z14_cell` | bile salts (cells) | $V_{\mathrm{cell\_z14}}$ | $0.05$ | mmol/l | concentration |
| $\mathrm{suc}_{\mathrm{z14\_cell}}$ | `suc_z14_cell` | succinate of the ischemia (cells) | $V_{\mathrm{cell\_z14}}$ | $0$ | mmol/l | concentration |
| $\mathrm{fa}_{\mathrm{z14\_cell}}$ | `fa_z14_cell` | fatty acids (cells) | $V_{\mathrm{cell\_z14}}$ | $0$ | mmol/l | concentration |
| $\mathrm{glc}_{\mathrm{z15\_cell}}$ | `glc_z15_cell` | glucose (cells) | $V_{\mathrm{cell\_z15}}$ | $5$ | mmol/l | concentration |
| $\mathrm{glyc}_{\mathrm{z15\_cell}}$ | `glyc_z15_cell` | glycogen (cells) | $V_{\mathrm{cell\_z15}}$ | $291.972104569388$ | mmol/l | concentration |
| $\mathrm{o2}_{\mathrm{z15\_cell}}$ | `o2_z15_cell` | oxygen (cells) | $V_{\mathrm{cell\_z15}}$ | $0.085$ | mmol/l | concentration |
| $\mathrm{pyr}_{\mathrm{z15\_cell}}$ | `pyr_z15_cell` | pyruvate (cells) | $V_{\mathrm{cell\_z15}}$ | $0.8$ | mmol/l | concentration |
| $\mathrm{lac}_{\mathrm{z15\_cell}}$ | `lac_z15_cell` | lactate (cells) | $V_{\mathrm{cell\_z15}}$ | $1$ | mmol/l | concentration |
| $\mathrm{atp}_{\mathrm{z15\_cell}}$ | `atp_z15_cell` | ATP (cells) | $V_{\mathrm{cell\_z15}}$ | $3$ | mmol/l | concentration |
| $\mathrm{adp}_{\mathrm{z15\_cell}}$ | `adp_z15_cell` | ADP (cells) | $V_{\mathrm{cell\_z15}}$ | $1$ | mmol/l | concentration |
| $\mathrm{nad}_{\mathrm{z15\_cell}}$ | `nad_z15_cell` | NAD (cells) | $V_{\mathrm{cell\_z15}}$ | $0.1$ | mmol/l | concentration |
| $\mathrm{nadh}_{\mathrm{z15\_cell}}$ | `nadh_z15_cell` | NADH (cells) | $V_{\mathrm{cell\_z15}}$ | $3.9$ | mmol/l | concentration |
| $\mathrm{nadp}_{\mathrm{z15\_cell}}$ | `nadp_z15_cell` | NADP (cells) | $V_{\mathrm{cell\_z15}}$ | $0.03$ | mmol/l | concentration |
| $\mathrm{nadph}_{\mathrm{z15\_cell}}$ | `nadph_z15_cell` | NADPH (cells) | $V_{\mathrm{cell\_z15}}$ | $0.3$ | mmol/l | concentration |
| $\mathrm{ros}_{\mathrm{z15\_cell}}$ | `ros_z15_cell` | ROS (cells) | $V_{\mathrm{cell\_z15}}$ | $0$ | mmol/l | concentration |
| $\mathrm{gsh}_{\mathrm{z15\_cell}}$ | `gsh_z15_cell` | glutathione (cells) | $V_{\mathrm{cell\_z15}}$ | $1$ | mmol/l | concentration |
| $\mathrm{gssg}_{\mathrm{z15\_cell}}$ | `gssg_z15_cell` | glutathione disulfide (cells) | $V_{\mathrm{cell\_z15}}$ | $0$ | mmol/l | concentration |
| $k_{\mathrm{z15\_cell}}$ | `k_z15_cell` | potassium (cells) | $V_{\mathrm{cell\_z15}}$ | $140$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{z15\_cell}}$ | `alt_z15_cell` | ALT (cells) | $V_{\mathrm{cell\_z15}}$ | $1516.41272407661$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{z15\_cell}}$ | `ast_z15_cell` | AST (cells) | $V_{\mathrm{cell\_z15}}$ | $2047.26510124219$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{z15\_cell}}$ | `ldh_z15_cell` | LDH (cells) | $V_{\mathrm{cell\_z15}}$ | $1847.11187644981$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{z15\_dead}}$ | `alt_z15_dead` | ALT (necrotic cells) | $V_{\mathrm{cell\_z15}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{z15\_dead}}$ | `ast_z15_dead` | AST (necrotic cells) | $V_{\mathrm{cell\_z15}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{z15\_dead}}$ | `ldh_z15_dead` | LDH (necrotic cells) | $V_{\mathrm{cell\_z15}}$ | $0$ | mmol/l | concentration |
| $k_{\mathrm{z15\_dead}}$ | `k_z15_dead` | potassium (necrotic cells) | $V_{\mathrm{cell\_z15}}$ | $0$ | mmol/l | concentration |
| $\mathrm{hmgb1}_{\mathrm{z15\_cell}}$ | `hmgb1_z15_cell` | nuclear HMGB1 (cells) | $V_{\mathrm{cell\_z15}}$ | $0.001$ | mmol/l | concentration |
| $\mathrm{hmgb1c}_{\mathrm{z15\_cell}}$ | `hmgb1c_z15_cell` | cytoplasmic HMGB1 (cells) | $V_{\mathrm{cell\_z15}}$ | $0$ | mmol/l | concentration |
| $\mathrm{bsc}_{\mathrm{z15\_cell}}$ | `bsc_z15_cell` | bile salts (cells) | $V_{\mathrm{cell\_z15}}$ | $0.05$ | mmol/l | concentration |
| $\mathrm{suc}_{\mathrm{z15\_cell}}$ | `suc_z15_cell` | succinate of the ischemia (cells) | $V_{\mathrm{cell\_z15}}$ | $0$ | mmol/l | concentration |
| $\mathrm{fa}_{\mathrm{z15\_cell}}$ | `fa_z15_cell` | fatty acids (cells) | $V_{\mathrm{cell\_z15}}$ | $0$ | mmol/l | concentration |
| $\mathrm{glc}_{\mathrm{z16\_cell}}$ | `glc_z16_cell` | glucose (cells) | $V_{\mathrm{cell\_z16}}$ | $5$ | mmol/l | concentration |
| $\mathrm{glyc}_{\mathrm{z16\_cell}}$ | `glyc_z16_cell` | glycogen (cells) | $V_{\mathrm{cell\_z16}}$ | $291.972104569388$ | mmol/l | concentration |
| $\mathrm{o2}_{\mathrm{z16\_cell}}$ | `o2_z16_cell` | oxygen (cells) | $V_{\mathrm{cell\_z16}}$ | $0.085$ | mmol/l | concentration |
| $\mathrm{pyr}_{\mathrm{z16\_cell}}$ | `pyr_z16_cell` | pyruvate (cells) | $V_{\mathrm{cell\_z16}}$ | $0.8$ | mmol/l | concentration |
| $\mathrm{lac}_{\mathrm{z16\_cell}}$ | `lac_z16_cell` | lactate (cells) | $V_{\mathrm{cell\_z16}}$ | $1$ | mmol/l | concentration |
| $\mathrm{atp}_{\mathrm{z16\_cell}}$ | `atp_z16_cell` | ATP (cells) | $V_{\mathrm{cell\_z16}}$ | $3$ | mmol/l | concentration |
| $\mathrm{adp}_{\mathrm{z16\_cell}}$ | `adp_z16_cell` | ADP (cells) | $V_{\mathrm{cell\_z16}}$ | $1$ | mmol/l | concentration |
| $\mathrm{nad}_{\mathrm{z16\_cell}}$ | `nad_z16_cell` | NAD (cells) | $V_{\mathrm{cell\_z16}}$ | $0.1$ | mmol/l | concentration |
| $\mathrm{nadh}_{\mathrm{z16\_cell}}$ | `nadh_z16_cell` | NADH (cells) | $V_{\mathrm{cell\_z16}}$ | $3.9$ | mmol/l | concentration |
| $\mathrm{nadp}_{\mathrm{z16\_cell}}$ | `nadp_z16_cell` | NADP (cells) | $V_{\mathrm{cell\_z16}}$ | $0.03$ | mmol/l | concentration |
| $\mathrm{nadph}_{\mathrm{z16\_cell}}$ | `nadph_z16_cell` | NADPH (cells) | $V_{\mathrm{cell\_z16}}$ | $0.3$ | mmol/l | concentration |
| $\mathrm{ros}_{\mathrm{z16\_cell}}$ | `ros_z16_cell` | ROS (cells) | $V_{\mathrm{cell\_z16}}$ | $0$ | mmol/l | concentration |
| $\mathrm{gsh}_{\mathrm{z16\_cell}}$ | `gsh_z16_cell` | glutathione (cells) | $V_{\mathrm{cell\_z16}}$ | $1$ | mmol/l | concentration |
| $\mathrm{gssg}_{\mathrm{z16\_cell}}$ | `gssg_z16_cell` | glutathione disulfide (cells) | $V_{\mathrm{cell\_z16}}$ | $0$ | mmol/l | concentration |
| $k_{\mathrm{z16\_cell}}$ | `k_z16_cell` | potassium (cells) | $V_{\mathrm{cell\_z16}}$ | $140$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{z16\_cell}}$ | `alt_z16_cell` | ALT (cells) | $V_{\mathrm{cell\_z16}}$ | $1516.41272407661$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{z16\_cell}}$ | `ast_z16_cell` | AST (cells) | $V_{\mathrm{cell\_z16}}$ | $2047.26510124219$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{z16\_cell}}$ | `ldh_z16_cell` | LDH (cells) | $V_{\mathrm{cell\_z16}}$ | $1847.11187644981$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{z16\_dead}}$ | `alt_z16_dead` | ALT (necrotic cells) | $V_{\mathrm{cell\_z16}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{z16\_dead}}$ | `ast_z16_dead` | AST (necrotic cells) | $V_{\mathrm{cell\_z16}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{z16\_dead}}$ | `ldh_z16_dead` | LDH (necrotic cells) | $V_{\mathrm{cell\_z16}}$ | $0$ | mmol/l | concentration |
| $k_{\mathrm{z16\_dead}}$ | `k_z16_dead` | potassium (necrotic cells) | $V_{\mathrm{cell\_z16}}$ | $0$ | mmol/l | concentration |
| $\mathrm{hmgb1}_{\mathrm{z16\_cell}}$ | `hmgb1_z16_cell` | nuclear HMGB1 (cells) | $V_{\mathrm{cell\_z16}}$ | $0.001$ | mmol/l | concentration |
| $\mathrm{hmgb1c}_{\mathrm{z16\_cell}}$ | `hmgb1c_z16_cell` | cytoplasmic HMGB1 (cells) | $V_{\mathrm{cell\_z16}}$ | $0$ | mmol/l | concentration |
| $\mathrm{bsc}_{\mathrm{z16\_cell}}$ | `bsc_z16_cell` | bile salts (cells) | $V_{\mathrm{cell\_z16}}$ | $0.05$ | mmol/l | concentration |
| $\mathrm{suc}_{\mathrm{z16\_cell}}$ | `suc_z16_cell` | succinate of the ischemia (cells) | $V_{\mathrm{cell\_z16}}$ | $0$ | mmol/l | concentration |
| $\mathrm{fa}_{\mathrm{z16\_cell}}$ | `fa_z16_cell` | fatty acids (cells) | $V_{\mathrm{cell\_z16}}$ | $0$ | mmol/l | concentration |
| $\mathrm{glc}_{\mathrm{z17\_cell}}$ | `glc_z17_cell` | glucose (cells) | $V_{\mathrm{cell\_z17}}$ | $5$ | mmol/l | concentration |
| $\mathrm{glyc}_{\mathrm{z17\_cell}}$ | `glyc_z17_cell` | glycogen (cells) | $V_{\mathrm{cell\_z17}}$ | $291.972104569388$ | mmol/l | concentration |
| $\mathrm{o2}_{\mathrm{z17\_cell}}$ | `o2_z17_cell` | oxygen (cells) | $V_{\mathrm{cell\_z17}}$ | $0.085$ | mmol/l | concentration |
| $\mathrm{pyr}_{\mathrm{z17\_cell}}$ | `pyr_z17_cell` | pyruvate (cells) | $V_{\mathrm{cell\_z17}}$ | $0.8$ | mmol/l | concentration |
| $\mathrm{lac}_{\mathrm{z17\_cell}}$ | `lac_z17_cell` | lactate (cells) | $V_{\mathrm{cell\_z17}}$ | $1$ | mmol/l | concentration |
| $\mathrm{atp}_{\mathrm{z17\_cell}}$ | `atp_z17_cell` | ATP (cells) | $V_{\mathrm{cell\_z17}}$ | $3$ | mmol/l | concentration |
| $\mathrm{adp}_{\mathrm{z17\_cell}}$ | `adp_z17_cell` | ADP (cells) | $V_{\mathrm{cell\_z17}}$ | $1$ | mmol/l | concentration |
| $\mathrm{nad}_{\mathrm{z17\_cell}}$ | `nad_z17_cell` | NAD (cells) | $V_{\mathrm{cell\_z17}}$ | $0.1$ | mmol/l | concentration |
| $\mathrm{nadh}_{\mathrm{z17\_cell}}$ | `nadh_z17_cell` | NADH (cells) | $V_{\mathrm{cell\_z17}}$ | $3.9$ | mmol/l | concentration |
| $\mathrm{nadp}_{\mathrm{z17\_cell}}$ | `nadp_z17_cell` | NADP (cells) | $V_{\mathrm{cell\_z17}}$ | $0.03$ | mmol/l | concentration |
| $\mathrm{nadph}_{\mathrm{z17\_cell}}$ | `nadph_z17_cell` | NADPH (cells) | $V_{\mathrm{cell\_z17}}$ | $0.3$ | mmol/l | concentration |
| $\mathrm{ros}_{\mathrm{z17\_cell}}$ | `ros_z17_cell` | ROS (cells) | $V_{\mathrm{cell\_z17}}$ | $0$ | mmol/l | concentration |
| $\mathrm{gsh}_{\mathrm{z17\_cell}}$ | `gsh_z17_cell` | glutathione (cells) | $V_{\mathrm{cell\_z17}}$ | $1$ | mmol/l | concentration |
| $\mathrm{gssg}_{\mathrm{z17\_cell}}$ | `gssg_z17_cell` | glutathione disulfide (cells) | $V_{\mathrm{cell\_z17}}$ | $0$ | mmol/l | concentration |
| $k_{\mathrm{z17\_cell}}$ | `k_z17_cell` | potassium (cells) | $V_{\mathrm{cell\_z17}}$ | $140$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{z17\_cell}}$ | `alt_z17_cell` | ALT (cells) | $V_{\mathrm{cell\_z17}}$ | $1516.41272407661$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{z17\_cell}}$ | `ast_z17_cell` | AST (cells) | $V_{\mathrm{cell\_z17}}$ | $2047.26510124219$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{z17\_cell}}$ | `ldh_z17_cell` | LDH (cells) | $V_{\mathrm{cell\_z17}}$ | $1847.11187644981$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{z17\_dead}}$ | `alt_z17_dead` | ALT (necrotic cells) | $V_{\mathrm{cell\_z17}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{z17\_dead}}$ | `ast_z17_dead` | AST (necrotic cells) | $V_{\mathrm{cell\_z17}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{z17\_dead}}$ | `ldh_z17_dead` | LDH (necrotic cells) | $V_{\mathrm{cell\_z17}}$ | $0$ | mmol/l | concentration |
| $k_{\mathrm{z17\_dead}}$ | `k_z17_dead` | potassium (necrotic cells) | $V_{\mathrm{cell\_z17}}$ | $0$ | mmol/l | concentration |
| $\mathrm{hmgb1}_{\mathrm{z17\_cell}}$ | `hmgb1_z17_cell` | nuclear HMGB1 (cells) | $V_{\mathrm{cell\_z17}}$ | $0.001$ | mmol/l | concentration |
| $\mathrm{hmgb1c}_{\mathrm{z17\_cell}}$ | `hmgb1c_z17_cell` | cytoplasmic HMGB1 (cells) | $V_{\mathrm{cell\_z17}}$ | $0$ | mmol/l | concentration |
| $\mathrm{bsc}_{\mathrm{z17\_cell}}$ | `bsc_z17_cell` | bile salts (cells) | $V_{\mathrm{cell\_z17}}$ | $0.05$ | mmol/l | concentration |
| $\mathrm{suc}_{\mathrm{z17\_cell}}$ | `suc_z17_cell` | succinate of the ischemia (cells) | $V_{\mathrm{cell\_z17}}$ | $0$ | mmol/l | concentration |
| $\mathrm{fa}_{\mathrm{z17\_cell}}$ | `fa_z17_cell` | fatty acids (cells) | $V_{\mathrm{cell\_z17}}$ | $0$ | mmol/l | concentration |
| $\mathrm{glc}_{\mathrm{z18\_cell}}$ | `glc_z18_cell` | glucose (cells) | $V_{\mathrm{cell\_z18}}$ | $5$ | mmol/l | concentration |
| $\mathrm{glyc}_{\mathrm{z18\_cell}}$ | `glyc_z18_cell` | glycogen (cells) | $V_{\mathrm{cell\_z18}}$ | $291.972104569388$ | mmol/l | concentration |
| $\mathrm{o2}_{\mathrm{z18\_cell}}$ | `o2_z18_cell` | oxygen (cells) | $V_{\mathrm{cell\_z18}}$ | $0.085$ | mmol/l | concentration |
| $\mathrm{pyr}_{\mathrm{z18\_cell}}$ | `pyr_z18_cell` | pyruvate (cells) | $V_{\mathrm{cell\_z18}}$ | $0.8$ | mmol/l | concentration |
| $\mathrm{lac}_{\mathrm{z18\_cell}}$ | `lac_z18_cell` | lactate (cells) | $V_{\mathrm{cell\_z18}}$ | $1$ | mmol/l | concentration |
| $\mathrm{atp}_{\mathrm{z18\_cell}}$ | `atp_z18_cell` | ATP (cells) | $V_{\mathrm{cell\_z18}}$ | $3$ | mmol/l | concentration |
| $\mathrm{adp}_{\mathrm{z18\_cell}}$ | `adp_z18_cell` | ADP (cells) | $V_{\mathrm{cell\_z18}}$ | $1$ | mmol/l | concentration |
| $\mathrm{nad}_{\mathrm{z18\_cell}}$ | `nad_z18_cell` | NAD (cells) | $V_{\mathrm{cell\_z18}}$ | $0.1$ | mmol/l | concentration |
| $\mathrm{nadh}_{\mathrm{z18\_cell}}$ | `nadh_z18_cell` | NADH (cells) | $V_{\mathrm{cell\_z18}}$ | $3.9$ | mmol/l | concentration |
| $\mathrm{nadp}_{\mathrm{z18\_cell}}$ | `nadp_z18_cell` | NADP (cells) | $V_{\mathrm{cell\_z18}}$ | $0.03$ | mmol/l | concentration |
| $\mathrm{nadph}_{\mathrm{z18\_cell}}$ | `nadph_z18_cell` | NADPH (cells) | $V_{\mathrm{cell\_z18}}$ | $0.3$ | mmol/l | concentration |
| $\mathrm{ros}_{\mathrm{z18\_cell}}$ | `ros_z18_cell` | ROS (cells) | $V_{\mathrm{cell\_z18}}$ | $0$ | mmol/l | concentration |
| $\mathrm{gsh}_{\mathrm{z18\_cell}}$ | `gsh_z18_cell` | glutathione (cells) | $V_{\mathrm{cell\_z18}}$ | $1$ | mmol/l | concentration |
| $\mathrm{gssg}_{\mathrm{z18\_cell}}$ | `gssg_z18_cell` | glutathione disulfide (cells) | $V_{\mathrm{cell\_z18}}$ | $0$ | mmol/l | concentration |
| $k_{\mathrm{z18\_cell}}$ | `k_z18_cell` | potassium (cells) | $V_{\mathrm{cell\_z18}}$ | $140$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{z18\_cell}}$ | `alt_z18_cell` | ALT (cells) | $V_{\mathrm{cell\_z18}}$ | $1516.41272407661$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{z18\_cell}}$ | `ast_z18_cell` | AST (cells) | $V_{\mathrm{cell\_z18}}$ | $2047.26510124219$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{z18\_cell}}$ | `ldh_z18_cell` | LDH (cells) | $V_{\mathrm{cell\_z18}}$ | $1847.11187644981$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{z18\_dead}}$ | `alt_z18_dead` | ALT (necrotic cells) | $V_{\mathrm{cell\_z18}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{z18\_dead}}$ | `ast_z18_dead` | AST (necrotic cells) | $V_{\mathrm{cell\_z18}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{z18\_dead}}$ | `ldh_z18_dead` | LDH (necrotic cells) | $V_{\mathrm{cell\_z18}}$ | $0$ | mmol/l | concentration |
| $k_{\mathrm{z18\_dead}}$ | `k_z18_dead` | potassium (necrotic cells) | $V_{\mathrm{cell\_z18}}$ | $0$ | mmol/l | concentration |
| $\mathrm{hmgb1}_{\mathrm{z18\_cell}}$ | `hmgb1_z18_cell` | nuclear HMGB1 (cells) | $V_{\mathrm{cell\_z18}}$ | $0.001$ | mmol/l | concentration |
| $\mathrm{hmgb1c}_{\mathrm{z18\_cell}}$ | `hmgb1c_z18_cell` | cytoplasmic HMGB1 (cells) | $V_{\mathrm{cell\_z18}}$ | $0$ | mmol/l | concentration |
| $\mathrm{bsc}_{\mathrm{z18\_cell}}$ | `bsc_z18_cell` | bile salts (cells) | $V_{\mathrm{cell\_z18}}$ | $0.05$ | mmol/l | concentration |
| $\mathrm{suc}_{\mathrm{z18\_cell}}$ | `suc_z18_cell` | succinate of the ischemia (cells) | $V_{\mathrm{cell\_z18}}$ | $0$ | mmol/l | concentration |
| $\mathrm{fa}_{\mathrm{z18\_cell}}$ | `fa_z18_cell` | fatty acids (cells) | $V_{\mathrm{cell\_z18}}$ | $0$ | mmol/l | concentration |
| $\mathrm{glc}_{\mathrm{z19\_cell}}$ | `glc_z19_cell` | glucose (cells) | $V_{\mathrm{cell\_z19}}$ | $5$ | mmol/l | concentration |
| $\mathrm{glyc}_{\mathrm{z19\_cell}}$ | `glyc_z19_cell` | glycogen (cells) | $V_{\mathrm{cell\_z19}}$ | $291.972104569388$ | mmol/l | concentration |
| $\mathrm{o2}_{\mathrm{z19\_cell}}$ | `o2_z19_cell` | oxygen (cells) | $V_{\mathrm{cell\_z19}}$ | $0.085$ | mmol/l | concentration |
| $\mathrm{pyr}_{\mathrm{z19\_cell}}$ | `pyr_z19_cell` | pyruvate (cells) | $V_{\mathrm{cell\_z19}}$ | $0.8$ | mmol/l | concentration |
| $\mathrm{lac}_{\mathrm{z19\_cell}}$ | `lac_z19_cell` | lactate (cells) | $V_{\mathrm{cell\_z19}}$ | $1$ | mmol/l | concentration |
| $\mathrm{atp}_{\mathrm{z19\_cell}}$ | `atp_z19_cell` | ATP (cells) | $V_{\mathrm{cell\_z19}}$ | $3$ | mmol/l | concentration |
| $\mathrm{adp}_{\mathrm{z19\_cell}}$ | `adp_z19_cell` | ADP (cells) | $V_{\mathrm{cell\_z19}}$ | $1$ | mmol/l | concentration |
| $\mathrm{nad}_{\mathrm{z19\_cell}}$ | `nad_z19_cell` | NAD (cells) | $V_{\mathrm{cell\_z19}}$ | $0.1$ | mmol/l | concentration |
| $\mathrm{nadh}_{\mathrm{z19\_cell}}$ | `nadh_z19_cell` | NADH (cells) | $V_{\mathrm{cell\_z19}}$ | $3.9$ | mmol/l | concentration |
| $\mathrm{nadp}_{\mathrm{z19\_cell}}$ | `nadp_z19_cell` | NADP (cells) | $V_{\mathrm{cell\_z19}}$ | $0.03$ | mmol/l | concentration |
| $\mathrm{nadph}_{\mathrm{z19\_cell}}$ | `nadph_z19_cell` | NADPH (cells) | $V_{\mathrm{cell\_z19}}$ | $0.3$ | mmol/l | concentration |
| $\mathrm{ros}_{\mathrm{z19\_cell}}$ | `ros_z19_cell` | ROS (cells) | $V_{\mathrm{cell\_z19}}$ | $0$ | mmol/l | concentration |
| $\mathrm{gsh}_{\mathrm{z19\_cell}}$ | `gsh_z19_cell` | glutathione (cells) | $V_{\mathrm{cell\_z19}}$ | $1$ | mmol/l | concentration |
| $\mathrm{gssg}_{\mathrm{z19\_cell}}$ | `gssg_z19_cell` | glutathione disulfide (cells) | $V_{\mathrm{cell\_z19}}$ | $0$ | mmol/l | concentration |
| $k_{\mathrm{z19\_cell}}$ | `k_z19_cell` | potassium (cells) | $V_{\mathrm{cell\_z19}}$ | $140$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{z19\_cell}}$ | `alt_z19_cell` | ALT (cells) | $V_{\mathrm{cell\_z19}}$ | $1516.41272407661$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{z19\_cell}}$ | `ast_z19_cell` | AST (cells) | $V_{\mathrm{cell\_z19}}$ | $2047.26510124219$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{z19\_cell}}$ | `ldh_z19_cell` | LDH (cells) | $V_{\mathrm{cell\_z19}}$ | $1847.11187644981$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{z19\_dead}}$ | `alt_z19_dead` | ALT (necrotic cells) | $V_{\mathrm{cell\_z19}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{z19\_dead}}$ | `ast_z19_dead` | AST (necrotic cells) | $V_{\mathrm{cell\_z19}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{z19\_dead}}$ | `ldh_z19_dead` | LDH (necrotic cells) | $V_{\mathrm{cell\_z19}}$ | $0$ | mmol/l | concentration |
| $k_{\mathrm{z19\_dead}}$ | `k_z19_dead` | potassium (necrotic cells) | $V_{\mathrm{cell\_z19}}$ | $0$ | mmol/l | concentration |
| $\mathrm{hmgb1}_{\mathrm{z19\_cell}}$ | `hmgb1_z19_cell` | nuclear HMGB1 (cells) | $V_{\mathrm{cell\_z19}}$ | $0.001$ | mmol/l | concentration |
| $\mathrm{hmgb1c}_{\mathrm{z19\_cell}}$ | `hmgb1c_z19_cell` | cytoplasmic HMGB1 (cells) | $V_{\mathrm{cell\_z19}}$ | $0$ | mmol/l | concentration |
| $\mathrm{bsc}_{\mathrm{z19\_cell}}$ | `bsc_z19_cell` | bile salts (cells) | $V_{\mathrm{cell\_z19}}$ | $0.05$ | mmol/l | concentration |
| $\mathrm{suc}_{\mathrm{z19\_cell}}$ | `suc_z19_cell` | succinate of the ischemia (cells) | $V_{\mathrm{cell\_z19}}$ | $0$ | mmol/l | concentration |
| $\mathrm{fa}_{\mathrm{z19\_cell}}$ | `fa_z19_cell` | fatty acids (cells) | $V_{\mathrm{cell\_z19}}$ | $0$ | mmol/l | concentration |
| $\mathrm{glc}_{\mathrm{z20\_cell}}$ | `glc_z20_cell` | glucose (cells) | $V_{\mathrm{cell\_z20}}$ | $5$ | mmol/l | concentration |
| $\mathrm{glyc}_{\mathrm{z20\_cell}}$ | `glyc_z20_cell` | glycogen (cells) | $V_{\mathrm{cell\_z20}}$ | $291.972104569388$ | mmol/l | concentration |
| $\mathrm{o2}_{\mathrm{z20\_cell}}$ | `o2_z20_cell` | oxygen (cells) | $V_{\mathrm{cell\_z20}}$ | $0.085$ | mmol/l | concentration |
| $\mathrm{pyr}_{\mathrm{z20\_cell}}$ | `pyr_z20_cell` | pyruvate (cells) | $V_{\mathrm{cell\_z20}}$ | $0.8$ | mmol/l | concentration |
| $\mathrm{lac}_{\mathrm{z20\_cell}}$ | `lac_z20_cell` | lactate (cells) | $V_{\mathrm{cell\_z20}}$ | $1$ | mmol/l | concentration |
| $\mathrm{atp}_{\mathrm{z20\_cell}}$ | `atp_z20_cell` | ATP (cells) | $V_{\mathrm{cell\_z20}}$ | $3$ | mmol/l | concentration |
| $\mathrm{adp}_{\mathrm{z20\_cell}}$ | `adp_z20_cell` | ADP (cells) | $V_{\mathrm{cell\_z20}}$ | $1$ | mmol/l | concentration |
| $\mathrm{nad}_{\mathrm{z20\_cell}}$ | `nad_z20_cell` | NAD (cells) | $V_{\mathrm{cell\_z20}}$ | $0.1$ | mmol/l | concentration |
| $\mathrm{nadh}_{\mathrm{z20\_cell}}$ | `nadh_z20_cell` | NADH (cells) | $V_{\mathrm{cell\_z20}}$ | $3.9$ | mmol/l | concentration |
| $\mathrm{nadp}_{\mathrm{z20\_cell}}$ | `nadp_z20_cell` | NADP (cells) | $V_{\mathrm{cell\_z20}}$ | $0.03$ | mmol/l | concentration |
| $\mathrm{nadph}_{\mathrm{z20\_cell}}$ | `nadph_z20_cell` | NADPH (cells) | $V_{\mathrm{cell\_z20}}$ | $0.3$ | mmol/l | concentration |
| $\mathrm{ros}_{\mathrm{z20\_cell}}$ | `ros_z20_cell` | ROS (cells) | $V_{\mathrm{cell\_z20}}$ | $0$ | mmol/l | concentration |
| $\mathrm{gsh}_{\mathrm{z20\_cell}}$ | `gsh_z20_cell` | glutathione (cells) | $V_{\mathrm{cell\_z20}}$ | $1$ | mmol/l | concentration |
| $\mathrm{gssg}_{\mathrm{z20\_cell}}$ | `gssg_z20_cell` | glutathione disulfide (cells) | $V_{\mathrm{cell\_z20}}$ | $0$ | mmol/l | concentration |
| $k_{\mathrm{z20\_cell}}$ | `k_z20_cell` | potassium (cells) | $V_{\mathrm{cell\_z20}}$ | $140$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{z20\_cell}}$ | `alt_z20_cell` | ALT (cells) | $V_{\mathrm{cell\_z20}}$ | $1516.41272407661$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{z20\_cell}}$ | `ast_z20_cell` | AST (cells) | $V_{\mathrm{cell\_z20}}$ | $2047.26510124219$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{z20\_cell}}$ | `ldh_z20_cell` | LDH (cells) | $V_{\mathrm{cell\_z20}}$ | $1847.11187644981$ | mmol/l | concentration |
| $\mathrm{alt}_{\mathrm{z20\_dead}}$ | `alt_z20_dead` | ALT (necrotic cells) | $V_{\mathrm{cell\_z20}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ast}_{\mathrm{z20\_dead}}$ | `ast_z20_dead` | AST (necrotic cells) | $V_{\mathrm{cell\_z20}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ldh}_{\mathrm{z20\_dead}}$ | `ldh_z20_dead` | LDH (necrotic cells) | $V_{\mathrm{cell\_z20}}$ | $0$ | mmol/l | concentration |
| $k_{\mathrm{z20\_dead}}$ | `k_z20_dead` | potassium (necrotic cells) | $V_{\mathrm{cell\_z20}}$ | $0$ | mmol/l | concentration |
| $\mathrm{hmgb1}_{\mathrm{z20\_cell}}$ | `hmgb1_z20_cell` | nuclear HMGB1 (cells) | $V_{\mathrm{cell\_z20}}$ | $0.001$ | mmol/l | concentration |
| $\mathrm{hmgb1c}_{\mathrm{z20\_cell}}$ | `hmgb1c_z20_cell` | cytoplasmic HMGB1 (cells) | $V_{\mathrm{cell\_z20}}$ | $0$ | mmol/l | concentration |
| $\mathrm{bsc}_{\mathrm{z20\_cell}}$ | `bsc_z20_cell` | bile salts (cells) | $V_{\mathrm{cell\_z20}}$ | $0.05$ | mmol/l | concentration |
| $\mathrm{suc}_{\mathrm{z20\_cell}}$ | `suc_z20_cell` | succinate of the ischemia (cells) | $V_{\mathrm{cell\_z20}}$ | $0$ | mmol/l | concentration |
| $\mathrm{fa}_{\mathrm{z20\_cell}}$ | `fa_z20_cell` | fatty acids (cells) | $V_{\mathrm{cell\_z20}}$ | $0$ | mmol/l | concentration |

## Parameters

| Symbol | Id | Name | Value | Unit | Constant |
| --- | --- | --- | --- | --- | :---: |
| $T$ | `T` | temperature | $37$ | K | ✓ |
| $T_{\mathrm{ref}}$ | `T_ref` | reference temperature of the rates | $37$ | K | ✓ |
| $R_{\mathrm{gas}}$ | `R_gas` | molar gas constant | $8.314462618$ | J/mol/K | ✓ |
| $f_{\mathrm{T}}$ | `f_T` | temperature factor of the rates (Arrhenius) | $1$ | \- | ✓ |
| $\alpha_{\mathrm{co2}}$ | `alpha_co2` | solubility of CO2 | $0.2303$ | mmol/l/kPa | ✓ |
| $\alpha_{\mathrm{o2\_ref}}$ | `alpha_o2_ref` | solubility of oxygen at its reference temperature | $0.009464$ | mmol/l/kPa | ✓ |
| $T_{\mathrm{alpha\_o2}}$ | `T_alpha_o2` | reference temperature of the solubility of oxygen | $37$ | K | ✓ |
| $k_{\mathrm{alpha\_o2}}$ | `k_alpha_o2` | temperature coefficient of the solubility of oxygen | $-0.01257$ | 1/K | ✓ |
| $\alpha_{\mathrm{o2}}$ | `alpha_o2` | solubility of oxygen at the temperature | $0.009464$ | mmol/l/kPa | ✓ |
| $\mathrm{Ka}_{\mathrm{hco3}}$ | `Ka_hco3` | Ka bicarbonate buffer | $0.000794328234724282$ | mmol/l | ✓ |
| $k_{\mathrm{co2}}$ | `k_co2` | rate constant CO2 hydration | $6$ | 1/min | ✓ |
| $\mathrm{pO2}_{\mathrm{target}}$ | `pO2_target` | oxygen partial pressure of the oxygenator | $50$ | kPa | ✓ |
| $\mathrm{pH}_{\mathrm{fresh}}$ | `pH_fresh` | pH (fresh) | $7.32$ | \- | ✓ |
| $\mathrm{glc}_{\mathrm{fresh}}$ | `glc_fresh` | glucose (fresh) | $6.5$ | mmol/l | ✓ |
| $\mathrm{lac}_{\mathrm{fresh}}$ | `lac_fresh` | lactate (fresh) | $1$ | mmol/l | ✓ |
| $\mathrm{hco3}_{\mathrm{fresh}}$ | `hco3_fresh` | bicarbonate (fresh) | $17.76$ | mmol/l | ✓ |
| $k_{\mathrm{fresh}}$ | `k_fresh` | potassium (fresh) | $6.11$ | mmol/l | ✓ |
| $\mathrm{alt}_{\mathrm{fresh}}$ | `alt_fresh` | ALT (fresh) | $0$ | mmol/l | ✓ |
| $\mathrm{ast}_{\mathrm{fresh}}$ | `ast_fresh` | AST (fresh) | $0$ | mmol/l | ✓ |
| $\mathrm{ldh}_{\mathrm{fresh}}$ | `ldh_fresh` | LDH (fresh) | $0$ | mmol/l | ✓ |
| $\mathrm{damp}_{\mathrm{fresh}}$ | `damp_fresh` | tracer damp (fresh) | $0$ | mmol/l | ✓ |
| $\mathrm{hbo2}_{\mathrm{fresh}}$ | `hbo2_fresh` | tracer hbo2 (fresh) | $0$ | mmol/l | ✓ |
| $h_{\mathrm{fresh}}$ | `h_fresh` | protons (fresh) | $0$ | mmol/l | ✓ |
| $\mathrm{co2}_{\mathrm{fresh}}$ | `co2_fresh` | CO2 (fresh) | $0$ | mmol/l | ✓ |
| $\mathrm{o2}_{\mathrm{fresh}}$ | `o2_fresh` | oxygen (fresh) | $0$ | mmol/l | ✓ |
| $Q_{\mathrm{pump}}$ | `Q_pump` | total flow of the pump | $0.003$ | l/min | ✓ |
| $k_{\mathrm{oxy}}$ | `k_oxy` | rate constant of the oxygenator (oxygen) | $36.2527569846034$ | 1/min | ✓ |
| $k_{\mathrm{oxy\_co2}}$ | `k_oxy_co2` | rate constant of the oxygenator (CO2) | $2$ | 1/min | ✓ |
| $\mathrm{pCO2}_{\mathrm{gas}}$ | `pCO2_gas` | partial pressure of CO2 of the sweep gas | $5.066$ | kPa | ✓ |
| $\mathrm{pH}_{\mathrm{res}}$ | `pH_res` | pH (res) |  | \- |  |
| $\mathrm{pH}_{\mathrm{in}}$ | `pH_in` | pH (in) |  | \- |  |
| $\mathrm{pH}_{\mathrm{out}}$ | `pH_out` | pH (out) |  | \- |  |
| $M_{\mathrm{li}}$ | `M_li` | mass of the liver | $0.007229$ | kg | ✓ |
| $\rho_{\mathrm{li}}$ | `rho_li` | density of the liver | $1$ | kg/l | ✓ |
| $f_{\mathrm{par}}$ | `f_par` | parenchymal fraction of the liver | $1$ | \- | ✓ |
| $f_{\mathrm{vas}}$ | `f_vas` | volume fraction of the vascular space in the liver | $0.21$ | \- | ✓ |
| $f_{\mathrm{cell}}$ | `f_cell` | volume fraction of the cells in the liver | $0.69$ | \- | ✓ |
| $Q_{\mathrm{li}}$ | `Q_li` | blood flow through the liver |  | l/min |  |
| $\mathrm{position}_{\mathrm{z1}}$ | `position_z1` | lobular position of zone 1 (0 periportal, 1 pericentral) | $0.025$ | \- | ✓ |
| $\mathrm{position}_{\mathrm{z2}}$ | `position_z2` | lobular position of zone 2 (0 periportal, 1 pericentral) | $0.075$ | \- | ✓ |
| $\mathrm{position}_{\mathrm{z3}}$ | `position_z3` | lobular position of zone 3 (0 periportal, 1 pericentral) | $0.125$ | \- | ✓ |
| $\mathrm{position}_{\mathrm{z4}}$ | `position_z4` | lobular position of zone 4 (0 periportal, 1 pericentral) | $0.175$ | \- | ✓ |
| $\mathrm{position}_{\mathrm{z5}}$ | `position_z5` | lobular position of zone 5 (0 periportal, 1 pericentral) | $0.225$ | \- | ✓ |
| $\mathrm{position}_{\mathrm{z6}}$ | `position_z6` | lobular position of zone 6 (0 periportal, 1 pericentral) | $0.275$ | \- | ✓ |
| $\mathrm{position}_{\mathrm{z7}}$ | `position_z7` | lobular position of zone 7 (0 periportal, 1 pericentral) | $0.325$ | \- | ✓ |
| $\mathrm{position}_{\mathrm{z8}}$ | `position_z8` | lobular position of zone 8 (0 periportal, 1 pericentral) | $0.375$ | \- | ✓ |
| $\mathrm{position}_{\mathrm{z9}}$ | `position_z9` | lobular position of zone 9 (0 periportal, 1 pericentral) | $0.425$ | \- | ✓ |
| $\mathrm{position}_{\mathrm{z10}}$ | `position_z10` | lobular position of zone 10 (0 periportal, 1 pericentral) | $0.475$ | \- | ✓ |
| $\mathrm{position}_{\mathrm{z11}}$ | `position_z11` | lobular position of zone 11 (0 periportal, 1 pericentral) | $0.525$ | \- | ✓ |
| $\mathrm{position}_{\mathrm{z12}}$ | `position_z12` | lobular position of zone 12 (0 periportal, 1 pericentral) | $0.575$ | \- | ✓ |
| $\mathrm{position}_{\mathrm{z13}}$ | `position_z13` | lobular position of zone 13 (0 periportal, 1 pericentral) | $0.625$ | \- | ✓ |
| $\mathrm{position}_{\mathrm{z14}}$ | `position_z14` | lobular position of zone 14 (0 periportal, 1 pericentral) | $0.675$ | \- | ✓ |
| $\mathrm{position}_{\mathrm{z15}}$ | `position_z15` | lobular position of zone 15 (0 periportal, 1 pericentral) | $0.725$ | \- | ✓ |
| $\mathrm{position}_{\mathrm{z16}}$ | `position_z16` | lobular position of zone 16 (0 periportal, 1 pericentral) | $0.775$ | \- | ✓ |
| $\mathrm{position}_{\mathrm{z17}}$ | `position_z17` | lobular position of zone 17 (0 periportal, 1 pericentral) | $0.825$ | \- | ✓ |
| $\mathrm{position}_{\mathrm{z18}}$ | `position_z18` | lobular position of zone 18 (0 periportal, 1 pericentral) | $0.875$ | \- | ✓ |
| $\mathrm{position}_{\mathrm{z19}}$ | `position_z19` | lobular position of zone 19 (0 periportal, 1 pericentral) | $0.925$ | \- | ✓ |
| $\mathrm{position}_{\mathrm{z20}}$ | `position_z20` | lobular position of zone 20 (0 periportal, 1 pericentral) | $0.975$ | \- | ✓ |
| $V_{\mathrm{li}}$ | `V_li` | volume of the liver | $0.007229$ | l | ✓ |
| $\mathrm{GLCIM}_{\mathrm{Vmax}}$ | `GLCIM_Vmax` | Vmax glucose import | $0.966974187401089$ | mmol/min/l | ✓ |
| $\mathrm{GLCIM}_{\mathrm{Km\_glc}}$ | `GLCIM_Km_glc` | Km glucose of the glucose import | $0.1$ | mmol/l | ✓ |
| $\mathrm{LACEX}_{\mathrm{Vmax}}$ | `LACEX_Vmax` | Vmax lactate export | $413$ | mmol/min/l | ✓ |
| $\mathrm{LACEX}_{\mathrm{Km\_lac}}$ | `LACEX_Km_lac` | Km lactate of the lactate export | $0.5$ | mmol/l | ✓ |
| $\mathrm{LACEX}_{\mathrm{h\_cell}}$ | `LACEX_h_cell` | cytosolic protons of the lactate export | $6.30957 \times 10^{-5}$ | mmol/l | ✓ |
| $\mathrm{GLGP}_{\mathrm{Vmax}}$ | `GLGP_Vmax` | Vmax glycogenolysis | $1.39850910424213$ | mmol/min/l | ✓ |
| $\mathrm{GLGP}_{\mathrm{Km\_glyc}}$ | `GLGP_Km_glyc` | Km glycogen of the glycogenolysis | $10$ | mmol/l | ✓ |
| $\mathrm{GLC2PYR}_{\mathrm{Vmax}}$ | `GLC2PYR_Vmax` | Vmax glycolysis | $6.15403109488581$ | mmol/min/l | ✓ |
| $\mathrm{GLC2PYR}_{\mathrm{Km\_glc}}$ | `GLC2PYR_Km_glc` | Km glucose of the glycolysis | $0.5$ | mmol/l | ✓ |
| $\mathrm{GLC2PYR}_{\mathrm{Km\_adp}}$ | `GLC2PYR_Km_adp` | Km ADP of the glycolysis | $0.01$ | mmol/l | ✓ |
| $\mathrm{GLC2PYR}_{\mathrm{Km\_nad}}$ | `GLC2PYR_Km_nad` | Km NAD of the glycolysis | $0.01$ | mmol/l | ✓ |
| $\mathrm{GLC2PYR}_{\mathrm{Ki\_atp}}$ | `GLC2PYR_Ki_atp` | Ki ATP of the glycolysis | $0.336601350464608$ | mmol/l | ✓ |
| $\mathrm{GLC2PYR}_{\mathrm{n\_atp}}$ | `GLC2PYR_n_atp` | Hill coefficient ATP of the glycolysis | $4$ | \- | ✓ |
| $\mathrm{LDH}_{\mathrm{Vmax}}$ | `LDH_Vmax` | Vmax lactate dehydrogenase | $1$ | mmol/min/l | ✓ |
| $\mathrm{LDH}_{\mathrm{Km\_pyr}}$ | `LDH_Km_pyr` | Km pyruvate of the lactate dehydrogenase | $1$ | mmol/l | ✓ |
| $\mathrm{LDH}_{\mathrm{Km\_lac}}$ | `LDH_Km_lac` | Km lactate of the lactate dehydrogenase | $1$ | mmol/l | ✓ |
| $\mathrm{LDH}_{\mathrm{Km\_nadh}}$ | `LDH_Km_nadh` | Km NADH of the lactate dehydrogenase | $0.1$ | mmol/l | ✓ |
| $\mathrm{LDH}_{\mathrm{Km\_nad}}$ | `LDH_Km_nad` | Km NAD of the lactate dehydrogenase | $0.1$ | mmol/l | ✓ |
| $\mathrm{LDH}_{\mathrm{Keq}}$ | `LDH_Keq` | Keq lactate dehydrogenase | $1.5$ | \- | ✓ |
| $\mathrm{ATPU}_{\mathrm{Vmax}}$ | `ATPU_Vmax` | Vmax ATP use | $19.4033997807196$ | mmol/min/l | ✓ |
| $\mathrm{ATPU}_{\mathrm{Km\_atp}}$ | `ATPU_Km_atp` | Km ATP of the ATP use | $0.01$ | mmol/l | ✓ |
| $\mathrm{TCA}_{\mathrm{Vmax}}$ | `TCA_Vmax` | Vmax TCA cycle | $2.31884057971015$ | mmol/min/l | ✓ |
| $\mathrm{TCA}_{\mathrm{Km\_pyr}}$ | `TCA_Km_pyr` | Km pyruvate of the TCA cycle | $0.1$ | mmol/l | ✓ |
| $\mathrm{TCA}_{\mathrm{Km\_nad}}$ | `TCA_Km_nad` | Km NAD of the TCA cycle | $0.01$ | mmol/l | ✓ |
| $\mathrm{OXPHOS}_{\mathrm{Vmax}}$ | `OXPHOS_Vmax` | Vmax oxidative phosphorylation | $11.5942028985507$ | mmol/min/l | ✓ |
| $\mathrm{OXPHOS}_{\mathrm{Km\_nadh}}$ | `OXPHOS_Km_nadh` | Km NADH of the oxidative phosphorylation | $0.01$ | mmol/l | ✓ |
| $\mathrm{OXPHOS}_{\mathrm{Km\_o2}}$ | `OXPHOS_Km_o2` | Km oxygen of the oxidative phosphorylation | $0.0186$ | mmol/l | ✓ |
| $\mathrm{OXPHOS}_{\mathrm{Km\_adp}}$ | `OXPHOS_Km_adp` | Km ADP of the oxidative phosphorylation | $0.01$ | mmol/l | ✓ |
| $\mathrm{ROSP}_{\mathrm{Vmax}}$ | `ROSP_Vmax` | Vmax ROS production | $4.66500698556784$ | mmol/min/l | ✓ |
| $\mathrm{ROSP}_{\mathrm{Km\_nadh}}$ | `ROSP_Km_nadh` | Km NADH of the ROS production | $0.01$ | mmol/l | ✓ |
| $\mathrm{ROSP}_{\mathrm{Km\_o2}}$ | `ROSP_Km_o2` | Km oxygen of the ROS production | $0.131$ | mmol/l | ✓ |
| $\mathrm{ROSDETOX}_{\mathrm{k}}$ | `ROSDETOX_k` | rate constant ROS detoxification | $0.005$ | 1/min | ✓ |
| $\mathrm{ROSDETOX}_{\mathrm{Km\_ros}}$ | `ROSDETOX_Km_ros` | Km ROS of the ROS detoxification | $0.5$ | mmol/l | ✓ |
| $\mathrm{GR}_{\mathrm{k}}$ | `GR_k` | rate constant glutathione reductase | $0.005$ | 1/min | ✓ |
| $\mathrm{GR}_{\mathrm{Km\_nadph}}$ | `GR_Km_nadph` | Km NADPH of the glutathione reductase | $0.1$ | mmol/l | ✓ |
| $\mathrm{PPP}_{\mathrm{Vmax}}$ | `PPP_Vmax` | Vmax pentose phosphate pathway | $0.005$ | mmol/min/l | ✓ |
| $\mathrm{PPP}_{\mathrm{Km\_glc}}$ | `PPP_Km_glc` | Km glucose of the pentose phosphate pathway | $0.5$ | mmol/l | ✓ |
| $\mathrm{PPP}_{\mathrm{Km\_nadp}}$ | `PPP_Km_nadp` | Km NADP of the pentose phosphate pathway | $0.01$ | mmol/l | ✓ |
| $\mathrm{NEC}_{\mathrm{k}}$ | `NEC_k` | maximal rate of necrosis | $0.0076209386478597$ | 1/min | ✓ |
| $\mathrm{PROTEINR}_{\mathrm{k}}$ | `PROTEINR_k` | rate constant of the enzyme release of necrotic cells | $0.2$ | 1/min | ✓ |
| $\mathrm{KR}_{\mathrm{k}}$ | `KR_k` | rate constant of the potassium release of necrotic cells | $1$ | 1/min | ✓ |
| $\mathrm{ALT}_{\mathrm{content}}$ | `ALT_content` | ALT content of the cells | $1516.41272407661$ | mmol/l | ✓ |
| $\mathrm{AST}_{\mathrm{content}}$ | `AST_content` | AST content of the cells | $2047.26510124219$ | mmol/l | ✓ |
| $\mathrm{LDH}_{\mathrm{content}}$ | `LDH_content` | LDH content of the cells | $1847.11187644981$ | mmol/l | ✓ |
| $K_{\mathrm{content}}$ | `K_content` | potassium content of the cells | $140$ | mmol/l | ✓ |
| $\mathrm{BILE}_{\mathrm{Vmax}}$ | `BILE_Vmax` | maximal bile secretion per volume of cells | $0.0059325525128687$ | 1/min | ✓ |
| $\mathrm{BILE}_{\mathrm{Km\_atp}}$ | `BILE_Km_atp` | Km ATP of the bile secretion | $4.33684299135844$ | mmol/l | ✓ |
| $f_{\mathrm{alive\_start}}$ | `f_alive_start` | living fraction of the cells at the start | $1$ | \- | ✓ |
| $\mathrm{glc}_{\mathrm{start}}$ | `glc_start` | glucose (cells, start) | $5$ | mmol/l | ✓ |
| $\mathrm{glyc}_{\mathrm{start}}$ | `glyc_start` | glycogen (cells, start) | $291.972104569388$ | mmol/l | ✓ |
| $\mathrm{o2}_{\mathrm{start}}$ | `o2_start` | oxygen (cells, start) | $0.085$ | mmol/l | ✓ |
| $\mathrm{pyr}_{\mathrm{start}}$ | `pyr_start` | pyruvate (cells, start) | $0.8$ | mmol/l | ✓ |
| $\mathrm{lac}_{\mathrm{start}}$ | `lac_start` | lactate (cells, start) | $1$ | mmol/l | ✓ |
| $\mathrm{atp}_{\mathrm{start}}$ | `atp_start` | ATP (cells, start) | $3$ | mmol/l | ✓ |
| $\mathrm{adp}_{\mathrm{start}}$ | `adp_start` | ADP (cells, start) | $1$ | mmol/l | ✓ |
| $\mathrm{nad}_{\mathrm{start}}$ | `nad_start` | NAD (cells, start) | $0.1$ | mmol/l | ✓ |
| $\mathrm{nadh}_{\mathrm{start}}$ | `nadh_start` | NADH (cells, start) | $3.9$ | mmol/l | ✓ |
| $\mathrm{nadp}_{\mathrm{start}}$ | `nadp_start` | NADP (cells, start) | $0.03$ | mmol/l | ✓ |
| $\mathrm{nadph}_{\mathrm{start}}$ | `nadph_start` | NADPH (cells, start) | $0.3$ | mmol/l | ✓ |
| $\mathrm{ros}_{\mathrm{start}}$ | `ros_start` | ROS (cells, start) | $0$ | mmol/l | ✓ |
| $\mathrm{gsh}_{\mathrm{start}}$ | `gsh_start` | glutathione (cells, start) | $1$ | mmol/l | ✓ |
| $\mathrm{gssg}_{\mathrm{start}}$ | `gssg_start` | glutathione disulfide (cells, start) | $0$ | mmol/l | ✓ |
| $a_{\mathrm{alt}}$ | `a_alt` | specific activity of ALT | $1$ | μmol/s/mmol | ✓ |
| $a_{\mathrm{ast}}$ | `a_ast` | specific activity of AST | $1$ | μmol/s/mmol | ✓ |
| $a_{\mathrm{ldh}}$ | `a_ldh` | specific activity of LDH | $1$ | μmol/s/mmol | ✓ |
| $\mathrm{pO2}_{\mathrm{res}}$ | `pO2_res` | oxygen partial pressure (res) |  | kPa |  |
| $\mathrm{pCO2}_{\mathrm{res}}$ | `pCO2_res` | CO2 partial pressure (res) |  | kPa |  |
| $\mathrm{alt}_{\mathrm{act\_res}}$ | `alt_act_res` | ALT activity (res) |  | μmol/s/l |  |
| $\mathrm{ast}_{\mathrm{act\_res}}$ | `ast_act_res` | AST activity (res) |  | μmol/s/l |  |
| $\mathrm{ldh}_{\mathrm{act\_res}}$ | `ldh_act_res` | LDH activity (res) |  | μmol/s/l |  |
| $\mathrm{pO2}_{\mathrm{in}}$ | `pO2_in` | oxygen partial pressure (in) |  | kPa |  |
| $\mathrm{pCO2}_{\mathrm{in}}$ | `pCO2_in` | CO2 partial pressure (in) |  | kPa |  |
| $\mathrm{alt}_{\mathrm{act\_in}}$ | `alt_act_in` | ALT activity (in) |  | μmol/s/l |  |
| $\mathrm{ast}_{\mathrm{act\_in}}$ | `ast_act_in` | AST activity (in) |  | μmol/s/l |  |
| $\mathrm{ldh}_{\mathrm{act\_in}}$ | `ldh_act_in` | LDH activity (in) |  | μmol/s/l |  |
| $\mathrm{pO2}_{\mathrm{z1}}$ | `pO2_z1` | oxygen partial pressure (z1) |  | kPa |  |
| $\mathrm{pCO2}_{\mathrm{z1}}$ | `pCO2_z1` | CO2 partial pressure (z1) |  | kPa |  |
| $\mathrm{alt}_{\mathrm{act\_z1}}$ | `alt_act_z1` | ALT activity (z1) |  | μmol/s/l |  |
| $\mathrm{ast}_{\mathrm{act\_z1}}$ | `ast_act_z1` | AST activity (z1) |  | μmol/s/l |  |
| $\mathrm{ldh}_{\mathrm{act\_z1}}$ | `ldh_act_z1` | LDH activity (z1) |  | μmol/s/l |  |
| $\mathrm{pO2}_{\mathrm{z2}}$ | `pO2_z2` | oxygen partial pressure (z2) |  | kPa |  |
| $\mathrm{pCO2}_{\mathrm{z2}}$ | `pCO2_z2` | CO2 partial pressure (z2) |  | kPa |  |
| $\mathrm{alt}_{\mathrm{act\_z2}}$ | `alt_act_z2` | ALT activity (z2) |  | μmol/s/l |  |
| $\mathrm{ast}_{\mathrm{act\_z2}}$ | `ast_act_z2` | AST activity (z2) |  | μmol/s/l |  |
| $\mathrm{ldh}_{\mathrm{act\_z2}}$ | `ldh_act_z2` | LDH activity (z2) |  | μmol/s/l |  |
| $\mathrm{pO2}_{\mathrm{z3}}$ | `pO2_z3` | oxygen partial pressure (z3) |  | kPa |  |
| $\mathrm{pCO2}_{\mathrm{z3}}$ | `pCO2_z3` | CO2 partial pressure (z3) |  | kPa |  |
| $\mathrm{alt}_{\mathrm{act\_z3}}$ | `alt_act_z3` | ALT activity (z3) |  | μmol/s/l |  |
| $\mathrm{ast}_{\mathrm{act\_z3}}$ | `ast_act_z3` | AST activity (z3) |  | μmol/s/l |  |
| $\mathrm{ldh}_{\mathrm{act\_z3}}$ | `ldh_act_z3` | LDH activity (z3) |  | μmol/s/l |  |
| $\mathrm{pO2}_{\mathrm{z4}}$ | `pO2_z4` | oxygen partial pressure (z4) |  | kPa |  |
| $\mathrm{pCO2}_{\mathrm{z4}}$ | `pCO2_z4` | CO2 partial pressure (z4) |  | kPa |  |
| $\mathrm{alt}_{\mathrm{act\_z4}}$ | `alt_act_z4` | ALT activity (z4) |  | μmol/s/l |  |
| $\mathrm{ast}_{\mathrm{act\_z4}}$ | `ast_act_z4` | AST activity (z4) |  | μmol/s/l |  |
| $\mathrm{ldh}_{\mathrm{act\_z4}}$ | `ldh_act_z4` | LDH activity (z4) |  | μmol/s/l |  |
| $\mathrm{pO2}_{\mathrm{z5}}$ | `pO2_z5` | oxygen partial pressure (z5) |  | kPa |  |
| $\mathrm{pCO2}_{\mathrm{z5}}$ | `pCO2_z5` | CO2 partial pressure (z5) |  | kPa |  |
| $\mathrm{alt}_{\mathrm{act\_z5}}$ | `alt_act_z5` | ALT activity (z5) |  | μmol/s/l |  |
| $\mathrm{ast}_{\mathrm{act\_z5}}$ | `ast_act_z5` | AST activity (z5) |  | μmol/s/l |  |
| $\mathrm{ldh}_{\mathrm{act\_z5}}$ | `ldh_act_z5` | LDH activity (z5) |  | μmol/s/l |  |
| $\mathrm{pO2}_{\mathrm{z6}}$ | `pO2_z6` | oxygen partial pressure (z6) |  | kPa |  |
| $\mathrm{pCO2}_{\mathrm{z6}}$ | `pCO2_z6` | CO2 partial pressure (z6) |  | kPa |  |
| $\mathrm{alt}_{\mathrm{act\_z6}}$ | `alt_act_z6` | ALT activity (z6) |  | μmol/s/l |  |
| $\mathrm{ast}_{\mathrm{act\_z6}}$ | `ast_act_z6` | AST activity (z6) |  | μmol/s/l |  |
| $\mathrm{ldh}_{\mathrm{act\_z6}}$ | `ldh_act_z6` | LDH activity (z6) |  | μmol/s/l |  |
| $\mathrm{pO2}_{\mathrm{z7}}$ | `pO2_z7` | oxygen partial pressure (z7) |  | kPa |  |
| $\mathrm{pCO2}_{\mathrm{z7}}$ | `pCO2_z7` | CO2 partial pressure (z7) |  | kPa |  |
| $\mathrm{alt}_{\mathrm{act\_z7}}$ | `alt_act_z7` | ALT activity (z7) |  | μmol/s/l |  |
| $\mathrm{ast}_{\mathrm{act\_z7}}$ | `ast_act_z7` | AST activity (z7) |  | μmol/s/l |  |
| $\mathrm{ldh}_{\mathrm{act\_z7}}$ | `ldh_act_z7` | LDH activity (z7) |  | μmol/s/l |  |
| $\mathrm{pO2}_{\mathrm{z8}}$ | `pO2_z8` | oxygen partial pressure (z8) |  | kPa |  |
| $\mathrm{pCO2}_{\mathrm{z8}}$ | `pCO2_z8` | CO2 partial pressure (z8) |  | kPa |  |
| $\mathrm{alt}_{\mathrm{act\_z8}}$ | `alt_act_z8` | ALT activity (z8) |  | μmol/s/l |  |
| $\mathrm{ast}_{\mathrm{act\_z8}}$ | `ast_act_z8` | AST activity (z8) |  | μmol/s/l |  |
| $\mathrm{ldh}_{\mathrm{act\_z8}}$ | `ldh_act_z8` | LDH activity (z8) |  | μmol/s/l |  |
| $\mathrm{pO2}_{\mathrm{z9}}$ | `pO2_z9` | oxygen partial pressure (z9) |  | kPa |  |
| $\mathrm{pCO2}_{\mathrm{z9}}$ | `pCO2_z9` | CO2 partial pressure (z9) |  | kPa |  |
| $\mathrm{alt}_{\mathrm{act\_z9}}$ | `alt_act_z9` | ALT activity (z9) |  | μmol/s/l |  |
| $\mathrm{ast}_{\mathrm{act\_z9}}$ | `ast_act_z9` | AST activity (z9) |  | μmol/s/l |  |
| $\mathrm{ldh}_{\mathrm{act\_z9}}$ | `ldh_act_z9` | LDH activity (z9) |  | μmol/s/l |  |
| $\mathrm{pO2}_{\mathrm{z10}}$ | `pO2_z10` | oxygen partial pressure (z10) |  | kPa |  |
| $\mathrm{pCO2}_{\mathrm{z10}}$ | `pCO2_z10` | CO2 partial pressure (z10) |  | kPa |  |
| $\mathrm{alt}_{\mathrm{act\_z10}}$ | `alt_act_z10` | ALT activity (z10) |  | μmol/s/l |  |
| $\mathrm{ast}_{\mathrm{act\_z10}}$ | `ast_act_z10` | AST activity (z10) |  | μmol/s/l |  |
| $\mathrm{ldh}_{\mathrm{act\_z10}}$ | `ldh_act_z10` | LDH activity (z10) |  | μmol/s/l |  |
| $\mathrm{pO2}_{\mathrm{z11}}$ | `pO2_z11` | oxygen partial pressure (z11) |  | kPa |  |
| $\mathrm{pCO2}_{\mathrm{z11}}$ | `pCO2_z11` | CO2 partial pressure (z11) |  | kPa |  |
| $\mathrm{alt}_{\mathrm{act\_z11}}$ | `alt_act_z11` | ALT activity (z11) |  | μmol/s/l |  |
| $\mathrm{ast}_{\mathrm{act\_z11}}$ | `ast_act_z11` | AST activity (z11) |  | μmol/s/l |  |
| $\mathrm{ldh}_{\mathrm{act\_z11}}$ | `ldh_act_z11` | LDH activity (z11) |  | μmol/s/l |  |
| $\mathrm{pO2}_{\mathrm{z12}}$ | `pO2_z12` | oxygen partial pressure (z12) |  | kPa |  |
| $\mathrm{pCO2}_{\mathrm{z12}}$ | `pCO2_z12` | CO2 partial pressure (z12) |  | kPa |  |
| $\mathrm{alt}_{\mathrm{act\_z12}}$ | `alt_act_z12` | ALT activity (z12) |  | μmol/s/l |  |
| $\mathrm{ast}_{\mathrm{act\_z12}}$ | `ast_act_z12` | AST activity (z12) |  | μmol/s/l |  |
| $\mathrm{ldh}_{\mathrm{act\_z12}}$ | `ldh_act_z12` | LDH activity (z12) |  | μmol/s/l |  |
| $\mathrm{pO2}_{\mathrm{z13}}$ | `pO2_z13` | oxygen partial pressure (z13) |  | kPa |  |
| $\mathrm{pCO2}_{\mathrm{z13}}$ | `pCO2_z13` | CO2 partial pressure (z13) |  | kPa |  |
| $\mathrm{alt}_{\mathrm{act\_z13}}$ | `alt_act_z13` | ALT activity (z13) |  | μmol/s/l |  |
| $\mathrm{ast}_{\mathrm{act\_z13}}$ | `ast_act_z13` | AST activity (z13) |  | μmol/s/l |  |
| $\mathrm{ldh}_{\mathrm{act\_z13}}$ | `ldh_act_z13` | LDH activity (z13) |  | μmol/s/l |  |
| $\mathrm{pO2}_{\mathrm{z14}}$ | `pO2_z14` | oxygen partial pressure (z14) |  | kPa |  |
| $\mathrm{pCO2}_{\mathrm{z14}}$ | `pCO2_z14` | CO2 partial pressure (z14) |  | kPa |  |
| $\mathrm{alt}_{\mathrm{act\_z14}}$ | `alt_act_z14` | ALT activity (z14) |  | μmol/s/l |  |
| $\mathrm{ast}_{\mathrm{act\_z14}}$ | `ast_act_z14` | AST activity (z14) |  | μmol/s/l |  |
| $\mathrm{ldh}_{\mathrm{act\_z14}}$ | `ldh_act_z14` | LDH activity (z14) |  | μmol/s/l |  |
| $\mathrm{pO2}_{\mathrm{z15}}$ | `pO2_z15` | oxygen partial pressure (z15) |  | kPa |  |
| $\mathrm{pCO2}_{\mathrm{z15}}$ | `pCO2_z15` | CO2 partial pressure (z15) |  | kPa |  |
| $\mathrm{alt}_{\mathrm{act\_z15}}$ | `alt_act_z15` | ALT activity (z15) |  | μmol/s/l |  |
| $\mathrm{ast}_{\mathrm{act\_z15}}$ | `ast_act_z15` | AST activity (z15) |  | μmol/s/l |  |
| $\mathrm{ldh}_{\mathrm{act\_z15}}$ | `ldh_act_z15` | LDH activity (z15) |  | μmol/s/l |  |
| $\mathrm{pO2}_{\mathrm{z16}}$ | `pO2_z16` | oxygen partial pressure (z16) |  | kPa |  |
| $\mathrm{pCO2}_{\mathrm{z16}}$ | `pCO2_z16` | CO2 partial pressure (z16) |  | kPa |  |
| $\mathrm{alt}_{\mathrm{act\_z16}}$ | `alt_act_z16` | ALT activity (z16) |  | μmol/s/l |  |
| $\mathrm{ast}_{\mathrm{act\_z16}}$ | `ast_act_z16` | AST activity (z16) |  | μmol/s/l |  |
| $\mathrm{ldh}_{\mathrm{act\_z16}}$ | `ldh_act_z16` | LDH activity (z16) |  | μmol/s/l |  |
| $\mathrm{pO2}_{\mathrm{z17}}$ | `pO2_z17` | oxygen partial pressure (z17) |  | kPa |  |
| $\mathrm{pCO2}_{\mathrm{z17}}$ | `pCO2_z17` | CO2 partial pressure (z17) |  | kPa |  |
| $\mathrm{alt}_{\mathrm{act\_z17}}$ | `alt_act_z17` | ALT activity (z17) |  | μmol/s/l |  |
| $\mathrm{ast}_{\mathrm{act\_z17}}$ | `ast_act_z17` | AST activity (z17) |  | μmol/s/l |  |
| $\mathrm{ldh}_{\mathrm{act\_z17}}$ | `ldh_act_z17` | LDH activity (z17) |  | μmol/s/l |  |
| $\mathrm{pO2}_{\mathrm{z18}}$ | `pO2_z18` | oxygen partial pressure (z18) |  | kPa |  |
| $\mathrm{pCO2}_{\mathrm{z18}}$ | `pCO2_z18` | CO2 partial pressure (z18) |  | kPa |  |
| $\mathrm{alt}_{\mathrm{act\_z18}}$ | `alt_act_z18` | ALT activity (z18) |  | μmol/s/l |  |
| $\mathrm{ast}_{\mathrm{act\_z18}}$ | `ast_act_z18` | AST activity (z18) |  | μmol/s/l |  |
| $\mathrm{ldh}_{\mathrm{act\_z18}}$ | `ldh_act_z18` | LDH activity (z18) |  | μmol/s/l |  |
| $\mathrm{pO2}_{\mathrm{z19}}$ | `pO2_z19` | oxygen partial pressure (z19) |  | kPa |  |
| $\mathrm{pCO2}_{\mathrm{z19}}$ | `pCO2_z19` | CO2 partial pressure (z19) |  | kPa |  |
| $\mathrm{alt}_{\mathrm{act\_z19}}$ | `alt_act_z19` | ALT activity (z19) |  | μmol/s/l |  |
| $\mathrm{ast}_{\mathrm{act\_z19}}$ | `ast_act_z19` | AST activity (z19) |  | μmol/s/l |  |
| $\mathrm{ldh}_{\mathrm{act\_z19}}$ | `ldh_act_z19` | LDH activity (z19) |  | μmol/s/l |  |
| $\mathrm{pO2}_{\mathrm{z20}}$ | `pO2_z20` | oxygen partial pressure (z20) |  | kPa |  |
| $\mathrm{pCO2}_{\mathrm{z20}}$ | `pCO2_z20` | CO2 partial pressure (z20) |  | kPa |  |
| $\mathrm{alt}_{\mathrm{act\_z20}}$ | `alt_act_z20` | ALT activity (z20) |  | μmol/s/l |  |
| $\mathrm{ast}_{\mathrm{act\_z20}}$ | `ast_act_z20` | AST activity (z20) |  | μmol/s/l |  |
| $\mathrm{ldh}_{\mathrm{act\_z20}}$ | `ldh_act_z20` | LDH activity (z20) |  | μmol/s/l |  |
| $\mathrm{pO2}_{\mathrm{out}}$ | `pO2_out` | oxygen partial pressure (out) |  | kPa |  |
| $\mathrm{pCO2}_{\mathrm{out}}$ | `pCO2_out` | CO2 partial pressure (out) |  | kPa |  |
| $\mathrm{alt}_{\mathrm{act\_out}}$ | `alt_act_out` | ALT activity (out) |  | μmol/s/l |  |
| $\mathrm{ast}_{\mathrm{act\_out}}$ | `ast_act_out` | AST activity (out) |  | μmol/s/l |  |
| $\mathrm{ldh}_{\mathrm{act\_out}}$ | `ldh_act_out` | LDH activity (out) |  | μmol/s/l |  |
| $\mathrm{glc}_{\mathrm{pp}}$ | `glc_pp` | glucose (perfusate, periportal mean) |  | mmol/l |  |
| $\mathrm{o2}_{\mathrm{pp}}$ | `o2_pp` | oxygen (perfusate, periportal mean) |  | mmol/l |  |
| $\mathrm{lac}_{\mathrm{pp}}$ | `lac_pp` | lactate (perfusate, periportal mean) |  | mmol/l |  |
| $\mathrm{co2}_{\mathrm{pp}}$ | `co2_pp` | CO2 (perfusate, periportal mean) |  | mmol/l |  |
| $\mathrm{hco3}_{\mathrm{pp}}$ | `hco3_pp` | bicarbonate (perfusate, periportal mean) |  | mmol/l |  |
| $h_{\mathrm{pp}}$ | `h_pp` | protons (perfusate, periportal mean) |  | mmol/l |  |
| $k_{\mathrm{pp}}$ | `k_pp` | potassium (perfusate, periportal mean) |  | mmol/l |  |
| $\mathrm{alt}_{\mathrm{pp}}$ | `alt_pp` | ALT (perfusate, periportal mean) |  | mmol/l |  |
| $\mathrm{ast}_{\mathrm{pp}}$ | `ast_pp` | AST (perfusate, periportal mean) |  | mmol/l |  |
| $\mathrm{ldh}_{\mathrm{pp}}$ | `ldh_pp` | LDH (perfusate, periportal mean) |  | mmol/l |  |
| $\mathrm{damp}_{\mathrm{pp}}$ | `damp_pp` | tracer damp (perfusate, periportal mean) |  | mmol/l |  |
| $\mathrm{hbo2}_{\mathrm{pp}}$ | `hbo2_pp` | tracer hbo2 (perfusate, periportal mean) |  | mmol/l |  |
| $\mathrm{tca}_{\mathrm{pp}}$ | `tca_pp` | tracer tca (perfusate, periportal mean) |  | mmol/l |  |
| $\mathrm{glc}_{\mathrm{pp\_cell}}$ | `glc_pp_cell` | glucose (cells, periportal mean) |  | mmol/l |  |
| $\mathrm{glyc}_{\mathrm{pp\_cell}}$ | `glyc_pp_cell` | glycogen (cells, periportal mean) |  | mmol/l |  |
| $\mathrm{o2}_{\mathrm{pp\_cell}}$ | `o2_pp_cell` | oxygen (cells, periportal mean) |  | mmol/l |  |
| $\mathrm{pyr}_{\mathrm{pp\_cell}}$ | `pyr_pp_cell` | pyruvate (cells, periportal mean) |  | mmol/l |  |
| $\mathrm{lac}_{\mathrm{pp\_cell}}$ | `lac_pp_cell` | lactate (cells, periportal mean) |  | mmol/l |  |
| $\mathrm{atp}_{\mathrm{pp\_cell}}$ | `atp_pp_cell` | ATP (cells, periportal mean) |  | mmol/l |  |
| $\mathrm{adp}_{\mathrm{pp\_cell}}$ | `adp_pp_cell` | ADP (cells, periportal mean) |  | mmol/l |  |
| $\mathrm{nad}_{\mathrm{pp\_cell}}$ | `nad_pp_cell` | NAD (cells, periportal mean) |  | mmol/l |  |
| $\mathrm{nadh}_{\mathrm{pp\_cell}}$ | `nadh_pp_cell` | NADH (cells, periportal mean) |  | mmol/l |  |
| $\mathrm{nadp}_{\mathrm{pp\_cell}}$ | `nadp_pp_cell` | NADP (cells, periportal mean) |  | mmol/l |  |
| $\mathrm{nadph}_{\mathrm{pp\_cell}}$ | `nadph_pp_cell` | NADPH (cells, periportal mean) |  | mmol/l |  |
| $\mathrm{ros}_{\mathrm{pp\_cell}}$ | `ros_pp_cell` | ROS (cells, periportal mean) |  | mmol/l |  |
| $\mathrm{gsh}_{\mathrm{pp\_cell}}$ | `gsh_pp_cell` | glutathione (cells, periportal mean) |  | mmol/l |  |
| $\mathrm{gssg}_{\mathrm{pp\_cell}}$ | `gssg_pp_cell` | glutathione disulfide (cells, periportal mean) |  | mmol/l |  |
| $k_{\mathrm{pp\_cell}}$ | `k_pp_cell` | potassium (cells, periportal mean) |  | mmol/l |  |
| $\mathrm{alt}_{\mathrm{pp\_cell}}$ | `alt_pp_cell` | ALT (cells, periportal mean) |  | mmol/l |  |
| $\mathrm{ast}_{\mathrm{pp\_cell}}$ | `ast_pp_cell` | AST (cells, periportal mean) |  | mmol/l |  |
| $\mathrm{ldh}_{\mathrm{pp\_cell}}$ | `ldh_pp_cell` | LDH (cells, periportal mean) |  | mmol/l |  |
| $f_{\mathrm{alive\_pp}}$ | `f_alive_pp` | living fraction of the cells (periportal mean) |  | \- |  |
| $\mathrm{pH}_{\mathrm{pp}}$ | `pH_pp` | pH (periportal mean) |  | \- |  |
| $\mathrm{pO2}_{\mathrm{pp}}$ | `pO2_pp` | oxygen partial pressure (pp) |  | kPa |  |
| $\mathrm{pCO2}_{\mathrm{pp}}$ | `pCO2_pp` | CO2 partial pressure (pp) |  | kPa |  |
| $\mathrm{alt}_{\mathrm{act\_pp}}$ | `alt_act_pp` | ALT activity (pp) |  | μmol/s/l |  |
| $\mathrm{ast}_{\mathrm{act\_pp}}$ | `ast_act_pp` | AST activity (pp) |  | μmol/s/l |  |
| $\mathrm{ldh}_{\mathrm{act\_pp}}$ | `ldh_act_pp` | LDH activity (pp) |  | μmol/s/l |  |
| $\mathrm{glc}_{\mathrm{pc}}$ | `glc_pc` | glucose (perfusate, pericentral mean) |  | mmol/l |  |
| $\mathrm{o2}_{\mathrm{pc}}$ | `o2_pc` | oxygen (perfusate, pericentral mean) |  | mmol/l |  |
| $\mathrm{lac}_{\mathrm{pc}}$ | `lac_pc` | lactate (perfusate, pericentral mean) |  | mmol/l |  |
| $\mathrm{co2}_{\mathrm{pc}}$ | `co2_pc` | CO2 (perfusate, pericentral mean) |  | mmol/l |  |
| $\mathrm{hco3}_{\mathrm{pc}}$ | `hco3_pc` | bicarbonate (perfusate, pericentral mean) |  | mmol/l |  |
| $h_{\mathrm{pc}}$ | `h_pc` | protons (perfusate, pericentral mean) |  | mmol/l |  |
| $k_{\mathrm{pc}}$ | `k_pc` | potassium (perfusate, pericentral mean) |  | mmol/l |  |
| $\mathrm{alt}_{\mathrm{pc}}$ | `alt_pc` | ALT (perfusate, pericentral mean) |  | mmol/l |  |
| $\mathrm{ast}_{\mathrm{pc}}$ | `ast_pc` | AST (perfusate, pericentral mean) |  | mmol/l |  |
| $\mathrm{ldh}_{\mathrm{pc}}$ | `ldh_pc` | LDH (perfusate, pericentral mean) |  | mmol/l |  |
| $\mathrm{damp}_{\mathrm{pc}}$ | `damp_pc` | tracer damp (perfusate, pericentral mean) |  | mmol/l |  |
| $\mathrm{hbo2}_{\mathrm{pc}}$ | `hbo2_pc` | tracer hbo2 (perfusate, pericentral mean) |  | mmol/l |  |
| $\mathrm{tca}_{\mathrm{pc}}$ | `tca_pc` | tracer tca (perfusate, pericentral mean) |  | mmol/l |  |
| $\mathrm{glc}_{\mathrm{pc\_cell}}$ | `glc_pc_cell` | glucose (cells, pericentral mean) |  | mmol/l |  |
| $\mathrm{glyc}_{\mathrm{pc\_cell}}$ | `glyc_pc_cell` | glycogen (cells, pericentral mean) |  | mmol/l |  |
| $\mathrm{o2}_{\mathrm{pc\_cell}}$ | `o2_pc_cell` | oxygen (cells, pericentral mean) |  | mmol/l |  |
| $\mathrm{pyr}_{\mathrm{pc\_cell}}$ | `pyr_pc_cell` | pyruvate (cells, pericentral mean) |  | mmol/l |  |
| $\mathrm{lac}_{\mathrm{pc\_cell}}$ | `lac_pc_cell` | lactate (cells, pericentral mean) |  | mmol/l |  |
| $\mathrm{atp}_{\mathrm{pc\_cell}}$ | `atp_pc_cell` | ATP (cells, pericentral mean) |  | mmol/l |  |
| $\mathrm{adp}_{\mathrm{pc\_cell}}$ | `adp_pc_cell` | ADP (cells, pericentral mean) |  | mmol/l |  |
| $\mathrm{nad}_{\mathrm{pc\_cell}}$ | `nad_pc_cell` | NAD (cells, pericentral mean) |  | mmol/l |  |
| $\mathrm{nadh}_{\mathrm{pc\_cell}}$ | `nadh_pc_cell` | NADH (cells, pericentral mean) |  | mmol/l |  |
| $\mathrm{nadp}_{\mathrm{pc\_cell}}$ | `nadp_pc_cell` | NADP (cells, pericentral mean) |  | mmol/l |  |
| $\mathrm{nadph}_{\mathrm{pc\_cell}}$ | `nadph_pc_cell` | NADPH (cells, pericentral mean) |  | mmol/l |  |
| $\mathrm{ros}_{\mathrm{pc\_cell}}$ | `ros_pc_cell` | ROS (cells, pericentral mean) |  | mmol/l |  |
| $\mathrm{gsh}_{\mathrm{pc\_cell}}$ | `gsh_pc_cell` | glutathione (cells, pericentral mean) |  | mmol/l |  |
| $\mathrm{gssg}_{\mathrm{pc\_cell}}$ | `gssg_pc_cell` | glutathione disulfide (cells, pericentral mean) |  | mmol/l |  |
| $k_{\mathrm{pc\_cell}}$ | `k_pc_cell` | potassium (cells, pericentral mean) |  | mmol/l |  |
| $\mathrm{alt}_{\mathrm{pc\_cell}}$ | `alt_pc_cell` | ALT (cells, pericentral mean) |  | mmol/l |  |
| $\mathrm{ast}_{\mathrm{pc\_cell}}$ | `ast_pc_cell` | AST (cells, pericentral mean) |  | mmol/l |  |
| $\mathrm{ldh}_{\mathrm{pc\_cell}}$ | `ldh_pc_cell` | LDH (cells, pericentral mean) |  | mmol/l |  |
| $f_{\mathrm{alive\_pc}}$ | `f_alive_pc` | living fraction of the cells (pericentral mean) |  | \- |  |
| $\mathrm{pH}_{\mathrm{pc}}$ | `pH_pc` | pH (pericentral mean) |  | \- |  |
| $\mathrm{pO2}_{\mathrm{pc}}$ | `pO2_pc` | oxygen partial pressure (pc) |  | kPa |  |
| $\mathrm{pCO2}_{\mathrm{pc}}$ | `pCO2_pc` | CO2 partial pressure (pc) |  | kPa |  |
| $\mathrm{alt}_{\mathrm{act\_pc}}$ | `alt_act_pc` | ALT activity (pc) |  | μmol/s/l |  |
| $\mathrm{ast}_{\mathrm{act\_pc}}$ | `ast_act_pc` | AST activity (pc) |  | μmol/s/l |  |
| $\mathrm{ldh}_{\mathrm{act\_pc}}$ | `ldh_act_pc` | LDH activity (pc) |  | μmol/s/l |  |
| $\mathrm{bile}_{\mathrm{rate}}$ | `bile_rate` | bile secretion of the organ |  | μl/min |  |
| $\mathrm{bile}$ | `bile` | bile volume of the organ |  | μl |  |
| $\mathrm{bile}_{\mathrm{per\_mass}}$ | `bile_per_mass` | bile volume per mass of the organ |  | μl/g |  |
| $\mathrm{VO}_{2}$ | `VO2` | oxygen uptake of the organ |  | mmol/min |  |
| $\mathrm{HMGB1}_{\mathrm{content}}$ | `HMGB1_content` | nuclear HMGB1 of the cells at the start | $0.001$ | mmol/l | ✓ |
| $\mathrm{HMGB1}_{\mathrm{area}}$ | `HMGB1_area` | positive area of the nuclear HMGB1 in a normal liver | $0.2$ | \- | ✓ |
| $\mathrm{HMGB1R}_{\mathrm{k}}$ | `HMGB1R_k` | rate constant of the translocation of HMGB1 at a saturating drive | $0.00255814501736783$ | 1/min | ✓ |
| $\mathrm{HMGB1X}_{\mathrm{k}}$ | `HMGB1X_k` | rate constant of the release of cytoplasmic HMGB1 into the sinusoid | $1.07100723890047 \times 10^{-6}$ | 1/min | ✓ |
| $\mathrm{DAMP}_{\mathrm{content}}$ | `DAMP_content` | content of the signal released by a dying cell | $2.11141174177798$ | mmol/l | ✓ |
| $\mathrm{HMGB1R}_{\mathrm{Km\_ros}}$ | `HMGB1R_Km_ros` | ROS of the half drive of the translocation of HMGB1 | $0.955884637664208$ | mmol/l | ✓ |
| $\mathrm{DAMP}_{\mathrm{Km}}$ | `DAMP_Km` | signal of the half drive of the ROS production | $0.00559314420992636$ | mmol/l | ✓ |
| $\mathrm{ROSP}_{\mathrm{o2}}$ | `ROSP_o2` | oxygen of half the hypoxia | $0.134056932105766$ | mmol/l | ✓ |
| $\mathrm{ROSP}_{\mathrm{n\_o2}}$ | `ROSP_n_o2` | Hill coefficient of the hypoxia | $4$ | \- | ✓ |
| $\mathrm{Hb}_{\mathrm{T}}$ | `Hb_T` | heme of the perfusate | $0$ | mmol/l | ✓ |
| $\mathrm{HB}_{\mathrm{P50}}$ | `HB_P50` | partial pressure of the half saturation of the hemoglobin | $4.63$ | kPa | ✓ |
| $\mathrm{HB}_{\mathrm{n}}$ | `HB_n` | Hill coefficient of the hemoglobin | $2.88$ | \- | ✓ |
| $\mathrm{HB}_{\mathrm{k}}$ | `HB_k` | rate constant of the equilibration of the bound oxygen | $1000$ | 1/min | ✓ |
| $\mathrm{PS}_{\mathrm{O2}}$ | `PS_O2` | permeability of the exchange of oxygen between sinusoid and cells | $7.83408522734243$ | 1/min | ✓ |
| $\mathrm{PS}_{\mathrm{HB}}$ | `PS_HB` | permeability of the uptake of the oxygen of the carrier | $1.29567184736913$ | 1/min | ✓ |
| $\mathrm{NEC}_{\mathrm{f\_sig}}$ | `NEC_f_sig` | trigger of necrosis by the signal alone | $0.0159363871470167$ | \- | ✓ |
| $K_{\mathrm{O2}}$ | `K_O2` | partition of oxygen between cells and plasma | $2.62$ | \- | ✓ |
| $k_{\mathrm{D\_O2}}$ | `k_D_O2` | temperature coefficient of the diffusion of oxygen | $0.0225$ | 1/K | ✓ |
| $\mathrm{WIT}$ | `WIT` | warm ischemia time of the donor | $30$ | min | ✓ |
| $f_{\mathrm{bile\_donor}}$ | `f_bile_donor` | factor of the donor on the bile secretion (BILE\_Vmax and BSEP\_Vmax) | $1$ | \- | ✓ |
| $f_{\mathrm{nec\_donor}}$ | `f_nec_donor` | factor of the donor on the rate of the necrosis (NEC\_k) | $1$ | \- | ✓ |
| $\mathrm{WI}_{\mathrm{ref}}$ | `WI_ref` | warm ischemia time of the full ischemic injury | $60$ | min | ✓ |
| $\mathrm{WI}_{\mathrm{k}}$ | `WI_k` | rate constant of the recovery from the ischemic injury | $0.00709833654832466$ | 1/min | ✓ |
| $\mathrm{WI}_{\mathrm{ox}}$ | `WI_ox` | suppression of the TCA cycle and the oxidative phosphorylation by the full ischemic injury | $0.97996600081639$ | \- | ✓ |
| $\mathrm{WI}_{\mathrm{nec}}$ | `WI_nec` | rate constant of the death of cells by the full ischemic injury | $4.82674210364521 \times 10^{-5}$ | 1/min | ✓ |
| $\mathrm{tca}_{\mathrm{fresh}}$ | `tca_fresh` | bile acids of the fresh perfusate | $0.002$ | mmol/l | ✓ |
| $\mathrm{NTCP}_{\mathrm{Vmax}}$ | `NTCP_Vmax` | maximal uptake of bile acids into the cells (NTCP) | $1.81$ | mmol/min/l | ✓ |
| $\mathrm{NTCP}_{\mathrm{Km}}$ | `NTCP_Km` | Michaelis constant of the uptake of bile acids | $0.046$ | mmol/l | ✓ |
| $\mathrm{BSEP}_{\mathrm{Vmax}}$ | `BSEP_Vmax` | maximal secretion of bile salts into the bile (BSEP) | $0.0594103424113933$ | mmol/min/l | ✓ |
| $\mathrm{BSEP}_{\mathrm{Km}}$ | `BSEP_Km` | Michaelis constant of the secretion of bile salts | $0.05$ | mmol/l | ✓ |
| $\mathrm{BS}_{\mathrm{chol}}$ | `BS_chol` | bile volume per amount of secreted bile salts | $0.0106$ | l/mmol | ✓ |
| $\mathrm{BS}_{\mathrm{cell0}}$ | `BS_cell0` | bile salts of the cells at the start | $0.05$ | mmol/l | ✓ |
| $\mathrm{REP}_{\mathrm{Vmax}}$ | `REP_Vmax` | maximal ATP use of the restoration after the ischemia | $16.9616184745821$ | mmol/min/l | ✓ |
| $\mathrm{REP}_{\mathrm{cap}}$ | `REP_cap` | ATP of the restoration after the procurement | $146.305294000966$ | mmol/l | ✓ |
| $\mathrm{REP}_{\mathrm{wi}}$ | `REP_wi` | additional restoration per reference time of warm ischemia | $1.90775312438931$ | \- | ✓ |
| $\mathrm{SUC}_{\mathrm{wi}}$ | `SUC_wi` | succinate accumulated per minute of warm ischemia | $0.05$ | mmol/l/min | ✓ |
| $\mathrm{SDH}_{\mathrm{k}}$ | `SDH_k` | rate constant of the oxidation of the succinate | $0.5$ | 1/min | ✓ |
| $\mathrm{RET}_{\mathrm{f}}$ | `RET_f` | ROS by the reverse electron transport per oxidized succinate | $0.000656313568273889$ | \- | ✓ |
| $\mathrm{FA}_{0}$ | `FA_0` | fatty acids of the cells at the start | $31.7$ | mmol/l | ✓ |
| $\mathrm{FAO}_{\mathrm{Vmax}}$ | `FAO_Vmax` | maximal beta-oxidation of fatty acids | $0.48288059596753$ | mmol/min/l | ✓ |
| $\mathrm{FAO}_{\mathrm{Km\_fa}}$ | `FAO_Km_fa` | Michaelis constant of the fatty acids of the beta-oxidation | $5$ | mmol/l | ✓ |
| $\mathrm{NEC}_{\mathrm{atp}}$ | `NEC_atp` | ATP of half the energy deficit of necrosis | $0.0513442116855562$ | mmol/l | ✓ |
| $\mathrm{NEC}_{\mathrm{n\_atp}}$ | `NEC_n_atp` | Hill coefficient of the energy deficit | $4$ | \- | ✓ |
| $\mathrm{Ea}$ | `Ea` | activation energy of the rates | $88921.0936901496$ | J/mol | ✓ |
| $\mathrm{NEC}_{\mathrm{tau}}$ | `NEC_tau` | time constant of the injury of a cell before necrosis | $27.0379271733051$ | min | ✓ |
| $f_{\mathrm{D\_o2}}$ | `f_D_o2` | temperature factor of the diffusion of oxygen |  | \- |  |
| $\mathrm{DO}_{2}$ | `DO2` | oxygen delivery at the inflow |  | mmol/min |  |
| $\mathrm{ATP}_{\mathrm{per\_mass}}$ | `ATP_per_mass` | ATP of the living cells per mass of liver |  | mmol/kg |  |
| $s_{\mathrm{wi}}$ | `s_wi` | ischemic injury of the warm ischemia |  | \- |  |
| $\mathrm{VO2}_{\mathrm{per\_mass}}$ | `VO2_per_mass` | oxygen uptake per mass of the liver |  | mmol/min/kg |  |
| $\mathrm{bile}_{\mathrm{rate\_per\_mass}}$ | `bile_rate_per_mass` | bile rate per mass of the organ |  | μl/min/g |  |
| $\mathrm{hmgb1}_{\mathrm{area\_pp}}$ | `hmgb1_area_pp` | positive area of the nuclear HMGB1 (periportal) |  | \- |  |
| $\mathrm{hmgb1}_{\mathrm{area\_pc}}$ | `hmgb1_area_pc` | positive area of the nuclear HMGB1 (pericentral) |  | \- |  |
| $\mathrm{M01}_{\mathrm{\_f\_T}}$ | `M01__f_T` | temperature factor of the rates (Arrhenius) | $1$ | \- | ✓ |
| $\mathrm{pH}_{\mathrm{z1}}$ | `pH_z1` | pH (ext) |  | \- |  |
| $v_{\mathrm{nec\_z1}}$ | `v_nec_z1` | rate of necrosis |  | 1/min |  |
| $f_{\mathrm{alive\_z1}}$ | `f_alive_z1` | living fraction of the cells | $1$ | \- |  |
| $\mathrm{Vbile}_{\mathrm{z1}}$ | `Vbile_z1` | bile volume | $0$ | l |  |
| $s_{\mathrm{hyp\_z1}}$ | `s_hyp_z1` | hypoxia |  | \- |  |
| $s_{\mathrm{sig\_z1}}$ | `s_sig_z1` | reperfused signal |  | \- |  |
| $s_{\mathrm{atp\_z1}}$ | `s_atp_z1` | energy deficit |  | \- |  |
| $\mathrm{dmg}_{\mathrm{z1}}$ | `dmg_z1` | injury of the cells | $0$ | \- |  |
| $\mathrm{rep}_{\mathrm{z1}}$ | `rep_z1` | remaining restoration after the ischemia | $1$ | \- |  |
| $\mathrm{M02}_{\mathrm{\_f\_T}}$ | `M02__f_T` | temperature factor of the rates (Arrhenius) | $1$ | \- | ✓ |
| $\mathrm{pH}_{\mathrm{z2}}$ | `pH_z2` | pH (ext) |  | \- |  |
| $v_{\mathrm{nec\_z2}}$ | `v_nec_z2` | rate of necrosis |  | 1/min |  |
| $f_{\mathrm{alive\_z2}}$ | `f_alive_z2` | living fraction of the cells | $1$ | \- |  |
| $\mathrm{Vbile}_{\mathrm{z2}}$ | `Vbile_z2` | bile volume | $0$ | l |  |
| $s_{\mathrm{hyp\_z2}}$ | `s_hyp_z2` | hypoxia |  | \- |  |
| $s_{\mathrm{sig\_z2}}$ | `s_sig_z2` | reperfused signal |  | \- |  |
| $s_{\mathrm{atp\_z2}}$ | `s_atp_z2` | energy deficit |  | \- |  |
| $\mathrm{dmg}_{\mathrm{z2}}$ | `dmg_z2` | injury of the cells | $0$ | \- |  |
| $\mathrm{rep}_{\mathrm{z2}}$ | `rep_z2` | remaining restoration after the ischemia | $1$ | \- |  |
| $\mathrm{M03}_{\mathrm{\_f\_T}}$ | `M03__f_T` | temperature factor of the rates (Arrhenius) | $1$ | \- | ✓ |
| $\mathrm{pH}_{\mathrm{z3}}$ | `pH_z3` | pH (ext) |  | \- |  |
| $v_{\mathrm{nec\_z3}}$ | `v_nec_z3` | rate of necrosis |  | 1/min |  |
| $f_{\mathrm{alive\_z3}}$ | `f_alive_z3` | living fraction of the cells | $1$ | \- |  |
| $\mathrm{Vbile}_{\mathrm{z3}}$ | `Vbile_z3` | bile volume | $0$ | l |  |
| $s_{\mathrm{hyp\_z3}}$ | `s_hyp_z3` | hypoxia |  | \- |  |
| $s_{\mathrm{sig\_z3}}$ | `s_sig_z3` | reperfused signal |  | \- |  |
| $s_{\mathrm{atp\_z3}}$ | `s_atp_z3` | energy deficit |  | \- |  |
| $\mathrm{dmg}_{\mathrm{z3}}$ | `dmg_z3` | injury of the cells | $0$ | \- |  |
| $\mathrm{rep}_{\mathrm{z3}}$ | `rep_z3` | remaining restoration after the ischemia | $1$ | \- |  |
| $\mathrm{M04}_{\mathrm{\_f\_T}}$ | `M04__f_T` | temperature factor of the rates (Arrhenius) | $1$ | \- | ✓ |
| $\mathrm{pH}_{\mathrm{z4}}$ | `pH_z4` | pH (ext) |  | \- |  |
| $v_{\mathrm{nec\_z4}}$ | `v_nec_z4` | rate of necrosis |  | 1/min |  |
| $f_{\mathrm{alive\_z4}}$ | `f_alive_z4` | living fraction of the cells | $1$ | \- |  |
| $\mathrm{Vbile}_{\mathrm{z4}}$ | `Vbile_z4` | bile volume | $0$ | l |  |
| $s_{\mathrm{hyp\_z4}}$ | `s_hyp_z4` | hypoxia |  | \- |  |
| $s_{\mathrm{sig\_z4}}$ | `s_sig_z4` | reperfused signal |  | \- |  |
| $s_{\mathrm{atp\_z4}}$ | `s_atp_z4` | energy deficit |  | \- |  |
| $\mathrm{dmg}_{\mathrm{z4}}$ | `dmg_z4` | injury of the cells | $0$ | \- |  |
| $\mathrm{rep}_{\mathrm{z4}}$ | `rep_z4` | remaining restoration after the ischemia | $1$ | \- |  |
| $\mathrm{M05}_{\mathrm{\_f\_T}}$ | `M05__f_T` | temperature factor of the rates (Arrhenius) | $1$ | \- | ✓ |
| $\mathrm{pH}_{\mathrm{z5}}$ | `pH_z5` | pH (ext) |  | \- |  |
| $v_{\mathrm{nec\_z5}}$ | `v_nec_z5` | rate of necrosis |  | 1/min |  |
| $f_{\mathrm{alive\_z5}}$ | `f_alive_z5` | living fraction of the cells | $1$ | \- |  |
| $\mathrm{Vbile}_{\mathrm{z5}}$ | `Vbile_z5` | bile volume | $0$ | l |  |
| $s_{\mathrm{hyp\_z5}}$ | `s_hyp_z5` | hypoxia |  | \- |  |
| $s_{\mathrm{sig\_z5}}$ | `s_sig_z5` | reperfused signal |  | \- |  |
| $s_{\mathrm{atp\_z5}}$ | `s_atp_z5` | energy deficit |  | \- |  |
| $\mathrm{dmg}_{\mathrm{z5}}$ | `dmg_z5` | injury of the cells | $0$ | \- |  |
| $\mathrm{rep}_{\mathrm{z5}}$ | `rep_z5` | remaining restoration after the ischemia | $1$ | \- |  |
| $\mathrm{M06}_{\mathrm{\_f\_T}}$ | `M06__f_T` | temperature factor of the rates (Arrhenius) | $1$ | \- | ✓ |
| $\mathrm{pH}_{\mathrm{z6}}$ | `pH_z6` | pH (ext) |  | \- |  |
| $v_{\mathrm{nec\_z6}}$ | `v_nec_z6` | rate of necrosis |  | 1/min |  |
| $f_{\mathrm{alive\_z6}}$ | `f_alive_z6` | living fraction of the cells | $1$ | \- |  |
| $\mathrm{Vbile}_{\mathrm{z6}}$ | `Vbile_z6` | bile volume | $0$ | l |  |
| $s_{\mathrm{hyp\_z6}}$ | `s_hyp_z6` | hypoxia |  | \- |  |
| $s_{\mathrm{sig\_z6}}$ | `s_sig_z6` | reperfused signal |  | \- |  |
| $s_{\mathrm{atp\_z6}}$ | `s_atp_z6` | energy deficit |  | \- |  |
| $\mathrm{dmg}_{\mathrm{z6}}$ | `dmg_z6` | injury of the cells | $0$ | \- |  |
| $\mathrm{rep}_{\mathrm{z6}}$ | `rep_z6` | remaining restoration after the ischemia | $1$ | \- |  |
| $\mathrm{M07}_{\mathrm{\_f\_T}}$ | `M07__f_T` | temperature factor of the rates (Arrhenius) | $1$ | \- | ✓ |
| $\mathrm{pH}_{\mathrm{z7}}$ | `pH_z7` | pH (ext) |  | \- |  |
| $v_{\mathrm{nec\_z7}}$ | `v_nec_z7` | rate of necrosis |  | 1/min |  |
| $f_{\mathrm{alive\_z7}}$ | `f_alive_z7` | living fraction of the cells | $1$ | \- |  |
| $\mathrm{Vbile}_{\mathrm{z7}}$ | `Vbile_z7` | bile volume | $0$ | l |  |
| $s_{\mathrm{hyp\_z7}}$ | `s_hyp_z7` | hypoxia |  | \- |  |
| $s_{\mathrm{sig\_z7}}$ | `s_sig_z7` | reperfused signal |  | \- |  |
| $s_{\mathrm{atp\_z7}}$ | `s_atp_z7` | energy deficit |  | \- |  |
| $\mathrm{dmg}_{\mathrm{z7}}$ | `dmg_z7` | injury of the cells | $0$ | \- |  |
| $\mathrm{rep}_{\mathrm{z7}}$ | `rep_z7` | remaining restoration after the ischemia | $1$ | \- |  |
| $\mathrm{M08}_{\mathrm{\_f\_T}}$ | `M08__f_T` | temperature factor of the rates (Arrhenius) | $1$ | \- | ✓ |
| $\mathrm{pH}_{\mathrm{z8}}$ | `pH_z8` | pH (ext) |  | \- |  |
| $v_{\mathrm{nec\_z8}}$ | `v_nec_z8` | rate of necrosis |  | 1/min |  |
| $f_{\mathrm{alive\_z8}}$ | `f_alive_z8` | living fraction of the cells | $1$ | \- |  |
| $\mathrm{Vbile}_{\mathrm{z8}}$ | `Vbile_z8` | bile volume | $0$ | l |  |
| $s_{\mathrm{hyp\_z8}}$ | `s_hyp_z8` | hypoxia |  | \- |  |
| $s_{\mathrm{sig\_z8}}$ | `s_sig_z8` | reperfused signal |  | \- |  |
| $s_{\mathrm{atp\_z8}}$ | `s_atp_z8` | energy deficit |  | \- |  |
| $\mathrm{dmg}_{\mathrm{z8}}$ | `dmg_z8` | injury of the cells | $0$ | \- |  |
| $\mathrm{rep}_{\mathrm{z8}}$ | `rep_z8` | remaining restoration after the ischemia | $1$ | \- |  |
| $\mathrm{M09}_{\mathrm{\_f\_T}}$ | `M09__f_T` | temperature factor of the rates (Arrhenius) | $1$ | \- | ✓ |
| $\mathrm{pH}_{\mathrm{z9}}$ | `pH_z9` | pH (ext) |  | \- |  |
| $v_{\mathrm{nec\_z9}}$ | `v_nec_z9` | rate of necrosis |  | 1/min |  |
| $f_{\mathrm{alive\_z9}}$ | `f_alive_z9` | living fraction of the cells | $1$ | \- |  |
| $\mathrm{Vbile}_{\mathrm{z9}}$ | `Vbile_z9` | bile volume | $0$ | l |  |
| $s_{\mathrm{hyp\_z9}}$ | `s_hyp_z9` | hypoxia |  | \- |  |
| $s_{\mathrm{sig\_z9}}$ | `s_sig_z9` | reperfused signal |  | \- |  |
| $s_{\mathrm{atp\_z9}}$ | `s_atp_z9` | energy deficit |  | \- |  |
| $\mathrm{dmg}_{\mathrm{z9}}$ | `dmg_z9` | injury of the cells | $0$ | \- |  |
| $\mathrm{rep}_{\mathrm{z9}}$ | `rep_z9` | remaining restoration after the ischemia | $1$ | \- |  |
| $\mathrm{M10}_{\mathrm{\_f\_T}}$ | `M10__f_T` | temperature factor of the rates (Arrhenius) | $1$ | \- | ✓ |
| $\mathrm{pH}_{\mathrm{z10}}$ | `pH_z10` | pH (ext) |  | \- |  |
| $v_{\mathrm{nec\_z10}}$ | `v_nec_z10` | rate of necrosis |  | 1/min |  |
| $f_{\mathrm{alive\_z10}}$ | `f_alive_z10` | living fraction of the cells | $1$ | \- |  |
| $\mathrm{Vbile}_{\mathrm{z10}}$ | `Vbile_z10` | bile volume | $0$ | l |  |
| $s_{\mathrm{hyp\_z10}}$ | `s_hyp_z10` | hypoxia |  | \- |  |
| $s_{\mathrm{sig\_z10}}$ | `s_sig_z10` | reperfused signal |  | \- |  |
| $s_{\mathrm{atp\_z10}}$ | `s_atp_z10` | energy deficit |  | \- |  |
| $\mathrm{dmg}_{\mathrm{z10}}$ | `dmg_z10` | injury of the cells | $0$ | \- |  |
| $\mathrm{rep}_{\mathrm{z10}}$ | `rep_z10` | remaining restoration after the ischemia | $1$ | \- |  |
| $\mathrm{M11}_{\mathrm{\_f\_T}}$ | `M11__f_T` | temperature factor of the rates (Arrhenius) | $1$ | \- | ✓ |
| $\mathrm{pH}_{\mathrm{z11}}$ | `pH_z11` | pH (ext) |  | \- |  |
| $v_{\mathrm{nec\_z11}}$ | `v_nec_z11` | rate of necrosis |  | 1/min |  |
| $f_{\mathrm{alive\_z11}}$ | `f_alive_z11` | living fraction of the cells | $1$ | \- |  |
| $\mathrm{Vbile}_{\mathrm{z11}}$ | `Vbile_z11` | bile volume | $0$ | l |  |
| $s_{\mathrm{hyp\_z11}}$ | `s_hyp_z11` | hypoxia |  | \- |  |
| $s_{\mathrm{sig\_z11}}$ | `s_sig_z11` | reperfused signal |  | \- |  |
| $s_{\mathrm{atp\_z11}}$ | `s_atp_z11` | energy deficit |  | \- |  |
| $\mathrm{dmg}_{\mathrm{z11}}$ | `dmg_z11` | injury of the cells | $0$ | \- |  |
| $\mathrm{rep}_{\mathrm{z11}}$ | `rep_z11` | remaining restoration after the ischemia | $1$ | \- |  |
| $\mathrm{M12}_{\mathrm{\_f\_T}}$ | `M12__f_T` | temperature factor of the rates (Arrhenius) | $1$ | \- | ✓ |
| $\mathrm{pH}_{\mathrm{z12}}$ | `pH_z12` | pH (ext) |  | \- |  |
| $v_{\mathrm{nec\_z12}}$ | `v_nec_z12` | rate of necrosis |  | 1/min |  |
| $f_{\mathrm{alive\_z12}}$ | `f_alive_z12` | living fraction of the cells | $1$ | \- |  |
| $\mathrm{Vbile}_{\mathrm{z12}}$ | `Vbile_z12` | bile volume | $0$ | l |  |
| $s_{\mathrm{hyp\_z12}}$ | `s_hyp_z12` | hypoxia |  | \- |  |
| $s_{\mathrm{sig\_z12}}$ | `s_sig_z12` | reperfused signal |  | \- |  |
| $s_{\mathrm{atp\_z12}}$ | `s_atp_z12` | energy deficit |  | \- |  |
| $\mathrm{dmg}_{\mathrm{z12}}$ | `dmg_z12` | injury of the cells | $0$ | \- |  |
| $\mathrm{rep}_{\mathrm{z12}}$ | `rep_z12` | remaining restoration after the ischemia | $1$ | \- |  |
| $\mathrm{M13}_{\mathrm{\_f\_T}}$ | `M13__f_T` | temperature factor of the rates (Arrhenius) | $1$ | \- | ✓ |
| $\mathrm{pH}_{\mathrm{z13}}$ | `pH_z13` | pH (ext) |  | \- |  |
| $v_{\mathrm{nec\_z13}}$ | `v_nec_z13` | rate of necrosis |  | 1/min |  |
| $f_{\mathrm{alive\_z13}}$ | `f_alive_z13` | living fraction of the cells | $1$ | \- |  |
| $\mathrm{Vbile}_{\mathrm{z13}}$ | `Vbile_z13` | bile volume | $0$ | l |  |
| $s_{\mathrm{hyp\_z13}}$ | `s_hyp_z13` | hypoxia |  | \- |  |
| $s_{\mathrm{sig\_z13}}$ | `s_sig_z13` | reperfused signal |  | \- |  |
| $s_{\mathrm{atp\_z13}}$ | `s_atp_z13` | energy deficit |  | \- |  |
| $\mathrm{dmg}_{\mathrm{z13}}$ | `dmg_z13` | injury of the cells | $0$ | \- |  |
| $\mathrm{rep}_{\mathrm{z13}}$ | `rep_z13` | remaining restoration after the ischemia | $1$ | \- |  |
| $\mathrm{M14}_{\mathrm{\_f\_T}}$ | `M14__f_T` | temperature factor of the rates (Arrhenius) | $1$ | \- | ✓ |
| $\mathrm{pH}_{\mathrm{z14}}$ | `pH_z14` | pH (ext) |  | \- |  |
| $v_{\mathrm{nec\_z14}}$ | `v_nec_z14` | rate of necrosis |  | 1/min |  |
| $f_{\mathrm{alive\_z14}}$ | `f_alive_z14` | living fraction of the cells | $1$ | \- |  |
| $\mathrm{Vbile}_{\mathrm{z14}}$ | `Vbile_z14` | bile volume | $0$ | l |  |
| $s_{\mathrm{hyp\_z14}}$ | `s_hyp_z14` | hypoxia |  | \- |  |
| $s_{\mathrm{sig\_z14}}$ | `s_sig_z14` | reperfused signal |  | \- |  |
| $s_{\mathrm{atp\_z14}}$ | `s_atp_z14` | energy deficit |  | \- |  |
| $\mathrm{dmg}_{\mathrm{z14}}$ | `dmg_z14` | injury of the cells | $0$ | \- |  |
| $\mathrm{rep}_{\mathrm{z14}}$ | `rep_z14` | remaining restoration after the ischemia | $1$ | \- |  |
| $\mathrm{M15}_{\mathrm{\_f\_T}}$ | `M15__f_T` | temperature factor of the rates (Arrhenius) | $1$ | \- | ✓ |
| $\mathrm{pH}_{\mathrm{z15}}$ | `pH_z15` | pH (ext) |  | \- |  |
| $v_{\mathrm{nec\_z15}}$ | `v_nec_z15` | rate of necrosis |  | 1/min |  |
| $f_{\mathrm{alive\_z15}}$ | `f_alive_z15` | living fraction of the cells | $1$ | \- |  |
| $\mathrm{Vbile}_{\mathrm{z15}}$ | `Vbile_z15` | bile volume | $0$ | l |  |
| $s_{\mathrm{hyp\_z15}}$ | `s_hyp_z15` | hypoxia |  | \- |  |
| $s_{\mathrm{sig\_z15}}$ | `s_sig_z15` | reperfused signal |  | \- |  |
| $s_{\mathrm{atp\_z15}}$ | `s_atp_z15` | energy deficit |  | \- |  |
| $\mathrm{dmg}_{\mathrm{z15}}$ | `dmg_z15` | injury of the cells | $0$ | \- |  |
| $\mathrm{rep}_{\mathrm{z15}}$ | `rep_z15` | remaining restoration after the ischemia | $1$ | \- |  |
| $\mathrm{M16}_{\mathrm{\_f\_T}}$ | `M16__f_T` | temperature factor of the rates (Arrhenius) | $1$ | \- | ✓ |
| $\mathrm{pH}_{\mathrm{z16}}$ | `pH_z16` | pH (ext) |  | \- |  |
| $v_{\mathrm{nec\_z16}}$ | `v_nec_z16` | rate of necrosis |  | 1/min |  |
| $f_{\mathrm{alive\_z16}}$ | `f_alive_z16` | living fraction of the cells | $1$ | \- |  |
| $\mathrm{Vbile}_{\mathrm{z16}}$ | `Vbile_z16` | bile volume | $0$ | l |  |
| $s_{\mathrm{hyp\_z16}}$ | `s_hyp_z16` | hypoxia |  | \- |  |
| $s_{\mathrm{sig\_z16}}$ | `s_sig_z16` | reperfused signal |  | \- |  |
| $s_{\mathrm{atp\_z16}}$ | `s_atp_z16` | energy deficit |  | \- |  |
| $\mathrm{dmg}_{\mathrm{z16}}$ | `dmg_z16` | injury of the cells | $0$ | \- |  |
| $\mathrm{rep}_{\mathrm{z16}}$ | `rep_z16` | remaining restoration after the ischemia | $1$ | \- |  |
| $\mathrm{M17}_{\mathrm{\_f\_T}}$ | `M17__f_T` | temperature factor of the rates (Arrhenius) | $1$ | \- | ✓ |
| $\mathrm{pH}_{\mathrm{z17}}$ | `pH_z17` | pH (ext) |  | \- |  |
| $v_{\mathrm{nec\_z17}}$ | `v_nec_z17` | rate of necrosis |  | 1/min |  |
| $f_{\mathrm{alive\_z17}}$ | `f_alive_z17` | living fraction of the cells | $1$ | \- |  |
| $\mathrm{Vbile}_{\mathrm{z17}}$ | `Vbile_z17` | bile volume | $0$ | l |  |
| $s_{\mathrm{hyp\_z17}}$ | `s_hyp_z17` | hypoxia |  | \- |  |
| $s_{\mathrm{sig\_z17}}$ | `s_sig_z17` | reperfused signal |  | \- |  |
| $s_{\mathrm{atp\_z17}}$ | `s_atp_z17` | energy deficit |  | \- |  |
| $\mathrm{dmg}_{\mathrm{z17}}$ | `dmg_z17` | injury of the cells | $0$ | \- |  |
| $\mathrm{rep}_{\mathrm{z17}}$ | `rep_z17` | remaining restoration after the ischemia | $1$ | \- |  |
| $\mathrm{M18}_{\mathrm{\_f\_T}}$ | `M18__f_T` | temperature factor of the rates (Arrhenius) | $1$ | \- | ✓ |
| $\mathrm{pH}_{\mathrm{z18}}$ | `pH_z18` | pH (ext) |  | \- |  |
| $v_{\mathrm{nec\_z18}}$ | `v_nec_z18` | rate of necrosis |  | 1/min |  |
| $f_{\mathrm{alive\_z18}}$ | `f_alive_z18` | living fraction of the cells | $1$ | \- |  |
| $\mathrm{Vbile}_{\mathrm{z18}}$ | `Vbile_z18` | bile volume | $0$ | l |  |
| $s_{\mathrm{hyp\_z18}}$ | `s_hyp_z18` | hypoxia |  | \- |  |
| $s_{\mathrm{sig\_z18}}$ | `s_sig_z18` | reperfused signal |  | \- |  |
| $s_{\mathrm{atp\_z18}}$ | `s_atp_z18` | energy deficit |  | \- |  |
| $\mathrm{dmg}_{\mathrm{z18}}$ | `dmg_z18` | injury of the cells | $0$ | \- |  |
| $\mathrm{rep}_{\mathrm{z18}}$ | `rep_z18` | remaining restoration after the ischemia | $1$ | \- |  |
| $\mathrm{M19}_{\mathrm{\_f\_T}}$ | `M19__f_T` | temperature factor of the rates (Arrhenius) | $1$ | \- | ✓ |
| $\mathrm{pH}_{\mathrm{z19}}$ | `pH_z19` | pH (ext) |  | \- |  |
| $v_{\mathrm{nec\_z19}}$ | `v_nec_z19` | rate of necrosis |  | 1/min |  |
| $f_{\mathrm{alive\_z19}}$ | `f_alive_z19` | living fraction of the cells | $1$ | \- |  |
| $\mathrm{Vbile}_{\mathrm{z19}}$ | `Vbile_z19` | bile volume | $0$ | l |  |
| $s_{\mathrm{hyp\_z19}}$ | `s_hyp_z19` | hypoxia |  | \- |  |
| $s_{\mathrm{sig\_z19}}$ | `s_sig_z19` | reperfused signal |  | \- |  |
| $s_{\mathrm{atp\_z19}}$ | `s_atp_z19` | energy deficit |  | \- |  |
| $\mathrm{dmg}_{\mathrm{z19}}$ | `dmg_z19` | injury of the cells | $0$ | \- |  |
| $\mathrm{rep}_{\mathrm{z19}}$ | `rep_z19` | remaining restoration after the ischemia | $1$ | \- |  |
| $\mathrm{M20}_{\mathrm{\_f\_T}}$ | `M20__f_T` | temperature factor of the rates (Arrhenius) | $1$ | \- | ✓ |
| $\mathrm{pH}_{\mathrm{z20}}$ | `pH_z20` | pH (ext) |  | \- |  |
| $v_{\mathrm{nec\_z20}}$ | `v_nec_z20` | rate of necrosis |  | 1/min |  |
| $f_{\mathrm{alive\_z20}}$ | `f_alive_z20` | living fraction of the cells | $1$ | \- |  |
| $\mathrm{Vbile}_{\mathrm{z20}}$ | `Vbile_z20` | bile volume | $0$ | l |  |
| $s_{\mathrm{hyp\_z20}}$ | `s_hyp_z20` | hypoxia |  | \- |  |
| $s_{\mathrm{sig\_z20}}$ | `s_sig_z20` | reperfused signal |  | \- |  |
| $s_{\mathrm{atp\_z20}}$ | `s_atp_z20` | energy deficit |  | \- |  |
| $\mathrm{dmg}_{\mathrm{z20}}$ | `dmg_z20` | injury of the cells | $0$ | \- |  |
| $\mathrm{rep}_{\mathrm{z20}}$ | `rep_z20` | remaining restoration after the ischemia | $1$ | \- |  |

## Initial values and assignment rules

The model starts with these values at $t = 0$.

$$
\begin{aligned}
V_{\mathrm{vas\_z1}} &= \frac{\frac{f_{\mathrm{vas}} \cdot f_{\mathrm{par}} \cdot M_{\mathrm{li}}}{\rho_{\mathrm{li}}}}{20} \\[1ex]
V_{\mathrm{cell\_z1}} &= \frac{\frac{f_{\mathrm{cell}} \cdot f_{\mathrm{par}} \cdot M_{\mathrm{li}}}{\rho_{\mathrm{li}}}}{20} \\[1ex]
V_{\mathrm{vas\_z2}} &= \frac{\frac{f_{\mathrm{vas}} \cdot f_{\mathrm{par}} \cdot M_{\mathrm{li}}}{\rho_{\mathrm{li}}}}{20} \\[1ex]
V_{\mathrm{cell\_z2}} &= \frac{\frac{f_{\mathrm{cell}} \cdot f_{\mathrm{par}} \cdot M_{\mathrm{li}}}{\rho_{\mathrm{li}}}}{20} \\[1ex]
V_{\mathrm{vas\_z3}} &= \frac{\frac{f_{\mathrm{vas}} \cdot f_{\mathrm{par}} \cdot M_{\mathrm{li}}}{\rho_{\mathrm{li}}}}{20} \\[1ex]
V_{\mathrm{cell\_z3}} &= \frac{\frac{f_{\mathrm{cell}} \cdot f_{\mathrm{par}} \cdot M_{\mathrm{li}}}{\rho_{\mathrm{li}}}}{20} \\[1ex]
V_{\mathrm{vas\_z4}} &= \frac{\frac{f_{\mathrm{vas}} \cdot f_{\mathrm{par}} \cdot M_{\mathrm{li}}}{\rho_{\mathrm{li}}}}{20} \\[1ex]
V_{\mathrm{cell\_z4}} &= \frac{\frac{f_{\mathrm{cell}} \cdot f_{\mathrm{par}} \cdot M_{\mathrm{li}}}{\rho_{\mathrm{li}}}}{20} \\[1ex]
V_{\mathrm{vas\_z5}} &= \frac{\frac{f_{\mathrm{vas}} \cdot f_{\mathrm{par}} \cdot M_{\mathrm{li}}}{\rho_{\mathrm{li}}}}{20} \\[1ex]
V_{\mathrm{cell\_z5}} &= \frac{\frac{f_{\mathrm{cell}} \cdot f_{\mathrm{par}} \cdot M_{\mathrm{li}}}{\rho_{\mathrm{li}}}}{20} \\[1ex]
V_{\mathrm{vas\_z6}} &= \frac{\frac{f_{\mathrm{vas}} \cdot f_{\mathrm{par}} \cdot M_{\mathrm{li}}}{\rho_{\mathrm{li}}}}{20} \\[1ex]
V_{\mathrm{cell\_z6}} &= \frac{\frac{f_{\mathrm{cell}} \cdot f_{\mathrm{par}} \cdot M_{\mathrm{li}}}{\rho_{\mathrm{li}}}}{20} \\[1ex]
V_{\mathrm{vas\_z7}} &= \frac{\frac{f_{\mathrm{vas}} \cdot f_{\mathrm{par}} \cdot M_{\mathrm{li}}}{\rho_{\mathrm{li}}}}{20} \\[1ex]
V_{\mathrm{cell\_z7}} &= \frac{\frac{f_{\mathrm{cell}} \cdot f_{\mathrm{par}} \cdot M_{\mathrm{li}}}{\rho_{\mathrm{li}}}}{20} \\[1ex]
V_{\mathrm{vas\_z8}} &= \frac{\frac{f_{\mathrm{vas}} \cdot f_{\mathrm{par}} \cdot M_{\mathrm{li}}}{\rho_{\mathrm{li}}}}{20} \\[1ex]
V_{\mathrm{cell\_z8}} &= \frac{\frac{f_{\mathrm{cell}} \cdot f_{\mathrm{par}} \cdot M_{\mathrm{li}}}{\rho_{\mathrm{li}}}}{20} \\[1ex]
V_{\mathrm{vas\_z9}} &= \frac{\frac{f_{\mathrm{vas}} \cdot f_{\mathrm{par}} \cdot M_{\mathrm{li}}}{\rho_{\mathrm{li}}}}{20} \\[1ex]
V_{\mathrm{cell\_z9}} &= \frac{\frac{f_{\mathrm{cell}} \cdot f_{\mathrm{par}} \cdot M_{\mathrm{li}}}{\rho_{\mathrm{li}}}}{20} \\[1ex]
V_{\mathrm{vas\_z10}} &= \frac{\frac{f_{\mathrm{vas}} \cdot f_{\mathrm{par}} \cdot M_{\mathrm{li}}}{\rho_{\mathrm{li}}}}{20} \\[1ex]
V_{\mathrm{cell\_z10}} &= \frac{\frac{f_{\mathrm{cell}} \cdot f_{\mathrm{par}} \cdot M_{\mathrm{li}}}{\rho_{\mathrm{li}}}}{20} \\[1ex]
V_{\mathrm{vas\_z11}} &= \frac{\frac{f_{\mathrm{vas}} \cdot f_{\mathrm{par}} \cdot M_{\mathrm{li}}}{\rho_{\mathrm{li}}}}{20} \\[1ex]
V_{\mathrm{cell\_z11}} &= \frac{\frac{f_{\mathrm{cell}} \cdot f_{\mathrm{par}} \cdot M_{\mathrm{li}}}{\rho_{\mathrm{li}}}}{20} \\[1ex]
V_{\mathrm{vas\_z12}} &= \frac{\frac{f_{\mathrm{vas}} \cdot f_{\mathrm{par}} \cdot M_{\mathrm{li}}}{\rho_{\mathrm{li}}}}{20} \\[1ex]
V_{\mathrm{cell\_z12}} &= \frac{\frac{f_{\mathrm{cell}} \cdot f_{\mathrm{par}} \cdot M_{\mathrm{li}}}{\rho_{\mathrm{li}}}}{20} \\[1ex]
V_{\mathrm{vas\_z13}} &= \frac{\frac{f_{\mathrm{vas}} \cdot f_{\mathrm{par}} \cdot M_{\mathrm{li}}}{\rho_{\mathrm{li}}}}{20} \\[1ex]
V_{\mathrm{cell\_z13}} &= \frac{\frac{f_{\mathrm{cell}} \cdot f_{\mathrm{par}} \cdot M_{\mathrm{li}}}{\rho_{\mathrm{li}}}}{20} \\[1ex]
V_{\mathrm{vas\_z14}} &= \frac{\frac{f_{\mathrm{vas}} \cdot f_{\mathrm{par}} \cdot M_{\mathrm{li}}}{\rho_{\mathrm{li}}}}{20} \\[1ex]
V_{\mathrm{cell\_z14}} &= \frac{\frac{f_{\mathrm{cell}} \cdot f_{\mathrm{par}} \cdot M_{\mathrm{li}}}{\rho_{\mathrm{li}}}}{20} \\[1ex]
V_{\mathrm{vas\_z15}} &= \frac{\frac{f_{\mathrm{vas}} \cdot f_{\mathrm{par}} \cdot M_{\mathrm{li}}}{\rho_{\mathrm{li}}}}{20} \\[1ex]
V_{\mathrm{cell\_z15}} &= \frac{\frac{f_{\mathrm{cell}} \cdot f_{\mathrm{par}} \cdot M_{\mathrm{li}}}{\rho_{\mathrm{li}}}}{20} \\[1ex]
V_{\mathrm{vas\_z16}} &= \frac{\frac{f_{\mathrm{vas}} \cdot f_{\mathrm{par}} \cdot M_{\mathrm{li}}}{\rho_{\mathrm{li}}}}{20} \\[1ex]
V_{\mathrm{cell\_z16}} &= \frac{\frac{f_{\mathrm{cell}} \cdot f_{\mathrm{par}} \cdot M_{\mathrm{li}}}{\rho_{\mathrm{li}}}}{20} \\[1ex]
V_{\mathrm{vas\_z17}} &= \frac{\frac{f_{\mathrm{vas}} \cdot f_{\mathrm{par}} \cdot M_{\mathrm{li}}}{\rho_{\mathrm{li}}}}{20} \\[1ex]
V_{\mathrm{cell\_z17}} &= \frac{\frac{f_{\mathrm{cell}} \cdot f_{\mathrm{par}} \cdot M_{\mathrm{li}}}{\rho_{\mathrm{li}}}}{20} \\[1ex]
V_{\mathrm{vas\_z18}} &= \frac{\frac{f_{\mathrm{vas}} \cdot f_{\mathrm{par}} \cdot M_{\mathrm{li}}}{\rho_{\mathrm{li}}}}{20} \\[1ex]
V_{\mathrm{cell\_z18}} &= \frac{\frac{f_{\mathrm{cell}} \cdot f_{\mathrm{par}} \cdot M_{\mathrm{li}}}{\rho_{\mathrm{li}}}}{20} \\[1ex]
V_{\mathrm{vas\_z19}} &= \frac{\frac{f_{\mathrm{vas}} \cdot f_{\mathrm{par}} \cdot M_{\mathrm{li}}}{\rho_{\mathrm{li}}}}{20} \\[1ex]
V_{\mathrm{cell\_z19}} &= \frac{\frac{f_{\mathrm{cell}} \cdot f_{\mathrm{par}} \cdot M_{\mathrm{li}}}{\rho_{\mathrm{li}}}}{20} \\[1ex]
V_{\mathrm{vas\_z20}} &= \frac{\frac{f_{\mathrm{vas}} \cdot f_{\mathrm{par}} \cdot M_{\mathrm{li}}}{\rho_{\mathrm{li}}}}{20} \\[1ex]
V_{\mathrm{cell\_z20}} &= \frac{\frac{f_{\mathrm{cell}} \cdot f_{\mathrm{par}} \cdot M_{\mathrm{li}}}{\rho_{\mathrm{li}}}}{20} \\[1ex]
\mathrm{glc}_{\mathrm{res}} &= \mathrm{glc}_{\mathrm{fresh}} \\[1ex]
\mathrm{lac}_{\mathrm{res}} &= \mathrm{lac}_{\mathrm{fresh}} \\[1ex]
\mathrm{hco3}_{\mathrm{res}} &= \mathrm{hco3}_{\mathrm{fresh}} \\[1ex]
k_{\mathrm{res}} &= k_{\mathrm{fresh}} \\[1ex]
\mathrm{alt}_{\mathrm{res}} &= \mathrm{alt}_{\mathrm{fresh}} \\[1ex]
\mathrm{ast}_{\mathrm{res}} &= \mathrm{ast}_{\mathrm{fresh}} \\[1ex]
\mathrm{ldh}_{\mathrm{res}} &= \mathrm{ldh}_{\mathrm{fresh}} \\[1ex]
\mathrm{damp}_{\mathrm{res}} &= \mathrm{damp}_{\mathrm{fresh}} \\[1ex]
\mathrm{hbo2}_{\mathrm{res}} &= \frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathrm{pO2}_{\mathrm{target}}^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathrm{pO2}_{\mathrm{target}}^{\mathrm{HB}_{\mathrm{n}}}} \\[1ex]
\mathrm{tca}_{\mathrm{res}} &= \mathrm{tca}_{\mathrm{fresh}} \\[1ex]
\mathrm{glc}_{\mathrm{in}} &= \mathrm{glc}_{\mathrm{fresh}} \\[1ex]
\mathrm{lac}_{\mathrm{in}} &= \mathrm{lac}_{\mathrm{fresh}} \\[1ex]
\mathrm{hco3}_{\mathrm{in}} &= \mathrm{hco3}_{\mathrm{fresh}} \\[1ex]
k_{\mathrm{in}} &= k_{\mathrm{fresh}} \\[1ex]
\mathrm{alt}_{\mathrm{in}} &= \mathrm{alt}_{\mathrm{fresh}} \\[1ex]
\mathrm{ast}_{\mathrm{in}} &= \mathrm{ast}_{\mathrm{fresh}} \\[1ex]
\mathrm{ldh}_{\mathrm{in}} &= \mathrm{ldh}_{\mathrm{fresh}} \\[1ex]
\mathrm{damp}_{\mathrm{in}} &= \mathrm{damp}_{\mathrm{fresh}} \\[1ex]
\mathrm{hbo2}_{\mathrm{in}} &= \frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathrm{pO2}_{\mathrm{target}}^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathrm{pO2}_{\mathrm{target}}^{\mathrm{HB}_{\mathrm{n}}}} \\[1ex]
\mathrm{tca}_{\mathrm{in}} &= \mathrm{tca}_{\mathrm{fresh}} \\[1ex]
\mathrm{glc}_{\mathrm{out}} &= \mathrm{glc}_{\mathrm{fresh}} \\[1ex]
\mathrm{lac}_{\mathrm{out}} &= \mathrm{lac}_{\mathrm{fresh}} \\[1ex]
\mathrm{hco3}_{\mathrm{out}} &= \mathrm{hco3}_{\mathrm{fresh}} \\[1ex]
k_{\mathrm{out}} &= k_{\mathrm{fresh}} \\[1ex]
\mathrm{alt}_{\mathrm{out}} &= \mathrm{alt}_{\mathrm{fresh}} \\[1ex]
\mathrm{ast}_{\mathrm{out}} &= \mathrm{ast}_{\mathrm{fresh}} \\[1ex]
\mathrm{ldh}_{\mathrm{out}} &= \mathrm{ldh}_{\mathrm{fresh}} \\[1ex]
\mathrm{damp}_{\mathrm{out}} &= \mathrm{damp}_{\mathrm{fresh}} \\[1ex]
\mathrm{hbo2}_{\mathrm{out}} &= \frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathrm{pO2}_{\mathrm{target}}^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathrm{pO2}_{\mathrm{target}}^{\mathrm{HB}_{\mathrm{n}}}} \\[1ex]
\mathrm{tca}_{\mathrm{out}} &= \mathrm{tca}_{\mathrm{fresh}} \\[1ex]
\mathrm{glc}_{\mathrm{vas\_z1}} &= \mathrm{glc}_{\mathrm{fresh}} \\[1ex]
\mathrm{glc}_{\mathrm{vas\_z2}} &= \mathrm{glc}_{\mathrm{fresh}} \\[1ex]
\mathrm{glc}_{\mathrm{vas\_z3}} &= \mathrm{glc}_{\mathrm{fresh}} \\[1ex]
\mathrm{glc}_{\mathrm{vas\_z4}} &= \mathrm{glc}_{\mathrm{fresh}} \\[1ex]
\mathrm{glc}_{\mathrm{vas\_z5}} &= \mathrm{glc}_{\mathrm{fresh}} \\[1ex]
\mathrm{glc}_{\mathrm{vas\_z6}} &= \mathrm{glc}_{\mathrm{fresh}} \\[1ex]
\mathrm{glc}_{\mathrm{vas\_z7}} &= \mathrm{glc}_{\mathrm{fresh}} \\[1ex]
\mathrm{glc}_{\mathrm{vas\_z8}} &= \mathrm{glc}_{\mathrm{fresh}} \\[1ex]
\mathrm{glc}_{\mathrm{vas\_z9}} &= \mathrm{glc}_{\mathrm{fresh}} \\[1ex]
\mathrm{glc}_{\mathrm{vas\_z10}} &= \mathrm{glc}_{\mathrm{fresh}} \\[1ex]
\mathrm{glc}_{\mathrm{vas\_z11}} &= \mathrm{glc}_{\mathrm{fresh}} \\[1ex]
\mathrm{glc}_{\mathrm{vas\_z12}} &= \mathrm{glc}_{\mathrm{fresh}} \\[1ex]
\mathrm{glc}_{\mathrm{vas\_z13}} &= \mathrm{glc}_{\mathrm{fresh}} \\[1ex]
\mathrm{glc}_{\mathrm{vas\_z14}} &= \mathrm{glc}_{\mathrm{fresh}} \\[1ex]
\mathrm{glc}_{\mathrm{vas\_z15}} &= \mathrm{glc}_{\mathrm{fresh}} \\[1ex]
\mathrm{glc}_{\mathrm{vas\_z16}} &= \mathrm{glc}_{\mathrm{fresh}} \\[1ex]
\mathrm{glc}_{\mathrm{vas\_z17}} &= \mathrm{glc}_{\mathrm{fresh}} \\[1ex]
\mathrm{glc}_{\mathrm{vas\_z18}} &= \mathrm{glc}_{\mathrm{fresh}} \\[1ex]
\mathrm{glc}_{\mathrm{vas\_z19}} &= \mathrm{glc}_{\mathrm{fresh}} \\[1ex]
\mathrm{glc}_{\mathrm{vas\_z20}} &= \mathrm{glc}_{\mathrm{fresh}} \\[1ex]
\mathrm{lac}_{\mathrm{vas\_z1}} &= \mathrm{lac}_{\mathrm{fresh}} \\[1ex]
\mathrm{lac}_{\mathrm{vas\_z2}} &= \mathrm{lac}_{\mathrm{fresh}} \\[1ex]
\mathrm{lac}_{\mathrm{vas\_z3}} &= \mathrm{lac}_{\mathrm{fresh}} \\[1ex]
\mathrm{lac}_{\mathrm{vas\_z4}} &= \mathrm{lac}_{\mathrm{fresh}} \\[1ex]
\mathrm{lac}_{\mathrm{vas\_z5}} &= \mathrm{lac}_{\mathrm{fresh}} \\[1ex]
\mathrm{lac}_{\mathrm{vas\_z6}} &= \mathrm{lac}_{\mathrm{fresh}} \\[1ex]
\mathrm{lac}_{\mathrm{vas\_z7}} &= \mathrm{lac}_{\mathrm{fresh}} \\[1ex]
\mathrm{lac}_{\mathrm{vas\_z8}} &= \mathrm{lac}_{\mathrm{fresh}} \\[1ex]
\mathrm{lac}_{\mathrm{vas\_z9}} &= \mathrm{lac}_{\mathrm{fresh}} \\[1ex]
\mathrm{lac}_{\mathrm{vas\_z10}} &= \mathrm{lac}_{\mathrm{fresh}} \\[1ex]
\mathrm{lac}_{\mathrm{vas\_z11}} &= \mathrm{lac}_{\mathrm{fresh}} \\[1ex]
\mathrm{lac}_{\mathrm{vas\_z12}} &= \mathrm{lac}_{\mathrm{fresh}} \\[1ex]
\mathrm{lac}_{\mathrm{vas\_z13}} &= \mathrm{lac}_{\mathrm{fresh}} \\[1ex]
\mathrm{lac}_{\mathrm{vas\_z14}} &= \mathrm{lac}_{\mathrm{fresh}} \\[1ex]
\mathrm{lac}_{\mathrm{vas\_z15}} &= \mathrm{lac}_{\mathrm{fresh}} \\[1ex]
\mathrm{lac}_{\mathrm{vas\_z16}} &= \mathrm{lac}_{\mathrm{fresh}} \\[1ex]
\mathrm{lac}_{\mathrm{vas\_z17}} &= \mathrm{lac}_{\mathrm{fresh}} \\[1ex]
\mathrm{lac}_{\mathrm{vas\_z18}} &= \mathrm{lac}_{\mathrm{fresh}} \\[1ex]
\mathrm{lac}_{\mathrm{vas\_z19}} &= \mathrm{lac}_{\mathrm{fresh}} \\[1ex]
\mathrm{lac}_{\mathrm{vas\_z20}} &= \mathrm{lac}_{\mathrm{fresh}} \\[1ex]
\mathrm{hco3}_{\mathrm{vas\_z1}} &= \mathrm{hco3}_{\mathrm{fresh}} \\[1ex]
\mathrm{hco3}_{\mathrm{vas\_z2}} &= \mathrm{hco3}_{\mathrm{fresh}} \\[1ex]
\mathrm{hco3}_{\mathrm{vas\_z3}} &= \mathrm{hco3}_{\mathrm{fresh}} \\[1ex]
\mathrm{hco3}_{\mathrm{vas\_z4}} &= \mathrm{hco3}_{\mathrm{fresh}} \\[1ex]
\mathrm{hco3}_{\mathrm{vas\_z5}} &= \mathrm{hco3}_{\mathrm{fresh}} \\[1ex]
\mathrm{hco3}_{\mathrm{vas\_z6}} &= \mathrm{hco3}_{\mathrm{fresh}} \\[1ex]
\mathrm{hco3}_{\mathrm{vas\_z7}} &= \mathrm{hco3}_{\mathrm{fresh}} \\[1ex]
\mathrm{hco3}_{\mathrm{vas\_z8}} &= \mathrm{hco3}_{\mathrm{fresh}} \\[1ex]
\mathrm{hco3}_{\mathrm{vas\_z9}} &= \mathrm{hco3}_{\mathrm{fresh}} \\[1ex]
\mathrm{hco3}_{\mathrm{vas\_z10}} &= \mathrm{hco3}_{\mathrm{fresh}} \\[1ex]
\mathrm{hco3}_{\mathrm{vas\_z11}} &= \mathrm{hco3}_{\mathrm{fresh}} \\[1ex]
\mathrm{hco3}_{\mathrm{vas\_z12}} &= \mathrm{hco3}_{\mathrm{fresh}} \\[1ex]
\mathrm{hco3}_{\mathrm{vas\_z13}} &= \mathrm{hco3}_{\mathrm{fresh}} \\[1ex]
\mathrm{hco3}_{\mathrm{vas\_z14}} &= \mathrm{hco3}_{\mathrm{fresh}} \\[1ex]
\mathrm{hco3}_{\mathrm{vas\_z15}} &= \mathrm{hco3}_{\mathrm{fresh}} \\[1ex]
\mathrm{hco3}_{\mathrm{vas\_z16}} &= \mathrm{hco3}_{\mathrm{fresh}} \\[1ex]
\mathrm{hco3}_{\mathrm{vas\_z17}} &= \mathrm{hco3}_{\mathrm{fresh}} \\[1ex]
\mathrm{hco3}_{\mathrm{vas\_z18}} &= \mathrm{hco3}_{\mathrm{fresh}} \\[1ex]
\mathrm{hco3}_{\mathrm{vas\_z19}} &= \mathrm{hco3}_{\mathrm{fresh}} \\[1ex]
\mathrm{hco3}_{\mathrm{vas\_z20}} &= \mathrm{hco3}_{\mathrm{fresh}} \\[1ex]
k_{\mathrm{vas\_z1}} &= k_{\mathrm{fresh}} \\[1ex]
k_{\mathrm{vas\_z2}} &= k_{\mathrm{fresh}} \\[1ex]
k_{\mathrm{vas\_z3}} &= k_{\mathrm{fresh}} \\[1ex]
k_{\mathrm{vas\_z4}} &= k_{\mathrm{fresh}} \\[1ex]
k_{\mathrm{vas\_z5}} &= k_{\mathrm{fresh}} \\[1ex]
k_{\mathrm{vas\_z6}} &= k_{\mathrm{fresh}} \\[1ex]
k_{\mathrm{vas\_z7}} &= k_{\mathrm{fresh}} \\[1ex]
k_{\mathrm{vas\_z8}} &= k_{\mathrm{fresh}} \\[1ex]
k_{\mathrm{vas\_z9}} &= k_{\mathrm{fresh}} \\[1ex]
k_{\mathrm{vas\_z10}} &= k_{\mathrm{fresh}} \\[1ex]
k_{\mathrm{vas\_z11}} &= k_{\mathrm{fresh}} \\[1ex]
k_{\mathrm{vas\_z12}} &= k_{\mathrm{fresh}} \\[1ex]
k_{\mathrm{vas\_z13}} &= k_{\mathrm{fresh}} \\[1ex]
k_{\mathrm{vas\_z14}} &= k_{\mathrm{fresh}} \\[1ex]
k_{\mathrm{vas\_z15}} &= k_{\mathrm{fresh}} \\[1ex]
k_{\mathrm{vas\_z16}} &= k_{\mathrm{fresh}} \\[1ex]
k_{\mathrm{vas\_z17}} &= k_{\mathrm{fresh}} \\[1ex]
k_{\mathrm{vas\_z18}} &= k_{\mathrm{fresh}} \\[1ex]
k_{\mathrm{vas\_z19}} &= k_{\mathrm{fresh}} \\[1ex]
k_{\mathrm{vas\_z20}} &= k_{\mathrm{fresh}} \\[1ex]
\mathrm{alt}_{\mathrm{vas\_z1}} &= \mathrm{alt}_{\mathrm{fresh}} \\[1ex]
\mathrm{alt}_{\mathrm{vas\_z2}} &= \mathrm{alt}_{\mathrm{fresh}} \\[1ex]
\mathrm{alt}_{\mathrm{vas\_z3}} &= \mathrm{alt}_{\mathrm{fresh}} \\[1ex]
\mathrm{alt}_{\mathrm{vas\_z4}} &= \mathrm{alt}_{\mathrm{fresh}} \\[1ex]
\mathrm{alt}_{\mathrm{vas\_z5}} &= \mathrm{alt}_{\mathrm{fresh}} \\[1ex]
\mathrm{alt}_{\mathrm{vas\_z6}} &= \mathrm{alt}_{\mathrm{fresh}} \\[1ex]
\mathrm{alt}_{\mathrm{vas\_z7}} &= \mathrm{alt}_{\mathrm{fresh}} \\[1ex]
\mathrm{alt}_{\mathrm{vas\_z8}} &= \mathrm{alt}_{\mathrm{fresh}} \\[1ex]
\mathrm{alt}_{\mathrm{vas\_z9}} &= \mathrm{alt}_{\mathrm{fresh}} \\[1ex]
\mathrm{alt}_{\mathrm{vas\_z10}} &= \mathrm{alt}_{\mathrm{fresh}} \\[1ex]
\mathrm{alt}_{\mathrm{vas\_z11}} &= \mathrm{alt}_{\mathrm{fresh}} \\[1ex]
\mathrm{alt}_{\mathrm{vas\_z12}} &= \mathrm{alt}_{\mathrm{fresh}} \\[1ex]
\mathrm{alt}_{\mathrm{vas\_z13}} &= \mathrm{alt}_{\mathrm{fresh}} \\[1ex]
\mathrm{alt}_{\mathrm{vas\_z14}} &= \mathrm{alt}_{\mathrm{fresh}} \\[1ex]
\mathrm{alt}_{\mathrm{vas\_z15}} &= \mathrm{alt}_{\mathrm{fresh}} \\[1ex]
\mathrm{alt}_{\mathrm{vas\_z16}} &= \mathrm{alt}_{\mathrm{fresh}} \\[1ex]
\mathrm{alt}_{\mathrm{vas\_z17}} &= \mathrm{alt}_{\mathrm{fresh}} \\[1ex]
\mathrm{alt}_{\mathrm{vas\_z18}} &= \mathrm{alt}_{\mathrm{fresh}} \\[1ex]
\mathrm{alt}_{\mathrm{vas\_z19}} &= \mathrm{alt}_{\mathrm{fresh}} \\[1ex]
\mathrm{alt}_{\mathrm{vas\_z20}} &= \mathrm{alt}_{\mathrm{fresh}} \\[1ex]
\mathrm{ast}_{\mathrm{vas\_z1}} &= \mathrm{ast}_{\mathrm{fresh}} \\[1ex]
\mathrm{ast}_{\mathrm{vas\_z2}} &= \mathrm{ast}_{\mathrm{fresh}} \\[1ex]
\mathrm{ast}_{\mathrm{vas\_z3}} &= \mathrm{ast}_{\mathrm{fresh}} \\[1ex]
\mathrm{ast}_{\mathrm{vas\_z4}} &= \mathrm{ast}_{\mathrm{fresh}} \\[1ex]
\mathrm{ast}_{\mathrm{vas\_z5}} &= \mathrm{ast}_{\mathrm{fresh}} \\[1ex]
\mathrm{ast}_{\mathrm{vas\_z6}} &= \mathrm{ast}_{\mathrm{fresh}} \\[1ex]
\mathrm{ast}_{\mathrm{vas\_z7}} &= \mathrm{ast}_{\mathrm{fresh}} \\[1ex]
\mathrm{ast}_{\mathrm{vas\_z8}} &= \mathrm{ast}_{\mathrm{fresh}} \\[1ex]
\mathrm{ast}_{\mathrm{vas\_z9}} &= \mathrm{ast}_{\mathrm{fresh}} \\[1ex]
\mathrm{ast}_{\mathrm{vas\_z10}} &= \mathrm{ast}_{\mathrm{fresh}} \\[1ex]
\mathrm{ast}_{\mathrm{vas\_z11}} &= \mathrm{ast}_{\mathrm{fresh}} \\[1ex]
\mathrm{ast}_{\mathrm{vas\_z12}} &= \mathrm{ast}_{\mathrm{fresh}} \\[1ex]
\mathrm{ast}_{\mathrm{vas\_z13}} &= \mathrm{ast}_{\mathrm{fresh}} \\[1ex]
\mathrm{ast}_{\mathrm{vas\_z14}} &= \mathrm{ast}_{\mathrm{fresh}} \\[1ex]
\mathrm{ast}_{\mathrm{vas\_z15}} &= \mathrm{ast}_{\mathrm{fresh}} \\[1ex]
\mathrm{ast}_{\mathrm{vas\_z16}} &= \mathrm{ast}_{\mathrm{fresh}} \\[1ex]
\mathrm{ast}_{\mathrm{vas\_z17}} &= \mathrm{ast}_{\mathrm{fresh}} \\[1ex]
\mathrm{ast}_{\mathrm{vas\_z18}} &= \mathrm{ast}_{\mathrm{fresh}} \\[1ex]
\mathrm{ast}_{\mathrm{vas\_z19}} &= \mathrm{ast}_{\mathrm{fresh}} \\[1ex]
\mathrm{ast}_{\mathrm{vas\_z20}} &= \mathrm{ast}_{\mathrm{fresh}} \\[1ex]
\mathrm{ldh}_{\mathrm{vas\_z1}} &= \mathrm{ldh}_{\mathrm{fresh}} \\[1ex]
\mathrm{ldh}_{\mathrm{vas\_z2}} &= \mathrm{ldh}_{\mathrm{fresh}} \\[1ex]
\mathrm{ldh}_{\mathrm{vas\_z3}} &= \mathrm{ldh}_{\mathrm{fresh}} \\[1ex]
\mathrm{ldh}_{\mathrm{vas\_z4}} &= \mathrm{ldh}_{\mathrm{fresh}} \\[1ex]
\mathrm{ldh}_{\mathrm{vas\_z5}} &= \mathrm{ldh}_{\mathrm{fresh}} \\[1ex]
\mathrm{ldh}_{\mathrm{vas\_z6}} &= \mathrm{ldh}_{\mathrm{fresh}} \\[1ex]
\mathrm{ldh}_{\mathrm{vas\_z7}} &= \mathrm{ldh}_{\mathrm{fresh}} \\[1ex]
\mathrm{ldh}_{\mathrm{vas\_z8}} &= \mathrm{ldh}_{\mathrm{fresh}} \\[1ex]
\mathrm{ldh}_{\mathrm{vas\_z9}} &= \mathrm{ldh}_{\mathrm{fresh}} \\[1ex]
\mathrm{ldh}_{\mathrm{vas\_z10}} &= \mathrm{ldh}_{\mathrm{fresh}} \\[1ex]
\mathrm{ldh}_{\mathrm{vas\_z11}} &= \mathrm{ldh}_{\mathrm{fresh}} \\[1ex]
\mathrm{ldh}_{\mathrm{vas\_z12}} &= \mathrm{ldh}_{\mathrm{fresh}} \\[1ex]
\mathrm{ldh}_{\mathrm{vas\_z13}} &= \mathrm{ldh}_{\mathrm{fresh}} \\[1ex]
\mathrm{ldh}_{\mathrm{vas\_z14}} &= \mathrm{ldh}_{\mathrm{fresh}} \\[1ex]
\mathrm{ldh}_{\mathrm{vas\_z15}} &= \mathrm{ldh}_{\mathrm{fresh}} \\[1ex]
\mathrm{ldh}_{\mathrm{vas\_z16}} &= \mathrm{ldh}_{\mathrm{fresh}} \\[1ex]
\mathrm{ldh}_{\mathrm{vas\_z17}} &= \mathrm{ldh}_{\mathrm{fresh}} \\[1ex]
\mathrm{ldh}_{\mathrm{vas\_z18}} &= \mathrm{ldh}_{\mathrm{fresh}} \\[1ex]
\mathrm{ldh}_{\mathrm{vas\_z19}} &= \mathrm{ldh}_{\mathrm{fresh}} \\[1ex]
\mathrm{ldh}_{\mathrm{vas\_z20}} &= \mathrm{ldh}_{\mathrm{fresh}} \\[1ex]
\mathrm{damp}_{\mathrm{vas\_z1}} &= \mathrm{damp}_{\mathrm{fresh}} \\[1ex]
\mathrm{damp}_{\mathrm{vas\_z2}} &= \mathrm{damp}_{\mathrm{fresh}} \\[1ex]
\mathrm{damp}_{\mathrm{vas\_z3}} &= \mathrm{damp}_{\mathrm{fresh}} \\[1ex]
\mathrm{damp}_{\mathrm{vas\_z4}} &= \mathrm{damp}_{\mathrm{fresh}} \\[1ex]
\mathrm{damp}_{\mathrm{vas\_z5}} &= \mathrm{damp}_{\mathrm{fresh}} \\[1ex]
\mathrm{damp}_{\mathrm{vas\_z6}} &= \mathrm{damp}_{\mathrm{fresh}} \\[1ex]
\mathrm{damp}_{\mathrm{vas\_z7}} &= \mathrm{damp}_{\mathrm{fresh}} \\[1ex]
\mathrm{damp}_{\mathrm{vas\_z8}} &= \mathrm{damp}_{\mathrm{fresh}} \\[1ex]
\mathrm{damp}_{\mathrm{vas\_z9}} &= \mathrm{damp}_{\mathrm{fresh}} \\[1ex]
\mathrm{damp}_{\mathrm{vas\_z10}} &= \mathrm{damp}_{\mathrm{fresh}} \\[1ex]
\mathrm{damp}_{\mathrm{vas\_z11}} &= \mathrm{damp}_{\mathrm{fresh}} \\[1ex]
\mathrm{damp}_{\mathrm{vas\_z12}} &= \mathrm{damp}_{\mathrm{fresh}} \\[1ex]
\mathrm{damp}_{\mathrm{vas\_z13}} &= \mathrm{damp}_{\mathrm{fresh}} \\[1ex]
\mathrm{damp}_{\mathrm{vas\_z14}} &= \mathrm{damp}_{\mathrm{fresh}} \\[1ex]
\mathrm{damp}_{\mathrm{vas\_z15}} &= \mathrm{damp}_{\mathrm{fresh}} \\[1ex]
\mathrm{damp}_{\mathrm{vas\_z16}} &= \mathrm{damp}_{\mathrm{fresh}} \\[1ex]
\mathrm{damp}_{\mathrm{vas\_z17}} &= \mathrm{damp}_{\mathrm{fresh}} \\[1ex]
\mathrm{damp}_{\mathrm{vas\_z18}} &= \mathrm{damp}_{\mathrm{fresh}} \\[1ex]
\mathrm{damp}_{\mathrm{vas\_z19}} &= \mathrm{damp}_{\mathrm{fresh}} \\[1ex]
\mathrm{damp}_{\mathrm{vas\_z20}} &= \mathrm{damp}_{\mathrm{fresh}} \\[1ex]
\mathrm{hbo2}_{\mathrm{vas\_z1}} &= \frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathrm{pO2}_{\mathrm{target}}^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathrm{pO2}_{\mathrm{target}}^{\mathrm{HB}_{\mathrm{n}}}} \\[1ex]
\mathrm{hbo2}_{\mathrm{vas\_z2}} &= \frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathrm{pO2}_{\mathrm{target}}^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathrm{pO2}_{\mathrm{target}}^{\mathrm{HB}_{\mathrm{n}}}} \\[1ex]
\mathrm{hbo2}_{\mathrm{vas\_z3}} &= \frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathrm{pO2}_{\mathrm{target}}^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathrm{pO2}_{\mathrm{target}}^{\mathrm{HB}_{\mathrm{n}}}} \\[1ex]
\mathrm{hbo2}_{\mathrm{vas\_z4}} &= \frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathrm{pO2}_{\mathrm{target}}^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathrm{pO2}_{\mathrm{target}}^{\mathrm{HB}_{\mathrm{n}}}} \\[1ex]
\mathrm{hbo2}_{\mathrm{vas\_z5}} &= \frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathrm{pO2}_{\mathrm{target}}^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathrm{pO2}_{\mathrm{target}}^{\mathrm{HB}_{\mathrm{n}}}} \\[1ex]
\mathrm{hbo2}_{\mathrm{vas\_z6}} &= \frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathrm{pO2}_{\mathrm{target}}^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathrm{pO2}_{\mathrm{target}}^{\mathrm{HB}_{\mathrm{n}}}} \\[1ex]
\mathrm{hbo2}_{\mathrm{vas\_z7}} &= \frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathrm{pO2}_{\mathrm{target}}^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathrm{pO2}_{\mathrm{target}}^{\mathrm{HB}_{\mathrm{n}}}} \\[1ex]
\mathrm{hbo2}_{\mathrm{vas\_z8}} &= \frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathrm{pO2}_{\mathrm{target}}^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathrm{pO2}_{\mathrm{target}}^{\mathrm{HB}_{\mathrm{n}}}} \\[1ex]
\mathrm{hbo2}_{\mathrm{vas\_z9}} &= \frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathrm{pO2}_{\mathrm{target}}^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathrm{pO2}_{\mathrm{target}}^{\mathrm{HB}_{\mathrm{n}}}} \\[1ex]
\mathrm{hbo2}_{\mathrm{vas\_z10}} &= \frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathrm{pO2}_{\mathrm{target}}^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathrm{pO2}_{\mathrm{target}}^{\mathrm{HB}_{\mathrm{n}}}} \\[1ex]
\mathrm{hbo2}_{\mathrm{vas\_z11}} &= \frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathrm{pO2}_{\mathrm{target}}^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathrm{pO2}_{\mathrm{target}}^{\mathrm{HB}_{\mathrm{n}}}} \\[1ex]
\mathrm{hbo2}_{\mathrm{vas\_z12}} &= \frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathrm{pO2}_{\mathrm{target}}^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathrm{pO2}_{\mathrm{target}}^{\mathrm{HB}_{\mathrm{n}}}} \\[1ex]
\mathrm{hbo2}_{\mathrm{vas\_z13}} &= \frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathrm{pO2}_{\mathrm{target}}^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathrm{pO2}_{\mathrm{target}}^{\mathrm{HB}_{\mathrm{n}}}} \\[1ex]
\mathrm{hbo2}_{\mathrm{vas\_z14}} &= \frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathrm{pO2}_{\mathrm{target}}^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathrm{pO2}_{\mathrm{target}}^{\mathrm{HB}_{\mathrm{n}}}} \\[1ex]
\mathrm{hbo2}_{\mathrm{vas\_z15}} &= \frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathrm{pO2}_{\mathrm{target}}^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathrm{pO2}_{\mathrm{target}}^{\mathrm{HB}_{\mathrm{n}}}} \\[1ex]
\mathrm{hbo2}_{\mathrm{vas\_z16}} &= \frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathrm{pO2}_{\mathrm{target}}^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathrm{pO2}_{\mathrm{target}}^{\mathrm{HB}_{\mathrm{n}}}} \\[1ex]
\mathrm{hbo2}_{\mathrm{vas\_z17}} &= \frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathrm{pO2}_{\mathrm{target}}^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathrm{pO2}_{\mathrm{target}}^{\mathrm{HB}_{\mathrm{n}}}} \\[1ex]
\mathrm{hbo2}_{\mathrm{vas\_z18}} &= \frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathrm{pO2}_{\mathrm{target}}^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathrm{pO2}_{\mathrm{target}}^{\mathrm{HB}_{\mathrm{n}}}} \\[1ex]
\mathrm{hbo2}_{\mathrm{vas\_z19}} &= \frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathrm{pO2}_{\mathrm{target}}^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathrm{pO2}_{\mathrm{target}}^{\mathrm{HB}_{\mathrm{n}}}} \\[1ex]
\mathrm{hbo2}_{\mathrm{vas\_z20}} &= \frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathrm{pO2}_{\mathrm{target}}^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathrm{pO2}_{\mathrm{target}}^{\mathrm{HB}_{\mathrm{n}}}} \\[1ex]
\mathrm{tca}_{\mathrm{vas\_z1}} &= \mathrm{tca}_{\mathrm{fresh}} \\[1ex]
\mathrm{tca}_{\mathrm{vas\_z2}} &= \mathrm{tca}_{\mathrm{fresh}} \\[1ex]
\mathrm{tca}_{\mathrm{vas\_z3}} &= \mathrm{tca}_{\mathrm{fresh}} \\[1ex]
\mathrm{tca}_{\mathrm{vas\_z4}} &= \mathrm{tca}_{\mathrm{fresh}} \\[1ex]
\mathrm{tca}_{\mathrm{vas\_z5}} &= \mathrm{tca}_{\mathrm{fresh}} \\[1ex]
\mathrm{tca}_{\mathrm{vas\_z6}} &= \mathrm{tca}_{\mathrm{fresh}} \\[1ex]
\mathrm{tca}_{\mathrm{vas\_z7}} &= \mathrm{tca}_{\mathrm{fresh}} \\[1ex]
\mathrm{tca}_{\mathrm{vas\_z8}} &= \mathrm{tca}_{\mathrm{fresh}} \\[1ex]
\mathrm{tca}_{\mathrm{vas\_z9}} &= \mathrm{tca}_{\mathrm{fresh}} \\[1ex]
\mathrm{tca}_{\mathrm{vas\_z10}} &= \mathrm{tca}_{\mathrm{fresh}} \\[1ex]
\mathrm{tca}_{\mathrm{vas\_z11}} &= \mathrm{tca}_{\mathrm{fresh}} \\[1ex]
\mathrm{tca}_{\mathrm{vas\_z12}} &= \mathrm{tca}_{\mathrm{fresh}} \\[1ex]
\mathrm{tca}_{\mathrm{vas\_z13}} &= \mathrm{tca}_{\mathrm{fresh}} \\[1ex]
\mathrm{tca}_{\mathrm{vas\_z14}} &= \mathrm{tca}_{\mathrm{fresh}} \\[1ex]
\mathrm{tca}_{\mathrm{vas\_z15}} &= \mathrm{tca}_{\mathrm{fresh}} \\[1ex]
\mathrm{tca}_{\mathrm{vas\_z16}} &= \mathrm{tca}_{\mathrm{fresh}} \\[1ex]
\mathrm{tca}_{\mathrm{vas\_z17}} &= \mathrm{tca}_{\mathrm{fresh}} \\[1ex]
\mathrm{tca}_{\mathrm{vas\_z18}} &= \mathrm{tca}_{\mathrm{fresh}} \\[1ex]
\mathrm{tca}_{\mathrm{vas\_z19}} &= \mathrm{tca}_{\mathrm{fresh}} \\[1ex]
\mathrm{tca}_{\mathrm{vas\_z20}} &= \mathrm{tca}_{\mathrm{fresh}} \\[1ex]
\mathrm{glc}_{\mathrm{z1\_cell}} &= \mathrm{glc}_{\mathrm{start}} \\[1ex]
\mathrm{glyc}_{\mathrm{z1\_cell}} &= \mathrm{glyc}_{\mathrm{start}} \\[1ex]
\mathrm{pyr}_{\mathrm{z1\_cell}} &= \mathrm{pyr}_{\mathrm{start}} \\[1ex]
\mathrm{lac}_{\mathrm{z1\_cell}} &= \mathrm{lac}_{\mathrm{start}} \\[1ex]
\mathrm{atp}_{\mathrm{z1\_cell}} &= \mathrm{atp}_{\mathrm{start}} \\[1ex]
\mathrm{adp}_{\mathrm{z1\_cell}} &= \mathrm{adp}_{\mathrm{start}} \\[1ex]
\mathrm{nad}_{\mathrm{z1\_cell}} &= \mathrm{nad}_{\mathrm{start}} \\[1ex]
\mathrm{nadh}_{\mathrm{z1\_cell}} &= \mathrm{nadh}_{\mathrm{start}} \\[1ex]
\mathrm{nadp}_{\mathrm{z1\_cell}} &= \mathrm{nadp}_{\mathrm{start}} \\[1ex]
\mathrm{nadph}_{\mathrm{z1\_cell}} &= \mathrm{nadph}_{\mathrm{start}} \\[1ex]
\mathrm{ros}_{\mathrm{z1\_cell}} &= \mathrm{ros}_{\mathrm{start}} \\[1ex]
\mathrm{gsh}_{\mathrm{z1\_cell}} &= \mathrm{gsh}_{\mathrm{start}} \\[1ex]
\mathrm{gssg}_{\mathrm{z1\_cell}} &= \mathrm{gssg}_{\mathrm{start}} \\[1ex]
k_{\mathrm{z1\_cell}} &= K_{\mathrm{content}} \\[1ex]
\mathrm{alt}_{\mathrm{z1\_cell}} &= \mathrm{ALT}_{\mathrm{content}} \\[1ex]
\mathrm{ast}_{\mathrm{z1\_cell}} &= \mathrm{AST}_{\mathrm{content}} \\[1ex]
\mathrm{ldh}_{\mathrm{z1\_cell}} &= \mathrm{LDH}_{\mathrm{content}} \\[1ex]
\mathrm{alt}_{\mathrm{z1\_dead}} &= 0 \\[1ex]
\mathrm{ast}_{\mathrm{z1\_dead}} &= 0 \\[1ex]
\mathrm{ldh}_{\mathrm{z1\_dead}} &= 0 \\[1ex]
k_{\mathrm{z1\_dead}} &= 0 \\[1ex]
\mathrm{hmgb1}_{\mathrm{z1\_cell}} &= 0.001 \\[1ex]
\mathrm{hmgb1c}_{\mathrm{z1\_cell}} &= 0 \\[1ex]
\mathrm{bsc}_{\mathrm{z1\_cell}} &= \mathrm{BS}_{\mathrm{cell0}} \\[1ex]
\mathrm{suc}_{\mathrm{z1\_cell}} &= \mathrm{SUC}_{\mathrm{wi}} \cdot \mathrm{WIT} \\[1ex]
\mathrm{fa}_{\mathrm{z1\_cell}} &= \mathrm{FA}_{0} \\[1ex]
\mathrm{glc}_{\mathrm{z2\_cell}} &= \mathrm{glc}_{\mathrm{start}} \\[1ex]
\mathrm{glyc}_{\mathrm{z2\_cell}} &= \mathrm{glyc}_{\mathrm{start}} \\[1ex]
\mathrm{pyr}_{\mathrm{z2\_cell}} &= \mathrm{pyr}_{\mathrm{start}} \\[1ex]
\mathrm{lac}_{\mathrm{z2\_cell}} &= \mathrm{lac}_{\mathrm{start}} \\[1ex]
\mathrm{atp}_{\mathrm{z2\_cell}} &= \mathrm{atp}_{\mathrm{start}} \\[1ex]
\mathrm{adp}_{\mathrm{z2\_cell}} &= \mathrm{adp}_{\mathrm{start}} \\[1ex]
\mathrm{nad}_{\mathrm{z2\_cell}} &= \mathrm{nad}_{\mathrm{start}} \\[1ex]
\mathrm{nadh}_{\mathrm{z2\_cell}} &= \mathrm{nadh}_{\mathrm{start}} \\[1ex]
\mathrm{nadp}_{\mathrm{z2\_cell}} &= \mathrm{nadp}_{\mathrm{start}} \\[1ex]
\mathrm{nadph}_{\mathrm{z2\_cell}} &= \mathrm{nadph}_{\mathrm{start}} \\[1ex]
\mathrm{ros}_{\mathrm{z2\_cell}} &= \mathrm{ros}_{\mathrm{start}} \\[1ex]
\mathrm{gsh}_{\mathrm{z2\_cell}} &= \mathrm{gsh}_{\mathrm{start}} \\[1ex]
\mathrm{gssg}_{\mathrm{z2\_cell}} &= \mathrm{gssg}_{\mathrm{start}} \\[1ex]
k_{\mathrm{z2\_cell}} &= K_{\mathrm{content}} \\[1ex]
\mathrm{alt}_{\mathrm{z2\_cell}} &= \mathrm{ALT}_{\mathrm{content}} \\[1ex]
\mathrm{ast}_{\mathrm{z2\_cell}} &= \mathrm{AST}_{\mathrm{content}} \\[1ex]
\mathrm{ldh}_{\mathrm{z2\_cell}} &= \mathrm{LDH}_{\mathrm{content}} \\[1ex]
\mathrm{alt}_{\mathrm{z2\_dead}} &= 0 \\[1ex]
\mathrm{ast}_{\mathrm{z2\_dead}} &= 0 \\[1ex]
\mathrm{ldh}_{\mathrm{z2\_dead}} &= 0 \\[1ex]
k_{\mathrm{z2\_dead}} &= 0 \\[1ex]
\mathrm{hmgb1}_{\mathrm{z2\_cell}} &= 0.001 \\[1ex]
\mathrm{hmgb1c}_{\mathrm{z2\_cell}} &= 0 \\[1ex]
\mathrm{bsc}_{\mathrm{z2\_cell}} &= \mathrm{BS}_{\mathrm{cell0}} \\[1ex]
\mathrm{suc}_{\mathrm{z2\_cell}} &= \mathrm{SUC}_{\mathrm{wi}} \cdot \mathrm{WIT} \\[1ex]
\mathrm{fa}_{\mathrm{z2\_cell}} &= \mathrm{FA}_{0} \\[1ex]
\mathrm{glc}_{\mathrm{z3\_cell}} &= \mathrm{glc}_{\mathrm{start}} \\[1ex]
\mathrm{glyc}_{\mathrm{z3\_cell}} &= \mathrm{glyc}_{\mathrm{start}} \\[1ex]
\mathrm{pyr}_{\mathrm{z3\_cell}} &= \mathrm{pyr}_{\mathrm{start}} \\[1ex]
\mathrm{lac}_{\mathrm{z3\_cell}} &= \mathrm{lac}_{\mathrm{start}} \\[1ex]
\mathrm{atp}_{\mathrm{z3\_cell}} &= \mathrm{atp}_{\mathrm{start}} \\[1ex]
\mathrm{adp}_{\mathrm{z3\_cell}} &= \mathrm{adp}_{\mathrm{start}} \\[1ex]
\mathrm{nad}_{\mathrm{z3\_cell}} &= \mathrm{nad}_{\mathrm{start}} \\[1ex]
\mathrm{nadh}_{\mathrm{z3\_cell}} &= \mathrm{nadh}_{\mathrm{start}} \\[1ex]
\mathrm{nadp}_{\mathrm{z3\_cell}} &= \mathrm{nadp}_{\mathrm{start}} \\[1ex]
\mathrm{nadph}_{\mathrm{z3\_cell}} &= \mathrm{nadph}_{\mathrm{start}} \\[1ex]
\mathrm{ros}_{\mathrm{z3\_cell}} &= \mathrm{ros}_{\mathrm{start}} \\[1ex]
\mathrm{gsh}_{\mathrm{z3\_cell}} &= \mathrm{gsh}_{\mathrm{start}} \\[1ex]
\mathrm{gssg}_{\mathrm{z3\_cell}} &= \mathrm{gssg}_{\mathrm{start}} \\[1ex]
k_{\mathrm{z3\_cell}} &= K_{\mathrm{content}} \\[1ex]
\mathrm{alt}_{\mathrm{z3\_cell}} &= \mathrm{ALT}_{\mathrm{content}} \\[1ex]
\mathrm{ast}_{\mathrm{z3\_cell}} &= \mathrm{AST}_{\mathrm{content}} \\[1ex]
\mathrm{ldh}_{\mathrm{z3\_cell}} &= \mathrm{LDH}_{\mathrm{content}} \\[1ex]
\mathrm{alt}_{\mathrm{z3\_dead}} &= 0 \\[1ex]
\mathrm{ast}_{\mathrm{z3\_dead}} &= 0 \\[1ex]
\mathrm{ldh}_{\mathrm{z3\_dead}} &= 0 \\[1ex]
k_{\mathrm{z3\_dead}} &= 0 \\[1ex]
\mathrm{hmgb1}_{\mathrm{z3\_cell}} &= 0.001 \\[1ex]
\mathrm{hmgb1c}_{\mathrm{z3\_cell}} &= 0 \\[1ex]
\mathrm{bsc}_{\mathrm{z3\_cell}} &= \mathrm{BS}_{\mathrm{cell0}} \\[1ex]
\mathrm{suc}_{\mathrm{z3\_cell}} &= \mathrm{SUC}_{\mathrm{wi}} \cdot \mathrm{WIT} \\[1ex]
\mathrm{fa}_{\mathrm{z3\_cell}} &= \mathrm{FA}_{0} \\[1ex]
\mathrm{glc}_{\mathrm{z4\_cell}} &= \mathrm{glc}_{\mathrm{start}} \\[1ex]
\mathrm{glyc}_{\mathrm{z4\_cell}} &= \mathrm{glyc}_{\mathrm{start}} \\[1ex]
\mathrm{pyr}_{\mathrm{z4\_cell}} &= \mathrm{pyr}_{\mathrm{start}} \\[1ex]
\mathrm{lac}_{\mathrm{z4\_cell}} &= \mathrm{lac}_{\mathrm{start}} \\[1ex]
\mathrm{atp}_{\mathrm{z4\_cell}} &= \mathrm{atp}_{\mathrm{start}} \\[1ex]
\mathrm{adp}_{\mathrm{z4\_cell}} &= \mathrm{adp}_{\mathrm{start}} \\[1ex]
\mathrm{nad}_{\mathrm{z4\_cell}} &= \mathrm{nad}_{\mathrm{start}} \\[1ex]
\mathrm{nadh}_{\mathrm{z4\_cell}} &= \mathrm{nadh}_{\mathrm{start}} \\[1ex]
\mathrm{nadp}_{\mathrm{z4\_cell}} &= \mathrm{nadp}_{\mathrm{start}} \\[1ex]
\mathrm{nadph}_{\mathrm{z4\_cell}} &= \mathrm{nadph}_{\mathrm{start}} \\[1ex]
\mathrm{ros}_{\mathrm{z4\_cell}} &= \mathrm{ros}_{\mathrm{start}} \\[1ex]
\mathrm{gsh}_{\mathrm{z4\_cell}} &= \mathrm{gsh}_{\mathrm{start}} \\[1ex]
\mathrm{gssg}_{\mathrm{z4\_cell}} &= \mathrm{gssg}_{\mathrm{start}} \\[1ex]
k_{\mathrm{z4\_cell}} &= K_{\mathrm{content}} \\[1ex]
\mathrm{alt}_{\mathrm{z4\_cell}} &= \mathrm{ALT}_{\mathrm{content}} \\[1ex]
\mathrm{ast}_{\mathrm{z4\_cell}} &= \mathrm{AST}_{\mathrm{content}} \\[1ex]
\mathrm{ldh}_{\mathrm{z4\_cell}} &= \mathrm{LDH}_{\mathrm{content}} \\[1ex]
\mathrm{alt}_{\mathrm{z4\_dead}} &= 0 \\[1ex]
\mathrm{ast}_{\mathrm{z4\_dead}} &= 0 \\[1ex]
\mathrm{ldh}_{\mathrm{z4\_dead}} &= 0 \\[1ex]
k_{\mathrm{z4\_dead}} &= 0 \\[1ex]
\mathrm{hmgb1}_{\mathrm{z4\_cell}} &= 0.001 \\[1ex]
\mathrm{hmgb1c}_{\mathrm{z4\_cell}} &= 0 \\[1ex]
\mathrm{bsc}_{\mathrm{z4\_cell}} &= \mathrm{BS}_{\mathrm{cell0}} \\[1ex]
\mathrm{suc}_{\mathrm{z4\_cell}} &= \mathrm{SUC}_{\mathrm{wi}} \cdot \mathrm{WIT} \\[1ex]
\mathrm{fa}_{\mathrm{z4\_cell}} &= \mathrm{FA}_{0} \\[1ex]
\mathrm{glc}_{\mathrm{z5\_cell}} &= \mathrm{glc}_{\mathrm{start}} \\[1ex]
\mathrm{glyc}_{\mathrm{z5\_cell}} &= \mathrm{glyc}_{\mathrm{start}} \\[1ex]
\mathrm{pyr}_{\mathrm{z5\_cell}} &= \mathrm{pyr}_{\mathrm{start}} \\[1ex]
\mathrm{lac}_{\mathrm{z5\_cell}} &= \mathrm{lac}_{\mathrm{start}} \\[1ex]
\mathrm{atp}_{\mathrm{z5\_cell}} &= \mathrm{atp}_{\mathrm{start}} \\[1ex]
\mathrm{adp}_{\mathrm{z5\_cell}} &= \mathrm{adp}_{\mathrm{start}} \\[1ex]
\mathrm{nad}_{\mathrm{z5\_cell}} &= \mathrm{nad}_{\mathrm{start}} \\[1ex]
\mathrm{nadh}_{\mathrm{z5\_cell}} &= \mathrm{nadh}_{\mathrm{start}} \\[1ex]
\mathrm{nadp}_{\mathrm{z5\_cell}} &= \mathrm{nadp}_{\mathrm{start}} \\[1ex]
\mathrm{nadph}_{\mathrm{z5\_cell}} &= \mathrm{nadph}_{\mathrm{start}} \\[1ex]
\mathrm{ros}_{\mathrm{z5\_cell}} &= \mathrm{ros}_{\mathrm{start}} \\[1ex]
\mathrm{gsh}_{\mathrm{z5\_cell}} &= \mathrm{gsh}_{\mathrm{start}} \\[1ex]
\mathrm{gssg}_{\mathrm{z5\_cell}} &= \mathrm{gssg}_{\mathrm{start}} \\[1ex]
k_{\mathrm{z5\_cell}} &= K_{\mathrm{content}} \\[1ex]
\mathrm{alt}_{\mathrm{z5\_cell}} &= \mathrm{ALT}_{\mathrm{content}} \\[1ex]
\mathrm{ast}_{\mathrm{z5\_cell}} &= \mathrm{AST}_{\mathrm{content}} \\[1ex]
\mathrm{ldh}_{\mathrm{z5\_cell}} &= \mathrm{LDH}_{\mathrm{content}} \\[1ex]
\mathrm{alt}_{\mathrm{z5\_dead}} &= 0 \\[1ex]
\mathrm{ast}_{\mathrm{z5\_dead}} &= 0 \\[1ex]
\mathrm{ldh}_{\mathrm{z5\_dead}} &= 0 \\[1ex]
k_{\mathrm{z5\_dead}} &= 0 \\[1ex]
\mathrm{hmgb1}_{\mathrm{z5\_cell}} &= 0.001 \\[1ex]
\mathrm{hmgb1c}_{\mathrm{z5\_cell}} &= 0 \\[1ex]
\mathrm{bsc}_{\mathrm{z5\_cell}} &= \mathrm{BS}_{\mathrm{cell0}} \\[1ex]
\mathrm{suc}_{\mathrm{z5\_cell}} &= \mathrm{SUC}_{\mathrm{wi}} \cdot \mathrm{WIT} \\[1ex]
\mathrm{fa}_{\mathrm{z5\_cell}} &= \mathrm{FA}_{0} \\[1ex]
\mathrm{glc}_{\mathrm{z6\_cell}} &= \mathrm{glc}_{\mathrm{start}} \\[1ex]
\mathrm{glyc}_{\mathrm{z6\_cell}} &= \mathrm{glyc}_{\mathrm{start}} \\[1ex]
\mathrm{pyr}_{\mathrm{z6\_cell}} &= \mathrm{pyr}_{\mathrm{start}} \\[1ex]
\mathrm{lac}_{\mathrm{z6\_cell}} &= \mathrm{lac}_{\mathrm{start}} \\[1ex]
\mathrm{atp}_{\mathrm{z6\_cell}} &= \mathrm{atp}_{\mathrm{start}} \\[1ex]
\mathrm{adp}_{\mathrm{z6\_cell}} &= \mathrm{adp}_{\mathrm{start}} \\[1ex]
\mathrm{nad}_{\mathrm{z6\_cell}} &= \mathrm{nad}_{\mathrm{start}} \\[1ex]
\mathrm{nadh}_{\mathrm{z6\_cell}} &= \mathrm{nadh}_{\mathrm{start}} \\[1ex]
\mathrm{nadp}_{\mathrm{z6\_cell}} &= \mathrm{nadp}_{\mathrm{start}} \\[1ex]
\mathrm{nadph}_{\mathrm{z6\_cell}} &= \mathrm{nadph}_{\mathrm{start}} \\[1ex]
\mathrm{ros}_{\mathrm{z6\_cell}} &= \mathrm{ros}_{\mathrm{start}} \\[1ex]
\mathrm{gsh}_{\mathrm{z6\_cell}} &= \mathrm{gsh}_{\mathrm{start}} \\[1ex]
\mathrm{gssg}_{\mathrm{z6\_cell}} &= \mathrm{gssg}_{\mathrm{start}} \\[1ex]
k_{\mathrm{z6\_cell}} &= K_{\mathrm{content}} \\[1ex]
\mathrm{alt}_{\mathrm{z6\_cell}} &= \mathrm{ALT}_{\mathrm{content}} \\[1ex]
\mathrm{ast}_{\mathrm{z6\_cell}} &= \mathrm{AST}_{\mathrm{content}} \\[1ex]
\mathrm{ldh}_{\mathrm{z6\_cell}} &= \mathrm{LDH}_{\mathrm{content}} \\[1ex]
\mathrm{alt}_{\mathrm{z6\_dead}} &= 0 \\[1ex]
\mathrm{ast}_{\mathrm{z6\_dead}} &= 0 \\[1ex]
\mathrm{ldh}_{\mathrm{z6\_dead}} &= 0 \\[1ex]
k_{\mathrm{z6\_dead}} &= 0 \\[1ex]
\mathrm{hmgb1}_{\mathrm{z6\_cell}} &= 0.001 \\[1ex]
\mathrm{hmgb1c}_{\mathrm{z6\_cell}} &= 0 \\[1ex]
\mathrm{bsc}_{\mathrm{z6\_cell}} &= \mathrm{BS}_{\mathrm{cell0}} \\[1ex]
\mathrm{suc}_{\mathrm{z6\_cell}} &= \mathrm{SUC}_{\mathrm{wi}} \cdot \mathrm{WIT} \\[1ex]
\mathrm{fa}_{\mathrm{z6\_cell}} &= \mathrm{FA}_{0} \\[1ex]
\mathrm{glc}_{\mathrm{z7\_cell}} &= \mathrm{glc}_{\mathrm{start}} \\[1ex]
\mathrm{glyc}_{\mathrm{z7\_cell}} &= \mathrm{glyc}_{\mathrm{start}} \\[1ex]
\mathrm{pyr}_{\mathrm{z7\_cell}} &= \mathrm{pyr}_{\mathrm{start}} \\[1ex]
\mathrm{lac}_{\mathrm{z7\_cell}} &= \mathrm{lac}_{\mathrm{start}} \\[1ex]
\mathrm{atp}_{\mathrm{z7\_cell}} &= \mathrm{atp}_{\mathrm{start}} \\[1ex]
\mathrm{adp}_{\mathrm{z7\_cell}} &= \mathrm{adp}_{\mathrm{start}} \\[1ex]
\mathrm{nad}_{\mathrm{z7\_cell}} &= \mathrm{nad}_{\mathrm{start}} \\[1ex]
\mathrm{nadh}_{\mathrm{z7\_cell}} &= \mathrm{nadh}_{\mathrm{start}} \\[1ex]
\mathrm{nadp}_{\mathrm{z7\_cell}} &= \mathrm{nadp}_{\mathrm{start}} \\[1ex]
\mathrm{nadph}_{\mathrm{z7\_cell}} &= \mathrm{nadph}_{\mathrm{start}} \\[1ex]
\mathrm{ros}_{\mathrm{z7\_cell}} &= \mathrm{ros}_{\mathrm{start}} \\[1ex]
\mathrm{gsh}_{\mathrm{z7\_cell}} &= \mathrm{gsh}_{\mathrm{start}} \\[1ex]
\mathrm{gssg}_{\mathrm{z7\_cell}} &= \mathrm{gssg}_{\mathrm{start}} \\[1ex]
k_{\mathrm{z7\_cell}} &= K_{\mathrm{content}} \\[1ex]
\mathrm{alt}_{\mathrm{z7\_cell}} &= \mathrm{ALT}_{\mathrm{content}} \\[1ex]
\mathrm{ast}_{\mathrm{z7\_cell}} &= \mathrm{AST}_{\mathrm{content}} \\[1ex]
\mathrm{ldh}_{\mathrm{z7\_cell}} &= \mathrm{LDH}_{\mathrm{content}} \\[1ex]
\mathrm{alt}_{\mathrm{z7\_dead}} &= 0 \\[1ex]
\mathrm{ast}_{\mathrm{z7\_dead}} &= 0 \\[1ex]
\mathrm{ldh}_{\mathrm{z7\_dead}} &= 0 \\[1ex]
k_{\mathrm{z7\_dead}} &= 0 \\[1ex]
\mathrm{hmgb1}_{\mathrm{z7\_cell}} &= 0.001 \\[1ex]
\mathrm{hmgb1c}_{\mathrm{z7\_cell}} &= 0 \\[1ex]
\mathrm{bsc}_{\mathrm{z7\_cell}} &= \mathrm{BS}_{\mathrm{cell0}} \\[1ex]
\mathrm{suc}_{\mathrm{z7\_cell}} &= \mathrm{SUC}_{\mathrm{wi}} \cdot \mathrm{WIT} \\[1ex]
\mathrm{fa}_{\mathrm{z7\_cell}} &= \mathrm{FA}_{0} \\[1ex]
\mathrm{glc}_{\mathrm{z8\_cell}} &= \mathrm{glc}_{\mathrm{start}} \\[1ex]
\mathrm{glyc}_{\mathrm{z8\_cell}} &= \mathrm{glyc}_{\mathrm{start}} \\[1ex]
\mathrm{pyr}_{\mathrm{z8\_cell}} &= \mathrm{pyr}_{\mathrm{start}} \\[1ex]
\mathrm{lac}_{\mathrm{z8\_cell}} &= \mathrm{lac}_{\mathrm{start}} \\[1ex]
\mathrm{atp}_{\mathrm{z8\_cell}} &= \mathrm{atp}_{\mathrm{start}} \\[1ex]
\mathrm{adp}_{\mathrm{z8\_cell}} &= \mathrm{adp}_{\mathrm{start}} \\[1ex]
\mathrm{nad}_{\mathrm{z8\_cell}} &= \mathrm{nad}_{\mathrm{start}} \\[1ex]
\mathrm{nadh}_{\mathrm{z8\_cell}} &= \mathrm{nadh}_{\mathrm{start}} \\[1ex]
\mathrm{nadp}_{\mathrm{z8\_cell}} &= \mathrm{nadp}_{\mathrm{start}} \\[1ex]
\mathrm{nadph}_{\mathrm{z8\_cell}} &= \mathrm{nadph}_{\mathrm{start}} \\[1ex]
\mathrm{ros}_{\mathrm{z8\_cell}} &= \mathrm{ros}_{\mathrm{start}} \\[1ex]
\mathrm{gsh}_{\mathrm{z8\_cell}} &= \mathrm{gsh}_{\mathrm{start}} \\[1ex]
\mathrm{gssg}_{\mathrm{z8\_cell}} &= \mathrm{gssg}_{\mathrm{start}} \\[1ex]
k_{\mathrm{z8\_cell}} &= K_{\mathrm{content}} \\[1ex]
\mathrm{alt}_{\mathrm{z8\_cell}} &= \mathrm{ALT}_{\mathrm{content}} \\[1ex]
\mathrm{ast}_{\mathrm{z8\_cell}} &= \mathrm{AST}_{\mathrm{content}} \\[1ex]
\mathrm{ldh}_{\mathrm{z8\_cell}} &= \mathrm{LDH}_{\mathrm{content}} \\[1ex]
\mathrm{alt}_{\mathrm{z8\_dead}} &= 0 \\[1ex]
\mathrm{ast}_{\mathrm{z8\_dead}} &= 0 \\[1ex]
\mathrm{ldh}_{\mathrm{z8\_dead}} &= 0 \\[1ex]
k_{\mathrm{z8\_dead}} &= 0 \\[1ex]
\mathrm{hmgb1}_{\mathrm{z8\_cell}} &= 0.001 \\[1ex]
\mathrm{hmgb1c}_{\mathrm{z8\_cell}} &= 0 \\[1ex]
\mathrm{bsc}_{\mathrm{z8\_cell}} &= \mathrm{BS}_{\mathrm{cell0}} \\[1ex]
\mathrm{suc}_{\mathrm{z8\_cell}} &= \mathrm{SUC}_{\mathrm{wi}} \cdot \mathrm{WIT} \\[1ex]
\mathrm{fa}_{\mathrm{z8\_cell}} &= \mathrm{FA}_{0} \\[1ex]
\mathrm{glc}_{\mathrm{z9\_cell}} &= \mathrm{glc}_{\mathrm{start}} \\[1ex]
\mathrm{glyc}_{\mathrm{z9\_cell}} &= \mathrm{glyc}_{\mathrm{start}} \\[1ex]
\mathrm{pyr}_{\mathrm{z9\_cell}} &= \mathrm{pyr}_{\mathrm{start}} \\[1ex]
\mathrm{lac}_{\mathrm{z9\_cell}} &= \mathrm{lac}_{\mathrm{start}} \\[1ex]
\mathrm{atp}_{\mathrm{z9\_cell}} &= \mathrm{atp}_{\mathrm{start}} \\[1ex]
\mathrm{adp}_{\mathrm{z9\_cell}} &= \mathrm{adp}_{\mathrm{start}} \\[1ex]
\mathrm{nad}_{\mathrm{z9\_cell}} &= \mathrm{nad}_{\mathrm{start}} \\[1ex]
\mathrm{nadh}_{\mathrm{z9\_cell}} &= \mathrm{nadh}_{\mathrm{start}} \\[1ex]
\mathrm{nadp}_{\mathrm{z9\_cell}} &= \mathrm{nadp}_{\mathrm{start}} \\[1ex]
\mathrm{nadph}_{\mathrm{z9\_cell}} &= \mathrm{nadph}_{\mathrm{start}} \\[1ex]
\mathrm{ros}_{\mathrm{z9\_cell}} &= \mathrm{ros}_{\mathrm{start}} \\[1ex]
\mathrm{gsh}_{\mathrm{z9\_cell}} &= \mathrm{gsh}_{\mathrm{start}} \\[1ex]
\mathrm{gssg}_{\mathrm{z9\_cell}} &= \mathrm{gssg}_{\mathrm{start}} \\[1ex]
k_{\mathrm{z9\_cell}} &= K_{\mathrm{content}} \\[1ex]
\mathrm{alt}_{\mathrm{z9\_cell}} &= \mathrm{ALT}_{\mathrm{content}} \\[1ex]
\mathrm{ast}_{\mathrm{z9\_cell}} &= \mathrm{AST}_{\mathrm{content}} \\[1ex]
\mathrm{ldh}_{\mathrm{z9\_cell}} &= \mathrm{LDH}_{\mathrm{content}} \\[1ex]
\mathrm{alt}_{\mathrm{z9\_dead}} &= 0 \\[1ex]
\mathrm{ast}_{\mathrm{z9\_dead}} &= 0 \\[1ex]
\mathrm{ldh}_{\mathrm{z9\_dead}} &= 0 \\[1ex]
k_{\mathrm{z9\_dead}} &= 0 \\[1ex]
\mathrm{hmgb1}_{\mathrm{z9\_cell}} &= 0.001 \\[1ex]
\mathrm{hmgb1c}_{\mathrm{z9\_cell}} &= 0 \\[1ex]
\mathrm{bsc}_{\mathrm{z9\_cell}} &= \mathrm{BS}_{\mathrm{cell0}} \\[1ex]
\mathrm{suc}_{\mathrm{z9\_cell}} &= \mathrm{SUC}_{\mathrm{wi}} \cdot \mathrm{WIT} \\[1ex]
\mathrm{fa}_{\mathrm{z9\_cell}} &= \mathrm{FA}_{0} \\[1ex]
\mathrm{glc}_{\mathrm{z10\_cell}} &= \mathrm{glc}_{\mathrm{start}} \\[1ex]
\mathrm{glyc}_{\mathrm{z10\_cell}} &= \mathrm{glyc}_{\mathrm{start}} \\[1ex]
\mathrm{pyr}_{\mathrm{z10\_cell}} &= \mathrm{pyr}_{\mathrm{start}} \\[1ex]
\mathrm{lac}_{\mathrm{z10\_cell}} &= \mathrm{lac}_{\mathrm{start}} \\[1ex]
\mathrm{atp}_{\mathrm{z10\_cell}} &= \mathrm{atp}_{\mathrm{start}} \\[1ex]
\mathrm{adp}_{\mathrm{z10\_cell}} &= \mathrm{adp}_{\mathrm{start}} \\[1ex]
\mathrm{nad}_{\mathrm{z10\_cell}} &= \mathrm{nad}_{\mathrm{start}} \\[1ex]
\mathrm{nadh}_{\mathrm{z10\_cell}} &= \mathrm{nadh}_{\mathrm{start}} \\[1ex]
\mathrm{nadp}_{\mathrm{z10\_cell}} &= \mathrm{nadp}_{\mathrm{start}} \\[1ex]
\mathrm{nadph}_{\mathrm{z10\_cell}} &= \mathrm{nadph}_{\mathrm{start}} \\[1ex]
\mathrm{ros}_{\mathrm{z10\_cell}} &= \mathrm{ros}_{\mathrm{start}} \\[1ex]
\mathrm{gsh}_{\mathrm{z10\_cell}} &= \mathrm{gsh}_{\mathrm{start}} \\[1ex]
\mathrm{gssg}_{\mathrm{z10\_cell}} &= \mathrm{gssg}_{\mathrm{start}} \\[1ex]
k_{\mathrm{z10\_cell}} &= K_{\mathrm{content}} \\[1ex]
\mathrm{alt}_{\mathrm{z10\_cell}} &= \mathrm{ALT}_{\mathrm{content}} \\[1ex]
\mathrm{ast}_{\mathrm{z10\_cell}} &= \mathrm{AST}_{\mathrm{content}} \\[1ex]
\mathrm{ldh}_{\mathrm{z10\_cell}} &= \mathrm{LDH}_{\mathrm{content}} \\[1ex]
\mathrm{alt}_{\mathrm{z10\_dead}} &= 0 \\[1ex]
\mathrm{ast}_{\mathrm{z10\_dead}} &= 0 \\[1ex]
\mathrm{ldh}_{\mathrm{z10\_dead}} &= 0 \\[1ex]
k_{\mathrm{z10\_dead}} &= 0 \\[1ex]
\mathrm{hmgb1}_{\mathrm{z10\_cell}} &= 0.001 \\[1ex]
\mathrm{hmgb1c}_{\mathrm{z10\_cell}} &= 0 \\[1ex]
\mathrm{bsc}_{\mathrm{z10\_cell}} &= \mathrm{BS}_{\mathrm{cell0}} \\[1ex]
\mathrm{suc}_{\mathrm{z10\_cell}} &= \mathrm{SUC}_{\mathrm{wi}} \cdot \mathrm{WIT} \\[1ex]
\mathrm{fa}_{\mathrm{z10\_cell}} &= \mathrm{FA}_{0} \\[1ex]
\mathrm{glc}_{\mathrm{z11\_cell}} &= \mathrm{glc}_{\mathrm{start}} \\[1ex]
\mathrm{glyc}_{\mathrm{z11\_cell}} &= \mathrm{glyc}_{\mathrm{start}} \\[1ex]
\mathrm{pyr}_{\mathrm{z11\_cell}} &= \mathrm{pyr}_{\mathrm{start}} \\[1ex]
\mathrm{lac}_{\mathrm{z11\_cell}} &= \mathrm{lac}_{\mathrm{start}} \\[1ex]
\mathrm{atp}_{\mathrm{z11\_cell}} &= \mathrm{atp}_{\mathrm{start}} \\[1ex]
\mathrm{adp}_{\mathrm{z11\_cell}} &= \mathrm{adp}_{\mathrm{start}} \\[1ex]
\mathrm{nad}_{\mathrm{z11\_cell}} &= \mathrm{nad}_{\mathrm{start}} \\[1ex]
\mathrm{nadh}_{\mathrm{z11\_cell}} &= \mathrm{nadh}_{\mathrm{start}} \\[1ex]
\mathrm{nadp}_{\mathrm{z11\_cell}} &= \mathrm{nadp}_{\mathrm{start}} \\[1ex]
\mathrm{nadph}_{\mathrm{z11\_cell}} &= \mathrm{nadph}_{\mathrm{start}} \\[1ex]
\mathrm{ros}_{\mathrm{z11\_cell}} &= \mathrm{ros}_{\mathrm{start}} \\[1ex]
\mathrm{gsh}_{\mathrm{z11\_cell}} &= \mathrm{gsh}_{\mathrm{start}} \\[1ex]
\mathrm{gssg}_{\mathrm{z11\_cell}} &= \mathrm{gssg}_{\mathrm{start}} \\[1ex]
k_{\mathrm{z11\_cell}} &= K_{\mathrm{content}} \\[1ex]
\mathrm{alt}_{\mathrm{z11\_cell}} &= \mathrm{ALT}_{\mathrm{content}} \\[1ex]
\mathrm{ast}_{\mathrm{z11\_cell}} &= \mathrm{AST}_{\mathrm{content}} \\[1ex]
\mathrm{ldh}_{\mathrm{z11\_cell}} &= \mathrm{LDH}_{\mathrm{content}} \\[1ex]
\mathrm{alt}_{\mathrm{z11\_dead}} &= 0 \\[1ex]
\mathrm{ast}_{\mathrm{z11\_dead}} &= 0 \\[1ex]
\mathrm{ldh}_{\mathrm{z11\_dead}} &= 0 \\[1ex]
k_{\mathrm{z11\_dead}} &= 0 \\[1ex]
\mathrm{hmgb1}_{\mathrm{z11\_cell}} &= 0.001 \\[1ex]
\mathrm{hmgb1c}_{\mathrm{z11\_cell}} &= 0 \\[1ex]
\mathrm{bsc}_{\mathrm{z11\_cell}} &= \mathrm{BS}_{\mathrm{cell0}} \\[1ex]
\mathrm{suc}_{\mathrm{z11\_cell}} &= \mathrm{SUC}_{\mathrm{wi}} \cdot \mathrm{WIT} \\[1ex]
\mathrm{fa}_{\mathrm{z11\_cell}} &= \mathrm{FA}_{0} \\[1ex]
\mathrm{glc}_{\mathrm{z12\_cell}} &= \mathrm{glc}_{\mathrm{start}} \\[1ex]
\mathrm{glyc}_{\mathrm{z12\_cell}} &= \mathrm{glyc}_{\mathrm{start}} \\[1ex]
\mathrm{pyr}_{\mathrm{z12\_cell}} &= \mathrm{pyr}_{\mathrm{start}} \\[1ex]
\mathrm{lac}_{\mathrm{z12\_cell}} &= \mathrm{lac}_{\mathrm{start}} \\[1ex]
\mathrm{atp}_{\mathrm{z12\_cell}} &= \mathrm{atp}_{\mathrm{start}} \\[1ex]
\mathrm{adp}_{\mathrm{z12\_cell}} &= \mathrm{adp}_{\mathrm{start}} \\[1ex]
\mathrm{nad}_{\mathrm{z12\_cell}} &= \mathrm{nad}_{\mathrm{start}} \\[1ex]
\mathrm{nadh}_{\mathrm{z12\_cell}} &= \mathrm{nadh}_{\mathrm{start}} \\[1ex]
\mathrm{nadp}_{\mathrm{z12\_cell}} &= \mathrm{nadp}_{\mathrm{start}} \\[1ex]
\mathrm{nadph}_{\mathrm{z12\_cell}} &= \mathrm{nadph}_{\mathrm{start}} \\[1ex]
\mathrm{ros}_{\mathrm{z12\_cell}} &= \mathrm{ros}_{\mathrm{start}} \\[1ex]
\mathrm{gsh}_{\mathrm{z12\_cell}} &= \mathrm{gsh}_{\mathrm{start}} \\[1ex]
\mathrm{gssg}_{\mathrm{z12\_cell}} &= \mathrm{gssg}_{\mathrm{start}} \\[1ex]
k_{\mathrm{z12\_cell}} &= K_{\mathrm{content}} \\[1ex]
\mathrm{alt}_{\mathrm{z12\_cell}} &= \mathrm{ALT}_{\mathrm{content}} \\[1ex]
\mathrm{ast}_{\mathrm{z12\_cell}} &= \mathrm{AST}_{\mathrm{content}} \\[1ex]
\mathrm{ldh}_{\mathrm{z12\_cell}} &= \mathrm{LDH}_{\mathrm{content}} \\[1ex]
\mathrm{alt}_{\mathrm{z12\_dead}} &= 0 \\[1ex]
\mathrm{ast}_{\mathrm{z12\_dead}} &= 0 \\[1ex]
\mathrm{ldh}_{\mathrm{z12\_dead}} &= 0 \\[1ex]
k_{\mathrm{z12\_dead}} &= 0 \\[1ex]
\mathrm{hmgb1}_{\mathrm{z12\_cell}} &= 0.001 \\[1ex]
\mathrm{hmgb1c}_{\mathrm{z12\_cell}} &= 0 \\[1ex]
\mathrm{bsc}_{\mathrm{z12\_cell}} &= \mathrm{BS}_{\mathrm{cell0}} \\[1ex]
\mathrm{suc}_{\mathrm{z12\_cell}} &= \mathrm{SUC}_{\mathrm{wi}} \cdot \mathrm{WIT} \\[1ex]
\mathrm{fa}_{\mathrm{z12\_cell}} &= \mathrm{FA}_{0} \\[1ex]
\mathrm{glc}_{\mathrm{z13\_cell}} &= \mathrm{glc}_{\mathrm{start}} \\[1ex]
\mathrm{glyc}_{\mathrm{z13\_cell}} &= \mathrm{glyc}_{\mathrm{start}} \\[1ex]
\mathrm{pyr}_{\mathrm{z13\_cell}} &= \mathrm{pyr}_{\mathrm{start}} \\[1ex]
\mathrm{lac}_{\mathrm{z13\_cell}} &= \mathrm{lac}_{\mathrm{start}} \\[1ex]
\mathrm{atp}_{\mathrm{z13\_cell}} &= \mathrm{atp}_{\mathrm{start}} \\[1ex]
\mathrm{adp}_{\mathrm{z13\_cell}} &= \mathrm{adp}_{\mathrm{start}} \\[1ex]
\mathrm{nad}_{\mathrm{z13\_cell}} &= \mathrm{nad}_{\mathrm{start}} \\[1ex]
\mathrm{nadh}_{\mathrm{z13\_cell}} &= \mathrm{nadh}_{\mathrm{start}} \\[1ex]
\mathrm{nadp}_{\mathrm{z13\_cell}} &= \mathrm{nadp}_{\mathrm{start}} \\[1ex]
\mathrm{nadph}_{\mathrm{z13\_cell}} &= \mathrm{nadph}_{\mathrm{start}} \\[1ex]
\mathrm{ros}_{\mathrm{z13\_cell}} &= \mathrm{ros}_{\mathrm{start}} \\[1ex]
\mathrm{gsh}_{\mathrm{z13\_cell}} &= \mathrm{gsh}_{\mathrm{start}} \\[1ex]
\mathrm{gssg}_{\mathrm{z13\_cell}} &= \mathrm{gssg}_{\mathrm{start}} \\[1ex]
k_{\mathrm{z13\_cell}} &= K_{\mathrm{content}} \\[1ex]
\mathrm{alt}_{\mathrm{z13\_cell}} &= \mathrm{ALT}_{\mathrm{content}} \\[1ex]
\mathrm{ast}_{\mathrm{z13\_cell}} &= \mathrm{AST}_{\mathrm{content}} \\[1ex]
\mathrm{ldh}_{\mathrm{z13\_cell}} &= \mathrm{LDH}_{\mathrm{content}} \\[1ex]
\mathrm{alt}_{\mathrm{z13\_dead}} &= 0 \\[1ex]
\mathrm{ast}_{\mathrm{z13\_dead}} &= 0 \\[1ex]
\mathrm{ldh}_{\mathrm{z13\_dead}} &= 0 \\[1ex]
k_{\mathrm{z13\_dead}} &= 0 \\[1ex]
\mathrm{hmgb1}_{\mathrm{z13\_cell}} &= 0.001 \\[1ex]
\mathrm{hmgb1c}_{\mathrm{z13\_cell}} &= 0 \\[1ex]
\mathrm{bsc}_{\mathrm{z13\_cell}} &= \mathrm{BS}_{\mathrm{cell0}} \\[1ex]
\mathrm{suc}_{\mathrm{z13\_cell}} &= \mathrm{SUC}_{\mathrm{wi}} \cdot \mathrm{WIT} \\[1ex]
\mathrm{fa}_{\mathrm{z13\_cell}} &= \mathrm{FA}_{0} \\[1ex]
\mathrm{glc}_{\mathrm{z14\_cell}} &= \mathrm{glc}_{\mathrm{start}} \\[1ex]
\mathrm{glyc}_{\mathrm{z14\_cell}} &= \mathrm{glyc}_{\mathrm{start}} \\[1ex]
\mathrm{pyr}_{\mathrm{z14\_cell}} &= \mathrm{pyr}_{\mathrm{start}} \\[1ex]
\mathrm{lac}_{\mathrm{z14\_cell}} &= \mathrm{lac}_{\mathrm{start}} \\[1ex]
\mathrm{atp}_{\mathrm{z14\_cell}} &= \mathrm{atp}_{\mathrm{start}} \\[1ex]
\mathrm{adp}_{\mathrm{z14\_cell}} &= \mathrm{adp}_{\mathrm{start}} \\[1ex]
\mathrm{nad}_{\mathrm{z14\_cell}} &= \mathrm{nad}_{\mathrm{start}} \\[1ex]
\mathrm{nadh}_{\mathrm{z14\_cell}} &= \mathrm{nadh}_{\mathrm{start}} \\[1ex]
\mathrm{nadp}_{\mathrm{z14\_cell}} &= \mathrm{nadp}_{\mathrm{start}} \\[1ex]
\mathrm{nadph}_{\mathrm{z14\_cell}} &= \mathrm{nadph}_{\mathrm{start}} \\[1ex]
\mathrm{ros}_{\mathrm{z14\_cell}} &= \mathrm{ros}_{\mathrm{start}} \\[1ex]
\mathrm{gsh}_{\mathrm{z14\_cell}} &= \mathrm{gsh}_{\mathrm{start}} \\[1ex]
\mathrm{gssg}_{\mathrm{z14\_cell}} &= \mathrm{gssg}_{\mathrm{start}} \\[1ex]
k_{\mathrm{z14\_cell}} &= K_{\mathrm{content}} \\[1ex]
\mathrm{alt}_{\mathrm{z14\_cell}} &= \mathrm{ALT}_{\mathrm{content}} \\[1ex]
\mathrm{ast}_{\mathrm{z14\_cell}} &= \mathrm{AST}_{\mathrm{content}} \\[1ex]
\mathrm{ldh}_{\mathrm{z14\_cell}} &= \mathrm{LDH}_{\mathrm{content}} \\[1ex]
\mathrm{alt}_{\mathrm{z14\_dead}} &= 0 \\[1ex]
\mathrm{ast}_{\mathrm{z14\_dead}} &= 0 \\[1ex]
\mathrm{ldh}_{\mathrm{z14\_dead}} &= 0 \\[1ex]
k_{\mathrm{z14\_dead}} &= 0 \\[1ex]
\mathrm{hmgb1}_{\mathrm{z14\_cell}} &= 0.001 \\[1ex]
\mathrm{hmgb1c}_{\mathrm{z14\_cell}} &= 0 \\[1ex]
\mathrm{bsc}_{\mathrm{z14\_cell}} &= \mathrm{BS}_{\mathrm{cell0}} \\[1ex]
\mathrm{suc}_{\mathrm{z14\_cell}} &= \mathrm{SUC}_{\mathrm{wi}} \cdot \mathrm{WIT} \\[1ex]
\mathrm{fa}_{\mathrm{z14\_cell}} &= \mathrm{FA}_{0} \\[1ex]
\mathrm{glc}_{\mathrm{z15\_cell}} &= \mathrm{glc}_{\mathrm{start}} \\[1ex]
\mathrm{glyc}_{\mathrm{z15\_cell}} &= \mathrm{glyc}_{\mathrm{start}} \\[1ex]
\mathrm{pyr}_{\mathrm{z15\_cell}} &= \mathrm{pyr}_{\mathrm{start}} \\[1ex]
\mathrm{lac}_{\mathrm{z15\_cell}} &= \mathrm{lac}_{\mathrm{start}} \\[1ex]
\mathrm{atp}_{\mathrm{z15\_cell}} &= \mathrm{atp}_{\mathrm{start}} \\[1ex]
\mathrm{adp}_{\mathrm{z15\_cell}} &= \mathrm{adp}_{\mathrm{start}} \\[1ex]
\mathrm{nad}_{\mathrm{z15\_cell}} &= \mathrm{nad}_{\mathrm{start}} \\[1ex]
\mathrm{nadh}_{\mathrm{z15\_cell}} &= \mathrm{nadh}_{\mathrm{start}} \\[1ex]
\mathrm{nadp}_{\mathrm{z15\_cell}} &= \mathrm{nadp}_{\mathrm{start}} \\[1ex]
\mathrm{nadph}_{\mathrm{z15\_cell}} &= \mathrm{nadph}_{\mathrm{start}} \\[1ex]
\mathrm{ros}_{\mathrm{z15\_cell}} &= \mathrm{ros}_{\mathrm{start}} \\[1ex]
\mathrm{gsh}_{\mathrm{z15\_cell}} &= \mathrm{gsh}_{\mathrm{start}} \\[1ex]
\mathrm{gssg}_{\mathrm{z15\_cell}} &= \mathrm{gssg}_{\mathrm{start}} \\[1ex]
k_{\mathrm{z15\_cell}} &= K_{\mathrm{content}} \\[1ex]
\mathrm{alt}_{\mathrm{z15\_cell}} &= \mathrm{ALT}_{\mathrm{content}} \\[1ex]
\mathrm{ast}_{\mathrm{z15\_cell}} &= \mathrm{AST}_{\mathrm{content}} \\[1ex]
\mathrm{ldh}_{\mathrm{z15\_cell}} &= \mathrm{LDH}_{\mathrm{content}} \\[1ex]
\mathrm{alt}_{\mathrm{z15\_dead}} &= 0 \\[1ex]
\mathrm{ast}_{\mathrm{z15\_dead}} &= 0 \\[1ex]
\mathrm{ldh}_{\mathrm{z15\_dead}} &= 0 \\[1ex]
k_{\mathrm{z15\_dead}} &= 0 \\[1ex]
\mathrm{hmgb1}_{\mathrm{z15\_cell}} &= 0.001 \\[1ex]
\mathrm{hmgb1c}_{\mathrm{z15\_cell}} &= 0 \\[1ex]
\mathrm{bsc}_{\mathrm{z15\_cell}} &= \mathrm{BS}_{\mathrm{cell0}} \\[1ex]
\mathrm{suc}_{\mathrm{z15\_cell}} &= \mathrm{SUC}_{\mathrm{wi}} \cdot \mathrm{WIT} \\[1ex]
\mathrm{fa}_{\mathrm{z15\_cell}} &= \mathrm{FA}_{0} \\[1ex]
\mathrm{glc}_{\mathrm{z16\_cell}} &= \mathrm{glc}_{\mathrm{start}} \\[1ex]
\mathrm{glyc}_{\mathrm{z16\_cell}} &= \mathrm{glyc}_{\mathrm{start}} \\[1ex]
\mathrm{pyr}_{\mathrm{z16\_cell}} &= \mathrm{pyr}_{\mathrm{start}} \\[1ex]
\mathrm{lac}_{\mathrm{z16\_cell}} &= \mathrm{lac}_{\mathrm{start}} \\[1ex]
\mathrm{atp}_{\mathrm{z16\_cell}} &= \mathrm{atp}_{\mathrm{start}} \\[1ex]
\mathrm{adp}_{\mathrm{z16\_cell}} &= \mathrm{adp}_{\mathrm{start}} \\[1ex]
\mathrm{nad}_{\mathrm{z16\_cell}} &= \mathrm{nad}_{\mathrm{start}} \\[1ex]
\mathrm{nadh}_{\mathrm{z16\_cell}} &= \mathrm{nadh}_{\mathrm{start}} \\[1ex]
\mathrm{nadp}_{\mathrm{z16\_cell}} &= \mathrm{nadp}_{\mathrm{start}} \\[1ex]
\mathrm{nadph}_{\mathrm{z16\_cell}} &= \mathrm{nadph}_{\mathrm{start}} \\[1ex]
\mathrm{ros}_{\mathrm{z16\_cell}} &= \mathrm{ros}_{\mathrm{start}} \\[1ex]
\mathrm{gsh}_{\mathrm{z16\_cell}} &= \mathrm{gsh}_{\mathrm{start}} \\[1ex]
\mathrm{gssg}_{\mathrm{z16\_cell}} &= \mathrm{gssg}_{\mathrm{start}} \\[1ex]
k_{\mathrm{z16\_cell}} &= K_{\mathrm{content}} \\[1ex]
\mathrm{alt}_{\mathrm{z16\_cell}} &= \mathrm{ALT}_{\mathrm{content}} \\[1ex]
\mathrm{ast}_{\mathrm{z16\_cell}} &= \mathrm{AST}_{\mathrm{content}} \\[1ex]
\mathrm{ldh}_{\mathrm{z16\_cell}} &= \mathrm{LDH}_{\mathrm{content}} \\[1ex]
\mathrm{alt}_{\mathrm{z16\_dead}} &= 0 \\[1ex]
\mathrm{ast}_{\mathrm{z16\_dead}} &= 0 \\[1ex]
\mathrm{ldh}_{\mathrm{z16\_dead}} &= 0 \\[1ex]
k_{\mathrm{z16\_dead}} &= 0 \\[1ex]
\mathrm{hmgb1}_{\mathrm{z16\_cell}} &= 0.001 \\[1ex]
\mathrm{hmgb1c}_{\mathrm{z16\_cell}} &= 0 \\[1ex]
\mathrm{bsc}_{\mathrm{z16\_cell}} &= \mathrm{BS}_{\mathrm{cell0}} \\[1ex]
\mathrm{suc}_{\mathrm{z16\_cell}} &= \mathrm{SUC}_{\mathrm{wi}} \cdot \mathrm{WIT} \\[1ex]
\mathrm{fa}_{\mathrm{z16\_cell}} &= \mathrm{FA}_{0} \\[1ex]
\mathrm{glc}_{\mathrm{z17\_cell}} &= \mathrm{glc}_{\mathrm{start}} \\[1ex]
\mathrm{glyc}_{\mathrm{z17\_cell}} &= \mathrm{glyc}_{\mathrm{start}} \\[1ex]
\mathrm{pyr}_{\mathrm{z17\_cell}} &= \mathrm{pyr}_{\mathrm{start}} \\[1ex]
\mathrm{lac}_{\mathrm{z17\_cell}} &= \mathrm{lac}_{\mathrm{start}} \\[1ex]
\mathrm{atp}_{\mathrm{z17\_cell}} &= \mathrm{atp}_{\mathrm{start}} \\[1ex]
\mathrm{adp}_{\mathrm{z17\_cell}} &= \mathrm{adp}_{\mathrm{start}} \\[1ex]
\mathrm{nad}_{\mathrm{z17\_cell}} &= \mathrm{nad}_{\mathrm{start}} \\[1ex]
\mathrm{nadh}_{\mathrm{z17\_cell}} &= \mathrm{nadh}_{\mathrm{start}} \\[1ex]
\mathrm{nadp}_{\mathrm{z17\_cell}} &= \mathrm{nadp}_{\mathrm{start}} \\[1ex]
\mathrm{nadph}_{\mathrm{z17\_cell}} &= \mathrm{nadph}_{\mathrm{start}} \\[1ex]
\mathrm{ros}_{\mathrm{z17\_cell}} &= \mathrm{ros}_{\mathrm{start}} \\[1ex]
\mathrm{gsh}_{\mathrm{z17\_cell}} &= \mathrm{gsh}_{\mathrm{start}} \\[1ex]
\mathrm{gssg}_{\mathrm{z17\_cell}} &= \mathrm{gssg}_{\mathrm{start}} \\[1ex]
k_{\mathrm{z17\_cell}} &= K_{\mathrm{content}} \\[1ex]
\mathrm{alt}_{\mathrm{z17\_cell}} &= \mathrm{ALT}_{\mathrm{content}} \\[1ex]
\mathrm{ast}_{\mathrm{z17\_cell}} &= \mathrm{AST}_{\mathrm{content}} \\[1ex]
\mathrm{ldh}_{\mathrm{z17\_cell}} &= \mathrm{LDH}_{\mathrm{content}} \\[1ex]
\mathrm{alt}_{\mathrm{z17\_dead}} &= 0 \\[1ex]
\mathrm{ast}_{\mathrm{z17\_dead}} &= 0 \\[1ex]
\mathrm{ldh}_{\mathrm{z17\_dead}} &= 0 \\[1ex]
k_{\mathrm{z17\_dead}} &= 0 \\[1ex]
\mathrm{hmgb1}_{\mathrm{z17\_cell}} &= 0.001 \\[1ex]
\mathrm{hmgb1c}_{\mathrm{z17\_cell}} &= 0 \\[1ex]
\mathrm{bsc}_{\mathrm{z17\_cell}} &= \mathrm{BS}_{\mathrm{cell0}} \\[1ex]
\mathrm{suc}_{\mathrm{z17\_cell}} &= \mathrm{SUC}_{\mathrm{wi}} \cdot \mathrm{WIT} \\[1ex]
\mathrm{fa}_{\mathrm{z17\_cell}} &= \mathrm{FA}_{0} \\[1ex]
\mathrm{glc}_{\mathrm{z18\_cell}} &= \mathrm{glc}_{\mathrm{start}} \\[1ex]
\mathrm{glyc}_{\mathrm{z18\_cell}} &= \mathrm{glyc}_{\mathrm{start}} \\[1ex]
\mathrm{pyr}_{\mathrm{z18\_cell}} &= \mathrm{pyr}_{\mathrm{start}} \\[1ex]
\mathrm{lac}_{\mathrm{z18\_cell}} &= \mathrm{lac}_{\mathrm{start}} \\[1ex]
\mathrm{atp}_{\mathrm{z18\_cell}} &= \mathrm{atp}_{\mathrm{start}} \\[1ex]
\mathrm{adp}_{\mathrm{z18\_cell}} &= \mathrm{adp}_{\mathrm{start}} \\[1ex]
\mathrm{nad}_{\mathrm{z18\_cell}} &= \mathrm{nad}_{\mathrm{start}} \\[1ex]
\mathrm{nadh}_{\mathrm{z18\_cell}} &= \mathrm{nadh}_{\mathrm{start}} \\[1ex]
\mathrm{nadp}_{\mathrm{z18\_cell}} &= \mathrm{nadp}_{\mathrm{start}} \\[1ex]
\mathrm{nadph}_{\mathrm{z18\_cell}} &= \mathrm{nadph}_{\mathrm{start}} \\[1ex]
\mathrm{ros}_{\mathrm{z18\_cell}} &= \mathrm{ros}_{\mathrm{start}} \\[1ex]
\mathrm{gsh}_{\mathrm{z18\_cell}} &= \mathrm{gsh}_{\mathrm{start}} \\[1ex]
\mathrm{gssg}_{\mathrm{z18\_cell}} &= \mathrm{gssg}_{\mathrm{start}} \\[1ex]
k_{\mathrm{z18\_cell}} &= K_{\mathrm{content}} \\[1ex]
\mathrm{alt}_{\mathrm{z18\_cell}} &= \mathrm{ALT}_{\mathrm{content}} \\[1ex]
\mathrm{ast}_{\mathrm{z18\_cell}} &= \mathrm{AST}_{\mathrm{content}} \\[1ex]
\mathrm{ldh}_{\mathrm{z18\_cell}} &= \mathrm{LDH}_{\mathrm{content}} \\[1ex]
\mathrm{alt}_{\mathrm{z18\_dead}} &= 0 \\[1ex]
\mathrm{ast}_{\mathrm{z18\_dead}} &= 0 \\[1ex]
\mathrm{ldh}_{\mathrm{z18\_dead}} &= 0 \\[1ex]
k_{\mathrm{z18\_dead}} &= 0 \\[1ex]
\mathrm{hmgb1}_{\mathrm{z18\_cell}} &= 0.001 \\[1ex]
\mathrm{hmgb1c}_{\mathrm{z18\_cell}} &= 0 \\[1ex]
\mathrm{bsc}_{\mathrm{z18\_cell}} &= \mathrm{BS}_{\mathrm{cell0}} \\[1ex]
\mathrm{suc}_{\mathrm{z18\_cell}} &= \mathrm{SUC}_{\mathrm{wi}} \cdot \mathrm{WIT} \\[1ex]
\mathrm{fa}_{\mathrm{z18\_cell}} &= \mathrm{FA}_{0} \\[1ex]
\mathrm{glc}_{\mathrm{z19\_cell}} &= \mathrm{glc}_{\mathrm{start}} \\[1ex]
\mathrm{glyc}_{\mathrm{z19\_cell}} &= \mathrm{glyc}_{\mathrm{start}} \\[1ex]
\mathrm{pyr}_{\mathrm{z19\_cell}} &= \mathrm{pyr}_{\mathrm{start}} \\[1ex]
\mathrm{lac}_{\mathrm{z19\_cell}} &= \mathrm{lac}_{\mathrm{start}} \\[1ex]
\mathrm{atp}_{\mathrm{z19\_cell}} &= \mathrm{atp}_{\mathrm{start}} \\[1ex]
\mathrm{adp}_{\mathrm{z19\_cell}} &= \mathrm{adp}_{\mathrm{start}} \\[1ex]
\mathrm{nad}_{\mathrm{z19\_cell}} &= \mathrm{nad}_{\mathrm{start}} \\[1ex]
\mathrm{nadh}_{\mathrm{z19\_cell}} &= \mathrm{nadh}_{\mathrm{start}} \\[1ex]
\mathrm{nadp}_{\mathrm{z19\_cell}} &= \mathrm{nadp}_{\mathrm{start}} \\[1ex]
\mathrm{nadph}_{\mathrm{z19\_cell}} &= \mathrm{nadph}_{\mathrm{start}} \\[1ex]
\mathrm{ros}_{\mathrm{z19\_cell}} &= \mathrm{ros}_{\mathrm{start}} \\[1ex]
\mathrm{gsh}_{\mathrm{z19\_cell}} &= \mathrm{gsh}_{\mathrm{start}} \\[1ex]
\mathrm{gssg}_{\mathrm{z19\_cell}} &= \mathrm{gssg}_{\mathrm{start}} \\[1ex]
k_{\mathrm{z19\_cell}} &= K_{\mathrm{content}} \\[1ex]
\mathrm{alt}_{\mathrm{z19\_cell}} &= \mathrm{ALT}_{\mathrm{content}} \\[1ex]
\mathrm{ast}_{\mathrm{z19\_cell}} &= \mathrm{AST}_{\mathrm{content}} \\[1ex]
\mathrm{ldh}_{\mathrm{z19\_cell}} &= \mathrm{LDH}_{\mathrm{content}} \\[1ex]
\mathrm{alt}_{\mathrm{z19\_dead}} &= 0 \\[1ex]
\mathrm{ast}_{\mathrm{z19\_dead}} &= 0 \\[1ex]
\mathrm{ldh}_{\mathrm{z19\_dead}} &= 0 \\[1ex]
k_{\mathrm{z19\_dead}} &= 0 \\[1ex]
\mathrm{hmgb1}_{\mathrm{z19\_cell}} &= 0.001 \\[1ex]
\mathrm{hmgb1c}_{\mathrm{z19\_cell}} &= 0 \\[1ex]
\mathrm{bsc}_{\mathrm{z19\_cell}} &= \mathrm{BS}_{\mathrm{cell0}} \\[1ex]
\mathrm{suc}_{\mathrm{z19\_cell}} &= \mathrm{SUC}_{\mathrm{wi}} \cdot \mathrm{WIT} \\[1ex]
\mathrm{fa}_{\mathrm{z19\_cell}} &= \mathrm{FA}_{0} \\[1ex]
\mathrm{glc}_{\mathrm{z20\_cell}} &= \mathrm{glc}_{\mathrm{start}} \\[1ex]
\mathrm{glyc}_{\mathrm{z20\_cell}} &= \mathrm{glyc}_{\mathrm{start}} \\[1ex]
\mathrm{pyr}_{\mathrm{z20\_cell}} &= \mathrm{pyr}_{\mathrm{start}} \\[1ex]
\mathrm{lac}_{\mathrm{z20\_cell}} &= \mathrm{lac}_{\mathrm{start}} \\[1ex]
\mathrm{atp}_{\mathrm{z20\_cell}} &= \mathrm{atp}_{\mathrm{start}} \\[1ex]
\mathrm{adp}_{\mathrm{z20\_cell}} &= \mathrm{adp}_{\mathrm{start}} \\[1ex]
\mathrm{nad}_{\mathrm{z20\_cell}} &= \mathrm{nad}_{\mathrm{start}} \\[1ex]
\mathrm{nadh}_{\mathrm{z20\_cell}} &= \mathrm{nadh}_{\mathrm{start}} \\[1ex]
\mathrm{nadp}_{\mathrm{z20\_cell}} &= \mathrm{nadp}_{\mathrm{start}} \\[1ex]
\mathrm{nadph}_{\mathrm{z20\_cell}} &= \mathrm{nadph}_{\mathrm{start}} \\[1ex]
\mathrm{ros}_{\mathrm{z20\_cell}} &= \mathrm{ros}_{\mathrm{start}} \\[1ex]
\mathrm{gsh}_{\mathrm{z20\_cell}} &= \mathrm{gsh}_{\mathrm{start}} \\[1ex]
\mathrm{gssg}_{\mathrm{z20\_cell}} &= \mathrm{gssg}_{\mathrm{start}} \\[1ex]
k_{\mathrm{z20\_cell}} &= K_{\mathrm{content}} \\[1ex]
\mathrm{alt}_{\mathrm{z20\_cell}} &= \mathrm{ALT}_{\mathrm{content}} \\[1ex]
\mathrm{ast}_{\mathrm{z20\_cell}} &= \mathrm{AST}_{\mathrm{content}} \\[1ex]
\mathrm{ldh}_{\mathrm{z20\_cell}} &= \mathrm{LDH}_{\mathrm{content}} \\[1ex]
\mathrm{alt}_{\mathrm{z20\_dead}} &= 0 \\[1ex]
\mathrm{ast}_{\mathrm{z20\_dead}} &= 0 \\[1ex]
\mathrm{ldh}_{\mathrm{z20\_dead}} &= 0 \\[1ex]
k_{\mathrm{z20\_dead}} &= 0 \\[1ex]
\mathrm{hmgb1}_{\mathrm{z20\_cell}} &= 0.001 \\[1ex]
\mathrm{hmgb1c}_{\mathrm{z20\_cell}} &= 0 \\[1ex]
\mathrm{bsc}_{\mathrm{z20\_cell}} &= \mathrm{BS}_{\mathrm{cell0}} \\[1ex]
\mathrm{suc}_{\mathrm{z20\_cell}} &= \mathrm{SUC}_{\mathrm{wi}} \cdot \mathrm{WIT} \\[1ex]
\mathrm{fa}_{\mathrm{z20\_cell}} &= \mathrm{FA}_{0} \\[1ex]
f_{\mathrm{T}} &= \exp\mathopen{}\left(\frac{\mathrm{Ea}}{R_{\mathrm{gas}}} \cdot \mathopen{}\left(\frac{1}{T_{\mathrm{ref}} + 273.15} - \frac{1}{T + 273.15}\right)\right) \\[1ex]
\alpha_{\mathrm{o2}} &= \alpha_{\mathrm{o2\_ref}} \cdot \exp\mathopen{}\left(k_{\mathrm{alpha\_o2}} \cdot \mathopen{}\left(T - T_{\mathrm{alpha\_o2}}\right)\right) \\[1ex]
h_{\mathrm{fresh}} &= 10^{3 - \mathrm{pH}_{\mathrm{fresh}}} \cdot 1 \\[1ex]
h_{\mathrm{res}} &= h_{\mathrm{fresh}} \\[1ex]
\mathrm{co2}_{\mathrm{res}} &= \frac{h_{\mathrm{res}} \cdot \mathrm{hco3}_{\mathrm{res}}}{\mathrm{Ka}_{\mathrm{hco3}}} \\[1ex]
h_{\mathrm{in}} &= h_{\mathrm{fresh}} \\[1ex]
\mathrm{co2}_{\mathrm{in}} &= \frac{h_{\mathrm{in}} \cdot \mathrm{hco3}_{\mathrm{in}}}{\mathrm{Ka}_{\mathrm{hco3}}} \\[1ex]
h_{\mathrm{out}} &= h_{\mathrm{fresh}} \\[1ex]
\mathrm{co2}_{\mathrm{out}} &= \frac{h_{\mathrm{out}} \cdot \mathrm{hco3}_{\mathrm{out}}}{\mathrm{Ka}_{\mathrm{hco3}}} \\[1ex]
h_{\mathrm{vas\_z1}} &= h_{\mathrm{fresh}} \\[1ex]
\mathrm{co2}_{\mathrm{vas\_z1}} &= \frac{h_{\mathrm{vas\_z1}} \cdot \mathrm{hco3}_{\mathrm{vas\_z1}}}{\mathrm{Ka}_{\mathrm{hco3}}} \\[1ex]
h_{\mathrm{vas\_z2}} &= h_{\mathrm{fresh}} \\[1ex]
\mathrm{co2}_{\mathrm{vas\_z2}} &= \frac{h_{\mathrm{vas\_z2}} \cdot \mathrm{hco3}_{\mathrm{vas\_z2}}}{\mathrm{Ka}_{\mathrm{hco3}}} \\[1ex]
h_{\mathrm{vas\_z3}} &= h_{\mathrm{fresh}} \\[1ex]
\mathrm{co2}_{\mathrm{vas\_z3}} &= \frac{h_{\mathrm{vas\_z3}} \cdot \mathrm{hco3}_{\mathrm{vas\_z3}}}{\mathrm{Ka}_{\mathrm{hco3}}} \\[1ex]
h_{\mathrm{vas\_z4}} &= h_{\mathrm{fresh}} \\[1ex]
\mathrm{co2}_{\mathrm{vas\_z4}} &= \frac{h_{\mathrm{vas\_z4}} \cdot \mathrm{hco3}_{\mathrm{vas\_z4}}}{\mathrm{Ka}_{\mathrm{hco3}}} \\[1ex]
h_{\mathrm{vas\_z5}} &= h_{\mathrm{fresh}} \\[1ex]
\mathrm{co2}_{\mathrm{vas\_z5}} &= \frac{h_{\mathrm{vas\_z5}} \cdot \mathrm{hco3}_{\mathrm{vas\_z5}}}{\mathrm{Ka}_{\mathrm{hco3}}} \\[1ex]
h_{\mathrm{vas\_z6}} &= h_{\mathrm{fresh}} \\[1ex]
\mathrm{co2}_{\mathrm{vas\_z6}} &= \frac{h_{\mathrm{vas\_z6}} \cdot \mathrm{hco3}_{\mathrm{vas\_z6}}}{\mathrm{Ka}_{\mathrm{hco3}}} \\[1ex]
h_{\mathrm{vas\_z7}} &= h_{\mathrm{fresh}} \\[1ex]
\mathrm{co2}_{\mathrm{vas\_z7}} &= \frac{h_{\mathrm{vas\_z7}} \cdot \mathrm{hco3}_{\mathrm{vas\_z7}}}{\mathrm{Ka}_{\mathrm{hco3}}} \\[1ex]
h_{\mathrm{vas\_z8}} &= h_{\mathrm{fresh}} \\[1ex]
\mathrm{co2}_{\mathrm{vas\_z8}} &= \frac{h_{\mathrm{vas\_z8}} \cdot \mathrm{hco3}_{\mathrm{vas\_z8}}}{\mathrm{Ka}_{\mathrm{hco3}}} \\[1ex]
h_{\mathrm{vas\_z9}} &= h_{\mathrm{fresh}} \\[1ex]
\mathrm{co2}_{\mathrm{vas\_z9}} &= \frac{h_{\mathrm{vas\_z9}} \cdot \mathrm{hco3}_{\mathrm{vas\_z9}}}{\mathrm{Ka}_{\mathrm{hco3}}} \\[1ex]
h_{\mathrm{vas\_z10}} &= h_{\mathrm{fresh}} \\[1ex]
\mathrm{co2}_{\mathrm{vas\_z10}} &= \frac{h_{\mathrm{vas\_z10}} \cdot \mathrm{hco3}_{\mathrm{vas\_z10}}}{\mathrm{Ka}_{\mathrm{hco3}}} \\[1ex]
h_{\mathrm{vas\_z11}} &= h_{\mathrm{fresh}} \\[1ex]
\mathrm{co2}_{\mathrm{vas\_z11}} &= \frac{h_{\mathrm{vas\_z11}} \cdot \mathrm{hco3}_{\mathrm{vas\_z11}}}{\mathrm{Ka}_{\mathrm{hco3}}} \\[1ex]
h_{\mathrm{vas\_z12}} &= h_{\mathrm{fresh}} \\[1ex]
\mathrm{co2}_{\mathrm{vas\_z12}} &= \frac{h_{\mathrm{vas\_z12}} \cdot \mathrm{hco3}_{\mathrm{vas\_z12}}}{\mathrm{Ka}_{\mathrm{hco3}}} \\[1ex]
h_{\mathrm{vas\_z13}} &= h_{\mathrm{fresh}} \\[1ex]
\mathrm{co2}_{\mathrm{vas\_z13}} &= \frac{h_{\mathrm{vas\_z13}} \cdot \mathrm{hco3}_{\mathrm{vas\_z13}}}{\mathrm{Ka}_{\mathrm{hco3}}} \\[1ex]
h_{\mathrm{vas\_z14}} &= h_{\mathrm{fresh}} \\[1ex]
\mathrm{co2}_{\mathrm{vas\_z14}} &= \frac{h_{\mathrm{vas\_z14}} \cdot \mathrm{hco3}_{\mathrm{vas\_z14}}}{\mathrm{Ka}_{\mathrm{hco3}}} \\[1ex]
h_{\mathrm{vas\_z15}} &= h_{\mathrm{fresh}} \\[1ex]
\mathrm{co2}_{\mathrm{vas\_z15}} &= \frac{h_{\mathrm{vas\_z15}} \cdot \mathrm{hco3}_{\mathrm{vas\_z15}}}{\mathrm{Ka}_{\mathrm{hco3}}} \\[1ex]
h_{\mathrm{vas\_z16}} &= h_{\mathrm{fresh}} \\[1ex]
\mathrm{co2}_{\mathrm{vas\_z16}} &= \frac{h_{\mathrm{vas\_z16}} \cdot \mathrm{hco3}_{\mathrm{vas\_z16}}}{\mathrm{Ka}_{\mathrm{hco3}}} \\[1ex]
h_{\mathrm{vas\_z17}} &= h_{\mathrm{fresh}} \\[1ex]
\mathrm{co2}_{\mathrm{vas\_z17}} &= \frac{h_{\mathrm{vas\_z17}} \cdot \mathrm{hco3}_{\mathrm{vas\_z17}}}{\mathrm{Ka}_{\mathrm{hco3}}} \\[1ex]
h_{\mathrm{vas\_z18}} &= h_{\mathrm{fresh}} \\[1ex]
\mathrm{co2}_{\mathrm{vas\_z18}} &= \frac{h_{\mathrm{vas\_z18}} \cdot \mathrm{hco3}_{\mathrm{vas\_z18}}}{\mathrm{Ka}_{\mathrm{hco3}}} \\[1ex]
h_{\mathrm{vas\_z19}} &= h_{\mathrm{fresh}} \\[1ex]
\mathrm{co2}_{\mathrm{vas\_z19}} &= \frac{h_{\mathrm{vas\_z19}} \cdot \mathrm{hco3}_{\mathrm{vas\_z19}}}{\mathrm{Ka}_{\mathrm{hco3}}} \\[1ex]
h_{\mathrm{vas\_z20}} &= h_{\mathrm{fresh}} \\[1ex]
\mathrm{co2}_{\mathrm{vas\_z20}} &= \frac{h_{\mathrm{vas\_z20}} \cdot \mathrm{hco3}_{\mathrm{vas\_z20}}}{\mathrm{Ka}_{\mathrm{hco3}}} \\[1ex]
\mathrm{co2}_{\mathrm{fresh}} &= \frac{h_{\mathrm{fresh}} \cdot \mathrm{hco3}_{\mathrm{fresh}}}{\mathrm{Ka}_{\mathrm{hco3}}} \\[1ex]
\mathrm{o2}_{\mathrm{fresh}} &= \alpha_{\mathrm{o2}} \cdot \mathrm{pO2}_{\mathrm{target}} \\[1ex]
\mathrm{o2}_{\mathrm{res}} &= \mathrm{o2}_{\mathrm{fresh}} \\[1ex]
\mathrm{o2}_{\mathrm{in}} &= \mathrm{o2}_{\mathrm{fresh}} \\[1ex]
\mathrm{o2}_{\mathrm{out}} &= \mathrm{o2}_{\mathrm{fresh}} \\[1ex]
\mathrm{o2}_{\mathrm{vas\_z1}} &= \mathrm{o2}_{\mathrm{fresh}} \\[1ex]
\mathrm{o2}_{\mathrm{vas\_z2}} &= \mathrm{o2}_{\mathrm{fresh}} \\[1ex]
\mathrm{o2}_{\mathrm{vas\_z3}} &= \mathrm{o2}_{\mathrm{fresh}} \\[1ex]
\mathrm{o2}_{\mathrm{vas\_z4}} &= \mathrm{o2}_{\mathrm{fresh}} \\[1ex]
\mathrm{o2}_{\mathrm{vas\_z5}} &= \mathrm{o2}_{\mathrm{fresh}} \\[1ex]
\mathrm{o2}_{\mathrm{vas\_z6}} &= \mathrm{o2}_{\mathrm{fresh}} \\[1ex]
\mathrm{o2}_{\mathrm{vas\_z7}} &= \mathrm{o2}_{\mathrm{fresh}} \\[1ex]
\mathrm{o2}_{\mathrm{vas\_z8}} &= \mathrm{o2}_{\mathrm{fresh}} \\[1ex]
\mathrm{o2}_{\mathrm{vas\_z9}} &= \mathrm{o2}_{\mathrm{fresh}} \\[1ex]
\mathrm{o2}_{\mathrm{vas\_z10}} &= \mathrm{o2}_{\mathrm{fresh}} \\[1ex]
\mathrm{o2}_{\mathrm{vas\_z11}} &= \mathrm{o2}_{\mathrm{fresh}} \\[1ex]
\mathrm{o2}_{\mathrm{vas\_z12}} &= \mathrm{o2}_{\mathrm{fresh}} \\[1ex]
\mathrm{o2}_{\mathrm{vas\_z13}} &= \mathrm{o2}_{\mathrm{fresh}} \\[1ex]
\mathrm{o2}_{\mathrm{vas\_z14}} &= \mathrm{o2}_{\mathrm{fresh}} \\[1ex]
\mathrm{o2}_{\mathrm{vas\_z15}} &= \mathrm{o2}_{\mathrm{fresh}} \\[1ex]
\mathrm{o2}_{\mathrm{vas\_z16}} &= \mathrm{o2}_{\mathrm{fresh}} \\[1ex]
\mathrm{o2}_{\mathrm{vas\_z17}} &= \mathrm{o2}_{\mathrm{fresh}} \\[1ex]
\mathrm{o2}_{\mathrm{vas\_z18}} &= \mathrm{o2}_{\mathrm{fresh}} \\[1ex]
\mathrm{o2}_{\mathrm{vas\_z19}} &= \mathrm{o2}_{\mathrm{fresh}} \\[1ex]
\mathrm{o2}_{\mathrm{vas\_z20}} &= \mathrm{o2}_{\mathrm{fresh}} \\[1ex]
V_{\mathrm{li}} &= \frac{M_{\mathrm{li}}}{\rho_{\mathrm{li}}} \\[1ex]
\mathrm{o2}_{\mathrm{start}} &= K_{\mathrm{O2}} \cdot \mathrm{o2}_{\mathrm{fresh}} \\[1ex]
\mathrm{o2}_{\mathrm{z1\_cell}} &= \mathrm{o2}_{\mathrm{start}} \\[1ex]
\mathrm{o2}_{\mathrm{z2\_cell}} &= \mathrm{o2}_{\mathrm{start}} \\[1ex]
\mathrm{o2}_{\mathrm{z3\_cell}} &= \mathrm{o2}_{\mathrm{start}} \\[1ex]
\mathrm{o2}_{\mathrm{z4\_cell}} &= \mathrm{o2}_{\mathrm{start}} \\[1ex]
\mathrm{o2}_{\mathrm{z5\_cell}} &= \mathrm{o2}_{\mathrm{start}} \\[1ex]
\mathrm{o2}_{\mathrm{z6\_cell}} &= \mathrm{o2}_{\mathrm{start}} \\[1ex]
\mathrm{o2}_{\mathrm{z7\_cell}} &= \mathrm{o2}_{\mathrm{start}} \\[1ex]
\mathrm{o2}_{\mathrm{z8\_cell}} &= \mathrm{o2}_{\mathrm{start}} \\[1ex]
\mathrm{o2}_{\mathrm{z9\_cell}} &= \mathrm{o2}_{\mathrm{start}} \\[1ex]
\mathrm{o2}_{\mathrm{z10\_cell}} &= \mathrm{o2}_{\mathrm{start}} \\[1ex]
\mathrm{o2}_{\mathrm{z11\_cell}} &= \mathrm{o2}_{\mathrm{start}} \\[1ex]
\mathrm{o2}_{\mathrm{z12\_cell}} &= \mathrm{o2}_{\mathrm{start}} \\[1ex]
\mathrm{o2}_{\mathrm{z13\_cell}} &= \mathrm{o2}_{\mathrm{start}} \\[1ex]
\mathrm{o2}_{\mathrm{z14\_cell}} &= \mathrm{o2}_{\mathrm{start}} \\[1ex]
\mathrm{o2}_{\mathrm{z15\_cell}} &= \mathrm{o2}_{\mathrm{start}} \\[1ex]
\mathrm{o2}_{\mathrm{z16\_cell}} &= \mathrm{o2}_{\mathrm{start}} \\[1ex]
\mathrm{o2}_{\mathrm{z17\_cell}} &= \mathrm{o2}_{\mathrm{start}} \\[1ex]
\mathrm{o2}_{\mathrm{z18\_cell}} &= \mathrm{o2}_{\mathrm{start}} \\[1ex]
\mathrm{o2}_{\mathrm{z19\_cell}} &= \mathrm{o2}_{\mathrm{start}} \\[1ex]
\mathrm{o2}_{\mathrm{z20\_cell}} &= \mathrm{o2}_{\mathrm{start}} \\[1ex]
\mathrm{M01}_{\mathrm{\_f\_T}} &= \exp\mathopen{}\left(\frac{\mathrm{Ea}}{R_{\mathrm{gas}}} \cdot \mathopen{}\left(\frac{1}{T_{\mathrm{ref}} + 273.15} - \frac{1}{T + 273.15}\right)\right) \\[1ex]
f_{\mathrm{alive\_z1}} &= f_{\mathrm{alive\_start}} \\[1ex]
\mathrm{Vbile}_{\mathrm{z1}} &= 0 \\[1ex]
\mathrm{dmg}_{\mathrm{z1}} &= 0 \\[1ex]
\mathrm{rep}_{\mathrm{z1}} &= 1 + \frac{\mathrm{REP}_{\mathrm{wi}} \cdot \mathrm{WIT}}{\mathrm{WI}_{\mathrm{ref}}} \\[1ex]
\mathrm{M02}_{\mathrm{\_f\_T}} &= \exp\mathopen{}\left(\frac{\mathrm{Ea}}{R_{\mathrm{gas}}} \cdot \mathopen{}\left(\frac{1}{T_{\mathrm{ref}} + 273.15} - \frac{1}{T + 273.15}\right)\right) \\[1ex]
f_{\mathrm{alive\_z2}} &= f_{\mathrm{alive\_start}} \\[1ex]
\mathrm{Vbile}_{\mathrm{z2}} &= 0 \\[1ex]
\mathrm{dmg}_{\mathrm{z2}} &= 0 \\[1ex]
\mathrm{rep}_{\mathrm{z2}} &= 1 + \frac{\mathrm{REP}_{\mathrm{wi}} \cdot \mathrm{WIT}}{\mathrm{WI}_{\mathrm{ref}}} \\[1ex]
\mathrm{M03}_{\mathrm{\_f\_T}} &= \exp\mathopen{}\left(\frac{\mathrm{Ea}}{R_{\mathrm{gas}}} \cdot \mathopen{}\left(\frac{1}{T_{\mathrm{ref}} + 273.15} - \frac{1}{T + 273.15}\right)\right) \\[1ex]
f_{\mathrm{alive\_z3}} &= f_{\mathrm{alive\_start}} \\[1ex]
\mathrm{Vbile}_{\mathrm{z3}} &= 0 \\[1ex]
\mathrm{dmg}_{\mathrm{z3}} &= 0 \\[1ex]
\mathrm{rep}_{\mathrm{z3}} &= 1 + \frac{\mathrm{REP}_{\mathrm{wi}} \cdot \mathrm{WIT}}{\mathrm{WI}_{\mathrm{ref}}} \\[1ex]
\mathrm{M04}_{\mathrm{\_f\_T}} &= \exp\mathopen{}\left(\frac{\mathrm{Ea}}{R_{\mathrm{gas}}} \cdot \mathopen{}\left(\frac{1}{T_{\mathrm{ref}} + 273.15} - \frac{1}{T + 273.15}\right)\right) \\[1ex]
f_{\mathrm{alive\_z4}} &= f_{\mathrm{alive\_start}} \\[1ex]
\mathrm{Vbile}_{\mathrm{z4}} &= 0 \\[1ex]
\mathrm{dmg}_{\mathrm{z4}} &= 0 \\[1ex]
\mathrm{rep}_{\mathrm{z4}} &= 1 + \frac{\mathrm{REP}_{\mathrm{wi}} \cdot \mathrm{WIT}}{\mathrm{WI}_{\mathrm{ref}}} \\[1ex]
\mathrm{M05}_{\mathrm{\_f\_T}} &= \exp\mathopen{}\left(\frac{\mathrm{Ea}}{R_{\mathrm{gas}}} \cdot \mathopen{}\left(\frac{1}{T_{\mathrm{ref}} + 273.15} - \frac{1}{T + 273.15}\right)\right) \\[1ex]
f_{\mathrm{alive\_z5}} &= f_{\mathrm{alive\_start}} \\[1ex]
\mathrm{Vbile}_{\mathrm{z5}} &= 0 \\[1ex]
\mathrm{dmg}_{\mathrm{z5}} &= 0 \\[1ex]
\mathrm{rep}_{\mathrm{z5}} &= 1 + \frac{\mathrm{REP}_{\mathrm{wi}} \cdot \mathrm{WIT}}{\mathrm{WI}_{\mathrm{ref}}} \\[1ex]
\mathrm{M06}_{\mathrm{\_f\_T}} &= \exp\mathopen{}\left(\frac{\mathrm{Ea}}{R_{\mathrm{gas}}} \cdot \mathopen{}\left(\frac{1}{T_{\mathrm{ref}} + 273.15} - \frac{1}{T + 273.15}\right)\right) \\[1ex]
f_{\mathrm{alive\_z6}} &= f_{\mathrm{alive\_start}} \\[1ex]
\mathrm{Vbile}_{\mathrm{z6}} &= 0 \\[1ex]
\mathrm{dmg}_{\mathrm{z6}} &= 0 \\[1ex]
\mathrm{rep}_{\mathrm{z6}} &= 1 + \frac{\mathrm{REP}_{\mathrm{wi}} \cdot \mathrm{WIT}}{\mathrm{WI}_{\mathrm{ref}}} \\[1ex]
\mathrm{M07}_{\mathrm{\_f\_T}} &= \exp\mathopen{}\left(\frac{\mathrm{Ea}}{R_{\mathrm{gas}}} \cdot \mathopen{}\left(\frac{1}{T_{\mathrm{ref}} + 273.15} - \frac{1}{T + 273.15}\right)\right) \\[1ex]
f_{\mathrm{alive\_z7}} &= f_{\mathrm{alive\_start}} \\[1ex]
\mathrm{Vbile}_{\mathrm{z7}} &= 0 \\[1ex]
\mathrm{dmg}_{\mathrm{z7}} &= 0 \\[1ex]
\mathrm{rep}_{\mathrm{z7}} &= 1 + \frac{\mathrm{REP}_{\mathrm{wi}} \cdot \mathrm{WIT}}{\mathrm{WI}_{\mathrm{ref}}} \\[1ex]
\mathrm{M08}_{\mathrm{\_f\_T}} &= \exp\mathopen{}\left(\frac{\mathrm{Ea}}{R_{\mathrm{gas}}} \cdot \mathopen{}\left(\frac{1}{T_{\mathrm{ref}} + 273.15} - \frac{1}{T + 273.15}\right)\right) \\[1ex]
f_{\mathrm{alive\_z8}} &= f_{\mathrm{alive\_start}} \\[1ex]
\mathrm{Vbile}_{\mathrm{z8}} &= 0 \\[1ex]
\mathrm{dmg}_{\mathrm{z8}} &= 0 \\[1ex]
\mathrm{rep}_{\mathrm{z8}} &= 1 + \frac{\mathrm{REP}_{\mathrm{wi}} \cdot \mathrm{WIT}}{\mathrm{WI}_{\mathrm{ref}}} \\[1ex]
\mathrm{M09}_{\mathrm{\_f\_T}} &= \exp\mathopen{}\left(\frac{\mathrm{Ea}}{R_{\mathrm{gas}}} \cdot \mathopen{}\left(\frac{1}{T_{\mathrm{ref}} + 273.15} - \frac{1}{T + 273.15}\right)\right) \\[1ex]
f_{\mathrm{alive\_z9}} &= f_{\mathrm{alive\_start}} \\[1ex]
\mathrm{Vbile}_{\mathrm{z9}} &= 0 \\[1ex]
\mathrm{dmg}_{\mathrm{z9}} &= 0 \\[1ex]
\mathrm{rep}_{\mathrm{z9}} &= 1 + \frac{\mathrm{REP}_{\mathrm{wi}} \cdot \mathrm{WIT}}{\mathrm{WI}_{\mathrm{ref}}} \\[1ex]
\mathrm{M10}_{\mathrm{\_f\_T}} &= \exp\mathopen{}\left(\frac{\mathrm{Ea}}{R_{\mathrm{gas}}} \cdot \mathopen{}\left(\frac{1}{T_{\mathrm{ref}} + 273.15} - \frac{1}{T + 273.15}\right)\right) \\[1ex]
f_{\mathrm{alive\_z10}} &= f_{\mathrm{alive\_start}} \\[1ex]
\mathrm{Vbile}_{\mathrm{z10}} &= 0 \\[1ex]
\mathrm{dmg}_{\mathrm{z10}} &= 0 \\[1ex]
\mathrm{rep}_{\mathrm{z10}} &= 1 + \frac{\mathrm{REP}_{\mathrm{wi}} \cdot \mathrm{WIT}}{\mathrm{WI}_{\mathrm{ref}}} \\[1ex]
\mathrm{M11}_{\mathrm{\_f\_T}} &= \exp\mathopen{}\left(\frac{\mathrm{Ea}}{R_{\mathrm{gas}}} \cdot \mathopen{}\left(\frac{1}{T_{\mathrm{ref}} + 273.15} - \frac{1}{T + 273.15}\right)\right) \\[1ex]
f_{\mathrm{alive\_z11}} &= f_{\mathrm{alive\_start}} \\[1ex]
\mathrm{Vbile}_{\mathrm{z11}} &= 0 \\[1ex]
\mathrm{dmg}_{\mathrm{z11}} &= 0 \\[1ex]
\mathrm{rep}_{\mathrm{z11}} &= 1 + \frac{\mathrm{REP}_{\mathrm{wi}} \cdot \mathrm{WIT}}{\mathrm{WI}_{\mathrm{ref}}} \\[1ex]
\mathrm{M12}_{\mathrm{\_f\_T}} &= \exp\mathopen{}\left(\frac{\mathrm{Ea}}{R_{\mathrm{gas}}} \cdot \mathopen{}\left(\frac{1}{T_{\mathrm{ref}} + 273.15} - \frac{1}{T + 273.15}\right)\right) \\[1ex]
f_{\mathrm{alive\_z12}} &= f_{\mathrm{alive\_start}} \\[1ex]
\mathrm{Vbile}_{\mathrm{z12}} &= 0 \\[1ex]
\mathrm{dmg}_{\mathrm{z12}} &= 0 \\[1ex]
\mathrm{rep}_{\mathrm{z12}} &= 1 + \frac{\mathrm{REP}_{\mathrm{wi}} \cdot \mathrm{WIT}}{\mathrm{WI}_{\mathrm{ref}}} \\[1ex]
\mathrm{M13}_{\mathrm{\_f\_T}} &= \exp\mathopen{}\left(\frac{\mathrm{Ea}}{R_{\mathrm{gas}}} \cdot \mathopen{}\left(\frac{1}{T_{\mathrm{ref}} + 273.15} - \frac{1}{T + 273.15}\right)\right) \\[1ex]
f_{\mathrm{alive\_z13}} &= f_{\mathrm{alive\_start}} \\[1ex]
\mathrm{Vbile}_{\mathrm{z13}} &= 0 \\[1ex]
\mathrm{dmg}_{\mathrm{z13}} &= 0 \\[1ex]
\mathrm{rep}_{\mathrm{z13}} &= 1 + \frac{\mathrm{REP}_{\mathrm{wi}} \cdot \mathrm{WIT}}{\mathrm{WI}_{\mathrm{ref}}} \\[1ex]
\mathrm{M14}_{\mathrm{\_f\_T}} &= \exp\mathopen{}\left(\frac{\mathrm{Ea}}{R_{\mathrm{gas}}} \cdot \mathopen{}\left(\frac{1}{T_{\mathrm{ref}} + 273.15} - \frac{1}{T + 273.15}\right)\right) \\[1ex]
f_{\mathrm{alive\_z14}} &= f_{\mathrm{alive\_start}} \\[1ex]
\mathrm{Vbile}_{\mathrm{z14}} &= 0 \\[1ex]
\mathrm{dmg}_{\mathrm{z14}} &= 0 \\[1ex]
\mathrm{rep}_{\mathrm{z14}} &= 1 + \frac{\mathrm{REP}_{\mathrm{wi}} \cdot \mathrm{WIT}}{\mathrm{WI}_{\mathrm{ref}}} \\[1ex]
\mathrm{M15}_{\mathrm{\_f\_T}} &= \exp\mathopen{}\left(\frac{\mathrm{Ea}}{R_{\mathrm{gas}}} \cdot \mathopen{}\left(\frac{1}{T_{\mathrm{ref}} + 273.15} - \frac{1}{T + 273.15}\right)\right) \\[1ex]
f_{\mathrm{alive\_z15}} &= f_{\mathrm{alive\_start}} \\[1ex]
\mathrm{Vbile}_{\mathrm{z15}} &= 0 \\[1ex]
\mathrm{dmg}_{\mathrm{z15}} &= 0 \\[1ex]
\mathrm{rep}_{\mathrm{z15}} &= 1 + \frac{\mathrm{REP}_{\mathrm{wi}} \cdot \mathrm{WIT}}{\mathrm{WI}_{\mathrm{ref}}} \\[1ex]
\mathrm{M16}_{\mathrm{\_f\_T}} &= \exp\mathopen{}\left(\frac{\mathrm{Ea}}{R_{\mathrm{gas}}} \cdot \mathopen{}\left(\frac{1}{T_{\mathrm{ref}} + 273.15} - \frac{1}{T + 273.15}\right)\right) \\[1ex]
f_{\mathrm{alive\_z16}} &= f_{\mathrm{alive\_start}} \\[1ex]
\mathrm{Vbile}_{\mathrm{z16}} &= 0 \\[1ex]
\mathrm{dmg}_{\mathrm{z16}} &= 0 \\[1ex]
\mathrm{rep}_{\mathrm{z16}} &= 1 + \frac{\mathrm{REP}_{\mathrm{wi}} \cdot \mathrm{WIT}}{\mathrm{WI}_{\mathrm{ref}}} \\[1ex]
\mathrm{M17}_{\mathrm{\_f\_T}} &= \exp\mathopen{}\left(\frac{\mathrm{Ea}}{R_{\mathrm{gas}}} \cdot \mathopen{}\left(\frac{1}{T_{\mathrm{ref}} + 273.15} - \frac{1}{T + 273.15}\right)\right) \\[1ex]
f_{\mathrm{alive\_z17}} &= f_{\mathrm{alive\_start}} \\[1ex]
\mathrm{Vbile}_{\mathrm{z17}} &= 0 \\[1ex]
\mathrm{dmg}_{\mathrm{z17}} &= 0 \\[1ex]
\mathrm{rep}_{\mathrm{z17}} &= 1 + \frac{\mathrm{REP}_{\mathrm{wi}} \cdot \mathrm{WIT}}{\mathrm{WI}_{\mathrm{ref}}} \\[1ex]
\mathrm{M18}_{\mathrm{\_f\_T}} &= \exp\mathopen{}\left(\frac{\mathrm{Ea}}{R_{\mathrm{gas}}} \cdot \mathopen{}\left(\frac{1}{T_{\mathrm{ref}} + 273.15} - \frac{1}{T + 273.15}\right)\right) \\[1ex]
f_{\mathrm{alive\_z18}} &= f_{\mathrm{alive\_start}} \\[1ex]
\mathrm{Vbile}_{\mathrm{z18}} &= 0 \\[1ex]
\mathrm{dmg}_{\mathrm{z18}} &= 0 \\[1ex]
\mathrm{rep}_{\mathrm{z18}} &= 1 + \frac{\mathrm{REP}_{\mathrm{wi}} \cdot \mathrm{WIT}}{\mathrm{WI}_{\mathrm{ref}}} \\[1ex]
\mathrm{M19}_{\mathrm{\_f\_T}} &= \exp\mathopen{}\left(\frac{\mathrm{Ea}}{R_{\mathrm{gas}}} \cdot \mathopen{}\left(\frac{1}{T_{\mathrm{ref}} + 273.15} - \frac{1}{T + 273.15}\right)\right) \\[1ex]
f_{\mathrm{alive\_z19}} &= f_{\mathrm{alive\_start}} \\[1ex]
\mathrm{Vbile}_{\mathrm{z19}} &= 0 \\[1ex]
\mathrm{dmg}_{\mathrm{z19}} &= 0 \\[1ex]
\mathrm{rep}_{\mathrm{z19}} &= 1 + \frac{\mathrm{REP}_{\mathrm{wi}} \cdot \mathrm{WIT}}{\mathrm{WI}_{\mathrm{ref}}} \\[1ex]
\mathrm{M20}_{\mathrm{\_f\_T}} &= \exp\mathopen{}\left(\frac{\mathrm{Ea}}{R_{\mathrm{gas}}} \cdot \mathopen{}\left(\frac{1}{T_{\mathrm{ref}} + 273.15} - \frac{1}{T + 273.15}\right)\right) \\[1ex]
f_{\mathrm{alive\_z20}} &= f_{\mathrm{alive\_start}} \\[1ex]
\mathrm{Vbile}_{\mathrm{z20}} &= 0 \\[1ex]
\mathrm{dmg}_{\mathrm{z20}} &= 0 \\[1ex]
\mathrm{rep}_{\mathrm{z20}} &= 1 + \frac{\mathrm{REP}_{\mathrm{wi}} \cdot \mathrm{WIT}}{\mathrm{WI}_{\mathrm{ref}}}
\end{aligned}
$$

The assignment rules hold at every time $t$:

$$
\begin{aligned}
\mathrm{pH}_{\mathrm{res}} &= 3 - \log_{10}\mathopen{}\left(\frac{h_{\mathrm{res}}}{1}\right) \\[1ex]
\mathrm{pH}_{\mathrm{in}} &= 3 - \log_{10}\mathopen{}\left(\frac{h_{\mathrm{in}}}{1}\right) \\[1ex]
\mathrm{pH}_{\mathrm{out}} &= 3 - \log_{10}\mathopen{}\left(\frac{h_{\mathrm{out}}}{1}\right) \\[1ex]
Q_{\mathrm{li}} &= Q_{\mathrm{pump}} \\[1ex]
\mathrm{pO2}_{\mathrm{res}} &= \frac{\mathrm{o2}_{\mathrm{res}}}{\alpha_{\mathrm{o2}}} \\[1ex]
\mathrm{pCO2}_{\mathrm{res}} &= \frac{\mathrm{co2}_{\mathrm{res}}}{\alpha_{\mathrm{co2}}} \\[1ex]
\mathrm{alt}_{\mathrm{act\_res}} &= \mathrm{alt}_{\mathrm{res}} \cdot a_{\mathrm{alt}} \\[1ex]
\mathrm{ast}_{\mathrm{act\_res}} &= \mathrm{ast}_{\mathrm{res}} \cdot a_{\mathrm{ast}} \\[1ex]
\mathrm{ldh}_{\mathrm{act\_res}} &= \mathrm{ldh}_{\mathrm{res}} \cdot a_{\mathrm{ldh}} \\[1ex]
\mathrm{pO2}_{\mathrm{in}} &= \frac{\mathrm{o2}_{\mathrm{in}}}{\alpha_{\mathrm{o2}}} \\[1ex]
\mathrm{pCO2}_{\mathrm{in}} &= \frac{\mathrm{co2}_{\mathrm{in}}}{\alpha_{\mathrm{co2}}} \\[1ex]
\mathrm{alt}_{\mathrm{act\_in}} &= \mathrm{alt}_{\mathrm{in}} \cdot a_{\mathrm{alt}} \\[1ex]
\mathrm{ast}_{\mathrm{act\_in}} &= \mathrm{ast}_{\mathrm{in}} \cdot a_{\mathrm{ast}} \\[1ex]
\mathrm{ldh}_{\mathrm{act\_in}} &= \mathrm{ldh}_{\mathrm{in}} \cdot a_{\mathrm{ldh}} \\[1ex]
\mathrm{pO2}_{\mathrm{z1}} &= \frac{\mathrm{o2}_{\mathrm{vas\_z1}}}{\alpha_{\mathrm{o2}}} \\[1ex]
\mathrm{pCO2}_{\mathrm{z1}} &= \frac{\mathrm{co2}_{\mathrm{vas\_z1}}}{\alpha_{\mathrm{co2}}} \\[1ex]
\mathrm{alt}_{\mathrm{act\_z1}} &= \mathrm{alt}_{\mathrm{vas\_z1}} \cdot a_{\mathrm{alt}} \\[1ex]
\mathrm{ast}_{\mathrm{act\_z1}} &= \mathrm{ast}_{\mathrm{vas\_z1}} \cdot a_{\mathrm{ast}} \\[1ex]
\mathrm{ldh}_{\mathrm{act\_z1}} &= \mathrm{ldh}_{\mathrm{vas\_z1}} \cdot a_{\mathrm{ldh}} \\[1ex]
\mathrm{pO2}_{\mathrm{z2}} &= \frac{\mathrm{o2}_{\mathrm{vas\_z2}}}{\alpha_{\mathrm{o2}}} \\[1ex]
\mathrm{pCO2}_{\mathrm{z2}} &= \frac{\mathrm{co2}_{\mathrm{vas\_z2}}}{\alpha_{\mathrm{co2}}} \\[1ex]
\mathrm{alt}_{\mathrm{act\_z2}} &= \mathrm{alt}_{\mathrm{vas\_z2}} \cdot a_{\mathrm{alt}} \\[1ex]
\mathrm{ast}_{\mathrm{act\_z2}} &= \mathrm{ast}_{\mathrm{vas\_z2}} \cdot a_{\mathrm{ast}} \\[1ex]
\mathrm{ldh}_{\mathrm{act\_z2}} &= \mathrm{ldh}_{\mathrm{vas\_z2}} \cdot a_{\mathrm{ldh}} \\[1ex]
\mathrm{pO2}_{\mathrm{z3}} &= \frac{\mathrm{o2}_{\mathrm{vas\_z3}}}{\alpha_{\mathrm{o2}}} \\[1ex]
\mathrm{pCO2}_{\mathrm{z3}} &= \frac{\mathrm{co2}_{\mathrm{vas\_z3}}}{\alpha_{\mathrm{co2}}} \\[1ex]
\mathrm{alt}_{\mathrm{act\_z3}} &= \mathrm{alt}_{\mathrm{vas\_z3}} \cdot a_{\mathrm{alt}} \\[1ex]
\mathrm{ast}_{\mathrm{act\_z3}} &= \mathrm{ast}_{\mathrm{vas\_z3}} \cdot a_{\mathrm{ast}} \\[1ex]
\mathrm{ldh}_{\mathrm{act\_z3}} &= \mathrm{ldh}_{\mathrm{vas\_z3}} \cdot a_{\mathrm{ldh}} \\[1ex]
\mathrm{pO2}_{\mathrm{z4}} &= \frac{\mathrm{o2}_{\mathrm{vas\_z4}}}{\alpha_{\mathrm{o2}}} \\[1ex]
\mathrm{pCO2}_{\mathrm{z4}} &= \frac{\mathrm{co2}_{\mathrm{vas\_z4}}}{\alpha_{\mathrm{co2}}} \\[1ex]
\mathrm{alt}_{\mathrm{act\_z4}} &= \mathrm{alt}_{\mathrm{vas\_z4}} \cdot a_{\mathrm{alt}} \\[1ex]
\mathrm{ast}_{\mathrm{act\_z4}} &= \mathrm{ast}_{\mathrm{vas\_z4}} \cdot a_{\mathrm{ast}} \\[1ex]
\mathrm{ldh}_{\mathrm{act\_z4}} &= \mathrm{ldh}_{\mathrm{vas\_z4}} \cdot a_{\mathrm{ldh}} \\[1ex]
\mathrm{pO2}_{\mathrm{z5}} &= \frac{\mathrm{o2}_{\mathrm{vas\_z5}}}{\alpha_{\mathrm{o2}}} \\[1ex]
\mathrm{pCO2}_{\mathrm{z5}} &= \frac{\mathrm{co2}_{\mathrm{vas\_z5}}}{\alpha_{\mathrm{co2}}} \\[1ex]
\mathrm{alt}_{\mathrm{act\_z5}} &= \mathrm{alt}_{\mathrm{vas\_z5}} \cdot a_{\mathrm{alt}} \\[1ex]
\mathrm{ast}_{\mathrm{act\_z5}} &= \mathrm{ast}_{\mathrm{vas\_z5}} \cdot a_{\mathrm{ast}} \\[1ex]
\mathrm{ldh}_{\mathrm{act\_z5}} &= \mathrm{ldh}_{\mathrm{vas\_z5}} \cdot a_{\mathrm{ldh}} \\[1ex]
\mathrm{pO2}_{\mathrm{z6}} &= \frac{\mathrm{o2}_{\mathrm{vas\_z6}}}{\alpha_{\mathrm{o2}}} \\[1ex]
\mathrm{pCO2}_{\mathrm{z6}} &= \frac{\mathrm{co2}_{\mathrm{vas\_z6}}}{\alpha_{\mathrm{co2}}} \\[1ex]
\mathrm{alt}_{\mathrm{act\_z6}} &= \mathrm{alt}_{\mathrm{vas\_z6}} \cdot a_{\mathrm{alt}} \\[1ex]
\mathrm{ast}_{\mathrm{act\_z6}} &= \mathrm{ast}_{\mathrm{vas\_z6}} \cdot a_{\mathrm{ast}} \\[1ex]
\mathrm{ldh}_{\mathrm{act\_z6}} &= \mathrm{ldh}_{\mathrm{vas\_z6}} \cdot a_{\mathrm{ldh}} \\[1ex]
\mathrm{pO2}_{\mathrm{z7}} &= \frac{\mathrm{o2}_{\mathrm{vas\_z7}}}{\alpha_{\mathrm{o2}}} \\[1ex]
\mathrm{pCO2}_{\mathrm{z7}} &= \frac{\mathrm{co2}_{\mathrm{vas\_z7}}}{\alpha_{\mathrm{co2}}} \\[1ex]
\mathrm{alt}_{\mathrm{act\_z7}} &= \mathrm{alt}_{\mathrm{vas\_z7}} \cdot a_{\mathrm{alt}} \\[1ex]
\mathrm{ast}_{\mathrm{act\_z7}} &= \mathrm{ast}_{\mathrm{vas\_z7}} \cdot a_{\mathrm{ast}} \\[1ex]
\mathrm{ldh}_{\mathrm{act\_z7}} &= \mathrm{ldh}_{\mathrm{vas\_z7}} \cdot a_{\mathrm{ldh}} \\[1ex]
\mathrm{pO2}_{\mathrm{z8}} &= \frac{\mathrm{o2}_{\mathrm{vas\_z8}}}{\alpha_{\mathrm{o2}}} \\[1ex]
\mathrm{pCO2}_{\mathrm{z8}} &= \frac{\mathrm{co2}_{\mathrm{vas\_z8}}}{\alpha_{\mathrm{co2}}} \\[1ex]
\mathrm{alt}_{\mathrm{act\_z8}} &= \mathrm{alt}_{\mathrm{vas\_z8}} \cdot a_{\mathrm{alt}} \\[1ex]
\mathrm{ast}_{\mathrm{act\_z8}} &= \mathrm{ast}_{\mathrm{vas\_z8}} \cdot a_{\mathrm{ast}} \\[1ex]
\mathrm{ldh}_{\mathrm{act\_z8}} &= \mathrm{ldh}_{\mathrm{vas\_z8}} \cdot a_{\mathrm{ldh}} \\[1ex]
\mathrm{pO2}_{\mathrm{z9}} &= \frac{\mathrm{o2}_{\mathrm{vas\_z9}}}{\alpha_{\mathrm{o2}}} \\[1ex]
\mathrm{pCO2}_{\mathrm{z9}} &= \frac{\mathrm{co2}_{\mathrm{vas\_z9}}}{\alpha_{\mathrm{co2}}} \\[1ex]
\mathrm{alt}_{\mathrm{act\_z9}} &= \mathrm{alt}_{\mathrm{vas\_z9}} \cdot a_{\mathrm{alt}} \\[1ex]
\mathrm{ast}_{\mathrm{act\_z9}} &= \mathrm{ast}_{\mathrm{vas\_z9}} \cdot a_{\mathrm{ast}} \\[1ex]
\mathrm{ldh}_{\mathrm{act\_z9}} &= \mathrm{ldh}_{\mathrm{vas\_z9}} \cdot a_{\mathrm{ldh}} \\[1ex]
\mathrm{pO2}_{\mathrm{z10}} &= \frac{\mathrm{o2}_{\mathrm{vas\_z10}}}{\alpha_{\mathrm{o2}}} \\[1ex]
\mathrm{pCO2}_{\mathrm{z10}} &= \frac{\mathrm{co2}_{\mathrm{vas\_z10}}}{\alpha_{\mathrm{co2}}} \\[1ex]
\mathrm{alt}_{\mathrm{act\_z10}} &= \mathrm{alt}_{\mathrm{vas\_z10}} \cdot a_{\mathrm{alt}} \\[1ex]
\mathrm{ast}_{\mathrm{act\_z10}} &= \mathrm{ast}_{\mathrm{vas\_z10}} \cdot a_{\mathrm{ast}} \\[1ex]
\mathrm{ldh}_{\mathrm{act\_z10}} &= \mathrm{ldh}_{\mathrm{vas\_z10}} \cdot a_{\mathrm{ldh}} \\[1ex]
\mathrm{pO2}_{\mathrm{z11}} &= \frac{\mathrm{o2}_{\mathrm{vas\_z11}}}{\alpha_{\mathrm{o2}}} \\[1ex]
\mathrm{pCO2}_{\mathrm{z11}} &= \frac{\mathrm{co2}_{\mathrm{vas\_z11}}}{\alpha_{\mathrm{co2}}} \\[1ex]
\mathrm{alt}_{\mathrm{act\_z11}} &= \mathrm{alt}_{\mathrm{vas\_z11}} \cdot a_{\mathrm{alt}} \\[1ex]
\mathrm{ast}_{\mathrm{act\_z11}} &= \mathrm{ast}_{\mathrm{vas\_z11}} \cdot a_{\mathrm{ast}} \\[1ex]
\mathrm{ldh}_{\mathrm{act\_z11}} &= \mathrm{ldh}_{\mathrm{vas\_z11}} \cdot a_{\mathrm{ldh}} \\[1ex]
\mathrm{pO2}_{\mathrm{z12}} &= \frac{\mathrm{o2}_{\mathrm{vas\_z12}}}{\alpha_{\mathrm{o2}}} \\[1ex]
\mathrm{pCO2}_{\mathrm{z12}} &= \frac{\mathrm{co2}_{\mathrm{vas\_z12}}}{\alpha_{\mathrm{co2}}} \\[1ex]
\mathrm{alt}_{\mathrm{act\_z12}} &= \mathrm{alt}_{\mathrm{vas\_z12}} \cdot a_{\mathrm{alt}} \\[1ex]
\mathrm{ast}_{\mathrm{act\_z12}} &= \mathrm{ast}_{\mathrm{vas\_z12}} \cdot a_{\mathrm{ast}} \\[1ex]
\mathrm{ldh}_{\mathrm{act\_z12}} &= \mathrm{ldh}_{\mathrm{vas\_z12}} \cdot a_{\mathrm{ldh}} \\[1ex]
\mathrm{pO2}_{\mathrm{z13}} &= \frac{\mathrm{o2}_{\mathrm{vas\_z13}}}{\alpha_{\mathrm{o2}}} \\[1ex]
\mathrm{pCO2}_{\mathrm{z13}} &= \frac{\mathrm{co2}_{\mathrm{vas\_z13}}}{\alpha_{\mathrm{co2}}} \\[1ex]
\mathrm{alt}_{\mathrm{act\_z13}} &= \mathrm{alt}_{\mathrm{vas\_z13}} \cdot a_{\mathrm{alt}} \\[1ex]
\mathrm{ast}_{\mathrm{act\_z13}} &= \mathrm{ast}_{\mathrm{vas\_z13}} \cdot a_{\mathrm{ast}} \\[1ex]
\mathrm{ldh}_{\mathrm{act\_z13}} &= \mathrm{ldh}_{\mathrm{vas\_z13}} \cdot a_{\mathrm{ldh}} \\[1ex]
\mathrm{pO2}_{\mathrm{z14}} &= \frac{\mathrm{o2}_{\mathrm{vas\_z14}}}{\alpha_{\mathrm{o2}}} \\[1ex]
\mathrm{pCO2}_{\mathrm{z14}} &= \frac{\mathrm{co2}_{\mathrm{vas\_z14}}}{\alpha_{\mathrm{co2}}} \\[1ex]
\mathrm{alt}_{\mathrm{act\_z14}} &= \mathrm{alt}_{\mathrm{vas\_z14}} \cdot a_{\mathrm{alt}} \\[1ex]
\mathrm{ast}_{\mathrm{act\_z14}} &= \mathrm{ast}_{\mathrm{vas\_z14}} \cdot a_{\mathrm{ast}} \\[1ex]
\mathrm{ldh}_{\mathrm{act\_z14}} &= \mathrm{ldh}_{\mathrm{vas\_z14}} \cdot a_{\mathrm{ldh}} \\[1ex]
\mathrm{pO2}_{\mathrm{z15}} &= \frac{\mathrm{o2}_{\mathrm{vas\_z15}}}{\alpha_{\mathrm{o2}}} \\[1ex]
\mathrm{pCO2}_{\mathrm{z15}} &= \frac{\mathrm{co2}_{\mathrm{vas\_z15}}}{\alpha_{\mathrm{co2}}} \\[1ex]
\mathrm{alt}_{\mathrm{act\_z15}} &= \mathrm{alt}_{\mathrm{vas\_z15}} \cdot a_{\mathrm{alt}} \\[1ex]
\mathrm{ast}_{\mathrm{act\_z15}} &= \mathrm{ast}_{\mathrm{vas\_z15}} \cdot a_{\mathrm{ast}} \\[1ex]
\mathrm{ldh}_{\mathrm{act\_z15}} &= \mathrm{ldh}_{\mathrm{vas\_z15}} \cdot a_{\mathrm{ldh}} \\[1ex]
\mathrm{pO2}_{\mathrm{z16}} &= \frac{\mathrm{o2}_{\mathrm{vas\_z16}}}{\alpha_{\mathrm{o2}}} \\[1ex]
\mathrm{pCO2}_{\mathrm{z16}} &= \frac{\mathrm{co2}_{\mathrm{vas\_z16}}}{\alpha_{\mathrm{co2}}} \\[1ex]
\mathrm{alt}_{\mathrm{act\_z16}} &= \mathrm{alt}_{\mathrm{vas\_z16}} \cdot a_{\mathrm{alt}} \\[1ex]
\mathrm{ast}_{\mathrm{act\_z16}} &= \mathrm{ast}_{\mathrm{vas\_z16}} \cdot a_{\mathrm{ast}} \\[1ex]
\mathrm{ldh}_{\mathrm{act\_z16}} &= \mathrm{ldh}_{\mathrm{vas\_z16}} \cdot a_{\mathrm{ldh}} \\[1ex]
\mathrm{pO2}_{\mathrm{z17}} &= \frac{\mathrm{o2}_{\mathrm{vas\_z17}}}{\alpha_{\mathrm{o2}}} \\[1ex]
\mathrm{pCO2}_{\mathrm{z17}} &= \frac{\mathrm{co2}_{\mathrm{vas\_z17}}}{\alpha_{\mathrm{co2}}} \\[1ex]
\mathrm{alt}_{\mathrm{act\_z17}} &= \mathrm{alt}_{\mathrm{vas\_z17}} \cdot a_{\mathrm{alt}} \\[1ex]
\mathrm{ast}_{\mathrm{act\_z17}} &= \mathrm{ast}_{\mathrm{vas\_z17}} \cdot a_{\mathrm{ast}} \\[1ex]
\mathrm{ldh}_{\mathrm{act\_z17}} &= \mathrm{ldh}_{\mathrm{vas\_z17}} \cdot a_{\mathrm{ldh}} \\[1ex]
\mathrm{pO2}_{\mathrm{z18}} &= \frac{\mathrm{o2}_{\mathrm{vas\_z18}}}{\alpha_{\mathrm{o2}}} \\[1ex]
\mathrm{pCO2}_{\mathrm{z18}} &= \frac{\mathrm{co2}_{\mathrm{vas\_z18}}}{\alpha_{\mathrm{co2}}} \\[1ex]
\mathrm{alt}_{\mathrm{act\_z18}} &= \mathrm{alt}_{\mathrm{vas\_z18}} \cdot a_{\mathrm{alt}} \\[1ex]
\mathrm{ast}_{\mathrm{act\_z18}} &= \mathrm{ast}_{\mathrm{vas\_z18}} \cdot a_{\mathrm{ast}} \\[1ex]
\mathrm{ldh}_{\mathrm{act\_z18}} &= \mathrm{ldh}_{\mathrm{vas\_z18}} \cdot a_{\mathrm{ldh}} \\[1ex]
\mathrm{pO2}_{\mathrm{z19}} &= \frac{\mathrm{o2}_{\mathrm{vas\_z19}}}{\alpha_{\mathrm{o2}}} \\[1ex]
\mathrm{pCO2}_{\mathrm{z19}} &= \frac{\mathrm{co2}_{\mathrm{vas\_z19}}}{\alpha_{\mathrm{co2}}} \\[1ex]
\mathrm{alt}_{\mathrm{act\_z19}} &= \mathrm{alt}_{\mathrm{vas\_z19}} \cdot a_{\mathrm{alt}} \\[1ex]
\mathrm{ast}_{\mathrm{act\_z19}} &= \mathrm{ast}_{\mathrm{vas\_z19}} \cdot a_{\mathrm{ast}} \\[1ex]
\mathrm{ldh}_{\mathrm{act\_z19}} &= \mathrm{ldh}_{\mathrm{vas\_z19}} \cdot a_{\mathrm{ldh}} \\[1ex]
\mathrm{pO2}_{\mathrm{z20}} &= \frac{\mathrm{o2}_{\mathrm{vas\_z20}}}{\alpha_{\mathrm{o2}}} \\[1ex]
\mathrm{pCO2}_{\mathrm{z20}} &= \frac{\mathrm{co2}_{\mathrm{vas\_z20}}}{\alpha_{\mathrm{co2}}} \\[1ex]
\mathrm{alt}_{\mathrm{act\_z20}} &= \mathrm{alt}_{\mathrm{vas\_z20}} \cdot a_{\mathrm{alt}} \\[1ex]
\mathrm{ast}_{\mathrm{act\_z20}} &= \mathrm{ast}_{\mathrm{vas\_z20}} \cdot a_{\mathrm{ast}} \\[1ex]
\mathrm{ldh}_{\mathrm{act\_z20}} &= \mathrm{ldh}_{\mathrm{vas\_z20}} \cdot a_{\mathrm{ldh}} \\[1ex]
\mathrm{pO2}_{\mathrm{out}} &= \frac{\mathrm{o2}_{\mathrm{out}}}{\alpha_{\mathrm{o2}}} \\[1ex]
\mathrm{pCO2}_{\mathrm{out}} &= \frac{\mathrm{co2}_{\mathrm{out}}}{\alpha_{\mathrm{co2}}} \\[1ex]
\mathrm{alt}_{\mathrm{act\_out}} &= \mathrm{alt}_{\mathrm{out}} \cdot a_{\mathrm{alt}} \\[1ex]
\mathrm{ast}_{\mathrm{act\_out}} &= \mathrm{ast}_{\mathrm{out}} \cdot a_{\mathrm{ast}} \\[1ex]
\mathrm{ldh}_{\mathrm{act\_out}} &= \mathrm{ldh}_{\mathrm{out}} \cdot a_{\mathrm{ldh}} \\[1ex]
\mathrm{glc}_{\mathrm{pp}} &= 0.15 \cdot \mathrm{glc}_{\mathrm{vas\_z1}} + 0.15 \cdot \mathrm{glc}_{\mathrm{vas\_z2}} + 0.15 \cdot \mathrm{glc}_{\mathrm{vas\_z3}} + 0.15 \cdot \mathrm{glc}_{\mathrm{vas\_z4}} \\
&\quad {} + 0.15 \cdot \mathrm{glc}_{\mathrm{vas\_z5}} + 0.15 \cdot \mathrm{glc}_{\mathrm{vas\_z6}} + 0.1 \cdot \mathrm{glc}_{\mathrm{vas\_z7}} \\[1ex]
\mathrm{o2}_{\mathrm{pp}} &= 0.15 \cdot \mathrm{o2}_{\mathrm{vas\_z1}} + 0.15 \cdot \mathrm{o2}_{\mathrm{vas\_z2}} + 0.15 \cdot \mathrm{o2}_{\mathrm{vas\_z3}} + 0.15 \cdot \mathrm{o2}_{\mathrm{vas\_z4}} \\
&\quad {} + 0.15 \cdot \mathrm{o2}_{\mathrm{vas\_z5}} + 0.15 \cdot \mathrm{o2}_{\mathrm{vas\_z6}} + 0.1 \cdot \mathrm{o2}_{\mathrm{vas\_z7}} \\[1ex]
\mathrm{lac}_{\mathrm{pp}} &= 0.15 \cdot \mathrm{lac}_{\mathrm{vas\_z1}} + 0.15 \cdot \mathrm{lac}_{\mathrm{vas\_z2}} + 0.15 \cdot \mathrm{lac}_{\mathrm{vas\_z3}} + 0.15 \cdot \mathrm{lac}_{\mathrm{vas\_z4}} \\
&\quad {} + 0.15 \cdot \mathrm{lac}_{\mathrm{vas\_z5}} + 0.15 \cdot \mathrm{lac}_{\mathrm{vas\_z6}} + 0.1 \cdot \mathrm{lac}_{\mathrm{vas\_z7}} \\[1ex]
\mathrm{co2}_{\mathrm{pp}} &= 0.15 \cdot \mathrm{co2}_{\mathrm{vas\_z1}} + 0.15 \cdot \mathrm{co2}_{\mathrm{vas\_z2}} + 0.15 \cdot \mathrm{co2}_{\mathrm{vas\_z3}} + 0.15 \cdot \mathrm{co2}_{\mathrm{vas\_z4}} \\
&\quad {} + 0.15 \cdot \mathrm{co2}_{\mathrm{vas\_z5}} + 0.15 \cdot \mathrm{co2}_{\mathrm{vas\_z6}} + 0.1 \cdot \mathrm{co2}_{\mathrm{vas\_z7}} \\[1ex]
\mathrm{hco3}_{\mathrm{pp}} &= 0.15 \cdot \mathrm{hco3}_{\mathrm{vas\_z1}} + 0.15 \cdot \mathrm{hco3}_{\mathrm{vas\_z2}} + 0.15 \cdot \mathrm{hco3}_{\mathrm{vas\_z3}} + 0.15 \cdot \mathrm{hco3}_{\mathrm{vas\_z4}} \\
&\quad {} + 0.15 \cdot \mathrm{hco3}_{\mathrm{vas\_z5}} + 0.15 \cdot \mathrm{hco3}_{\mathrm{vas\_z6}} + 0.1 \cdot \mathrm{hco3}_{\mathrm{vas\_z7}} \\[1ex]
h_{\mathrm{pp}} &= 0.15 \cdot h_{\mathrm{vas\_z1}} + 0.15 \cdot h_{\mathrm{vas\_z2}} + 0.15 \cdot h_{\mathrm{vas\_z3}} + 0.15 \cdot h_{\mathrm{vas\_z4}} \\
&\quad {} + 0.15 \cdot h_{\mathrm{vas\_z5}} + 0.15 \cdot h_{\mathrm{vas\_z6}} + 0.1 \cdot h_{\mathrm{vas\_z7}} \\[1ex]
k_{\mathrm{pp}} &= 0.15 \cdot k_{\mathrm{vas\_z1}} + 0.15 \cdot k_{\mathrm{vas\_z2}} + 0.15 \cdot k_{\mathrm{vas\_z3}} + 0.15 \cdot k_{\mathrm{vas\_z4}} \\
&\quad {} + 0.15 \cdot k_{\mathrm{vas\_z5}} + 0.15 \cdot k_{\mathrm{vas\_z6}} + 0.1 \cdot k_{\mathrm{vas\_z7}} \\[1ex]
\mathrm{alt}_{\mathrm{pp}} &= 0.15 \cdot \mathrm{alt}_{\mathrm{vas\_z1}} + 0.15 \cdot \mathrm{alt}_{\mathrm{vas\_z2}} + 0.15 \cdot \mathrm{alt}_{\mathrm{vas\_z3}} + 0.15 \cdot \mathrm{alt}_{\mathrm{vas\_z4}} \\
&\quad {} + 0.15 \cdot \mathrm{alt}_{\mathrm{vas\_z5}} + 0.15 \cdot \mathrm{alt}_{\mathrm{vas\_z6}} + 0.1 \cdot \mathrm{alt}_{\mathrm{vas\_z7}} \\[1ex]
\mathrm{ast}_{\mathrm{pp}} &= 0.15 \cdot \mathrm{ast}_{\mathrm{vas\_z1}} + 0.15 \cdot \mathrm{ast}_{\mathrm{vas\_z2}} + 0.15 \cdot \mathrm{ast}_{\mathrm{vas\_z3}} + 0.15 \cdot \mathrm{ast}_{\mathrm{vas\_z4}} \\
&\quad {} + 0.15 \cdot \mathrm{ast}_{\mathrm{vas\_z5}} + 0.15 \cdot \mathrm{ast}_{\mathrm{vas\_z6}} + 0.1 \cdot \mathrm{ast}_{\mathrm{vas\_z7}} \\[1ex]
\mathrm{ldh}_{\mathrm{pp}} &= 0.15 \cdot \mathrm{ldh}_{\mathrm{vas\_z1}} + 0.15 \cdot \mathrm{ldh}_{\mathrm{vas\_z2}} + 0.15 \cdot \mathrm{ldh}_{\mathrm{vas\_z3}} + 0.15 \cdot \mathrm{ldh}_{\mathrm{vas\_z4}} \\
&\quad {} + 0.15 \cdot \mathrm{ldh}_{\mathrm{vas\_z5}} + 0.15 \cdot \mathrm{ldh}_{\mathrm{vas\_z6}} + 0.1 \cdot \mathrm{ldh}_{\mathrm{vas\_z7}} \\[1ex]
\mathrm{damp}_{\mathrm{pp}} &= 0.15 \cdot \mathrm{damp}_{\mathrm{vas\_z1}} + 0.15 \cdot \mathrm{damp}_{\mathrm{vas\_z2}} + 0.15 \cdot \mathrm{damp}_{\mathrm{vas\_z3}} + 0.15 \cdot \mathrm{damp}_{\mathrm{vas\_z4}} \\
&\quad {} + 0.15 \cdot \mathrm{damp}_{\mathrm{vas\_z5}} + 0.15 \cdot \mathrm{damp}_{\mathrm{vas\_z6}} + 0.1 \cdot \mathrm{damp}_{\mathrm{vas\_z7}} \\[1ex]
\mathrm{hbo2}_{\mathrm{pp}} &= 0.15 \cdot \mathrm{hbo2}_{\mathrm{vas\_z1}} + 0.15 \cdot \mathrm{hbo2}_{\mathrm{vas\_z2}} + 0.15 \cdot \mathrm{hbo2}_{\mathrm{vas\_z3}} + 0.15 \cdot \mathrm{hbo2}_{\mathrm{vas\_z4}} \\
&\quad {} + 0.15 \cdot \mathrm{hbo2}_{\mathrm{vas\_z5}} + 0.15 \cdot \mathrm{hbo2}_{\mathrm{vas\_z6}} + 0.1 \cdot \mathrm{hbo2}_{\mathrm{vas\_z7}} \\[1ex]
\mathrm{tca}_{\mathrm{pp}} &= 0.15 \cdot \mathrm{tca}_{\mathrm{vas\_z1}} + 0.15 \cdot \mathrm{tca}_{\mathrm{vas\_z2}} + 0.15 \cdot \mathrm{tca}_{\mathrm{vas\_z3}} + 0.15 \cdot \mathrm{tca}_{\mathrm{vas\_z4}} \\
&\quad {} + 0.15 \cdot \mathrm{tca}_{\mathrm{vas\_z5}} + 0.15 \cdot \mathrm{tca}_{\mathrm{vas\_z6}} + 0.1 \cdot \mathrm{tca}_{\mathrm{vas\_z7}} \\[1ex]
\mathrm{glc}_{\mathrm{pp\_cell}} &= 0.15 \cdot \mathrm{glc}_{\mathrm{z1\_cell}} + 0.15 \cdot \mathrm{glc}_{\mathrm{z2\_cell}} + 0.15 \cdot \mathrm{glc}_{\mathrm{z3\_cell}} + 0.15 \cdot \mathrm{glc}_{\mathrm{z4\_cell}} \\
&\quad {} + 0.15 \cdot \mathrm{glc}_{\mathrm{z5\_cell}} + 0.15 \cdot \mathrm{glc}_{\mathrm{z6\_cell}} + 0.1 \cdot \mathrm{glc}_{\mathrm{z7\_cell}} \\[1ex]
\mathrm{glyc}_{\mathrm{pp\_cell}} &= 0.15 \cdot \mathrm{glyc}_{\mathrm{z1\_cell}} + 0.15 \cdot \mathrm{glyc}_{\mathrm{z2\_cell}} + 0.15 \cdot \mathrm{glyc}_{\mathrm{z3\_cell}} + 0.15 \cdot \mathrm{glyc}_{\mathrm{z4\_cell}} \\
&\quad {} + 0.15 \cdot \mathrm{glyc}_{\mathrm{z5\_cell}} + 0.15 \cdot \mathrm{glyc}_{\mathrm{z6\_cell}} + 0.1 \cdot \mathrm{glyc}_{\mathrm{z7\_cell}} \\[1ex]
\mathrm{o2}_{\mathrm{pp\_cell}} &= 0.15 \cdot \mathrm{o2}_{\mathrm{z1\_cell}} + 0.15 \cdot \mathrm{o2}_{\mathrm{z2\_cell}} + 0.15 \cdot \mathrm{o2}_{\mathrm{z3\_cell}} + 0.15 \cdot \mathrm{o2}_{\mathrm{z4\_cell}} \\
&\quad {} + 0.15 \cdot \mathrm{o2}_{\mathrm{z5\_cell}} + 0.15 \cdot \mathrm{o2}_{\mathrm{z6\_cell}} + 0.1 \cdot \mathrm{o2}_{\mathrm{z7\_cell}} \\[1ex]
\mathrm{pyr}_{\mathrm{pp\_cell}} &= 0.15 \cdot \mathrm{pyr}_{\mathrm{z1\_cell}} + 0.15 \cdot \mathrm{pyr}_{\mathrm{z2\_cell}} + 0.15 \cdot \mathrm{pyr}_{\mathrm{z3\_cell}} + 0.15 \cdot \mathrm{pyr}_{\mathrm{z4\_cell}} \\
&\quad {} + 0.15 \cdot \mathrm{pyr}_{\mathrm{z5\_cell}} + 0.15 \cdot \mathrm{pyr}_{\mathrm{z6\_cell}} + 0.1 \cdot \mathrm{pyr}_{\mathrm{z7\_cell}} \\[1ex]
\mathrm{lac}_{\mathrm{pp\_cell}} &= 0.15 \cdot \mathrm{lac}_{\mathrm{z1\_cell}} + 0.15 \cdot \mathrm{lac}_{\mathrm{z2\_cell}} + 0.15 \cdot \mathrm{lac}_{\mathrm{z3\_cell}} + 0.15 \cdot \mathrm{lac}_{\mathrm{z4\_cell}} \\
&\quad {} + 0.15 \cdot \mathrm{lac}_{\mathrm{z5\_cell}} + 0.15 \cdot \mathrm{lac}_{\mathrm{z6\_cell}} + 0.1 \cdot \mathrm{lac}_{\mathrm{z7\_cell}} \\[1ex]
\mathrm{atp}_{\mathrm{pp\_cell}} &= 0.15 \cdot \mathrm{atp}_{\mathrm{z1\_cell}} + 0.15 \cdot \mathrm{atp}_{\mathrm{z2\_cell}} + 0.15 \cdot \mathrm{atp}_{\mathrm{z3\_cell}} + 0.15 \cdot \mathrm{atp}_{\mathrm{z4\_cell}} \\
&\quad {} + 0.15 \cdot \mathrm{atp}_{\mathrm{z5\_cell}} + 0.15 \cdot \mathrm{atp}_{\mathrm{z6\_cell}} + 0.1 \cdot \mathrm{atp}_{\mathrm{z7\_cell}} \\[1ex]
\mathrm{adp}_{\mathrm{pp\_cell}} &= 0.15 \cdot \mathrm{adp}_{\mathrm{z1\_cell}} + 0.15 \cdot \mathrm{adp}_{\mathrm{z2\_cell}} + 0.15 \cdot \mathrm{adp}_{\mathrm{z3\_cell}} + 0.15 \cdot \mathrm{adp}_{\mathrm{z4\_cell}} \\
&\quad {} + 0.15 \cdot \mathrm{adp}_{\mathrm{z5\_cell}} + 0.15 \cdot \mathrm{adp}_{\mathrm{z6\_cell}} + 0.1 \cdot \mathrm{adp}_{\mathrm{z7\_cell}} \\[1ex]
\mathrm{nad}_{\mathrm{pp\_cell}} &= 0.15 \cdot \mathrm{nad}_{\mathrm{z1\_cell}} + 0.15 \cdot \mathrm{nad}_{\mathrm{z2\_cell}} + 0.15 \cdot \mathrm{nad}_{\mathrm{z3\_cell}} + 0.15 \cdot \mathrm{nad}_{\mathrm{z4\_cell}} \\
&\quad {} + 0.15 \cdot \mathrm{nad}_{\mathrm{z5\_cell}} + 0.15 \cdot \mathrm{nad}_{\mathrm{z6\_cell}} + 0.1 \cdot \mathrm{nad}_{\mathrm{z7\_cell}} \\[1ex]
\mathrm{nadh}_{\mathrm{pp\_cell}} &= 0.15 \cdot \mathrm{nadh}_{\mathrm{z1\_cell}} + 0.15 \cdot \mathrm{nadh}_{\mathrm{z2\_cell}} + 0.15 \cdot \mathrm{nadh}_{\mathrm{z3\_cell}} + 0.15 \cdot \mathrm{nadh}_{\mathrm{z4\_cell}} \\
&\quad {} + 0.15 \cdot \mathrm{nadh}_{\mathrm{z5\_cell}} + 0.15 \cdot \mathrm{nadh}_{\mathrm{z6\_cell}} + 0.1 \cdot \mathrm{nadh}_{\mathrm{z7\_cell}} \\[1ex]
\mathrm{nadp}_{\mathrm{pp\_cell}} &= 0.15 \cdot \mathrm{nadp}_{\mathrm{z1\_cell}} + 0.15 \cdot \mathrm{nadp}_{\mathrm{z2\_cell}} + 0.15 \cdot \mathrm{nadp}_{\mathrm{z3\_cell}} + 0.15 \cdot \mathrm{nadp}_{\mathrm{z4\_cell}} \\
&\quad {} + 0.15 \cdot \mathrm{nadp}_{\mathrm{z5\_cell}} + 0.15 \cdot \mathrm{nadp}_{\mathrm{z6\_cell}} + 0.1 \cdot \mathrm{nadp}_{\mathrm{z7\_cell}} \\[1ex]
\mathrm{nadph}_{\mathrm{pp\_cell}} &= 0.15 \cdot \mathrm{nadph}_{\mathrm{z1\_cell}} + 0.15 \cdot \mathrm{nadph}_{\mathrm{z2\_cell}} + 0.15 \cdot \mathrm{nadph}_{\mathrm{z3\_cell}} + 0.15 \cdot \mathrm{nadph}_{\mathrm{z4\_cell}} \\
&\quad {} + 0.15 \cdot \mathrm{nadph}_{\mathrm{z5\_cell}} + 0.15 \cdot \mathrm{nadph}_{\mathrm{z6\_cell}} + 0.1 \cdot \mathrm{nadph}_{\mathrm{z7\_cell}} \\[1ex]
\mathrm{ros}_{\mathrm{pp\_cell}} &= 0.15 \cdot \mathrm{ros}_{\mathrm{z1\_cell}} + 0.15 \cdot \mathrm{ros}_{\mathrm{z2\_cell}} + 0.15 \cdot \mathrm{ros}_{\mathrm{z3\_cell}} + 0.15 \cdot \mathrm{ros}_{\mathrm{z4\_cell}} \\
&\quad {} + 0.15 \cdot \mathrm{ros}_{\mathrm{z5\_cell}} + 0.15 \cdot \mathrm{ros}_{\mathrm{z6\_cell}} + 0.1 \cdot \mathrm{ros}_{\mathrm{z7\_cell}} \\[1ex]
\mathrm{gsh}_{\mathrm{pp\_cell}} &= 0.15 \cdot \mathrm{gsh}_{\mathrm{z1\_cell}} + 0.15 \cdot \mathrm{gsh}_{\mathrm{z2\_cell}} + 0.15 \cdot \mathrm{gsh}_{\mathrm{z3\_cell}} + 0.15 \cdot \mathrm{gsh}_{\mathrm{z4\_cell}} \\
&\quad {} + 0.15 \cdot \mathrm{gsh}_{\mathrm{z5\_cell}} + 0.15 \cdot \mathrm{gsh}_{\mathrm{z6\_cell}} + 0.1 \cdot \mathrm{gsh}_{\mathrm{z7\_cell}} \\[1ex]
\mathrm{gssg}_{\mathrm{pp\_cell}} &= 0.15 \cdot \mathrm{gssg}_{\mathrm{z1\_cell}} + 0.15 \cdot \mathrm{gssg}_{\mathrm{z2\_cell}} + 0.15 \cdot \mathrm{gssg}_{\mathrm{z3\_cell}} + 0.15 \cdot \mathrm{gssg}_{\mathrm{z4\_cell}} \\
&\quad {} + 0.15 \cdot \mathrm{gssg}_{\mathrm{z5\_cell}} + 0.15 \cdot \mathrm{gssg}_{\mathrm{z6\_cell}} + 0.1 \cdot \mathrm{gssg}_{\mathrm{z7\_cell}} \\[1ex]
k_{\mathrm{pp\_cell}} &= 0.15 \cdot k_{\mathrm{z1\_cell}} + 0.15 \cdot k_{\mathrm{z2\_cell}} + 0.15 \cdot k_{\mathrm{z3\_cell}} + 0.15 \cdot k_{\mathrm{z4\_cell}} \\
&\quad {} + 0.15 \cdot k_{\mathrm{z5\_cell}} + 0.15 \cdot k_{\mathrm{z6\_cell}} + 0.1 \cdot k_{\mathrm{z7\_cell}} \\[1ex]
\mathrm{alt}_{\mathrm{pp\_cell}} &= 0.15 \cdot \mathrm{alt}_{\mathrm{z1\_cell}} + 0.15 \cdot \mathrm{alt}_{\mathrm{z2\_cell}} + 0.15 \cdot \mathrm{alt}_{\mathrm{z3\_cell}} + 0.15 \cdot \mathrm{alt}_{\mathrm{z4\_cell}} \\
&\quad {} + 0.15 \cdot \mathrm{alt}_{\mathrm{z5\_cell}} + 0.15 \cdot \mathrm{alt}_{\mathrm{z6\_cell}} + 0.1 \cdot \mathrm{alt}_{\mathrm{z7\_cell}} \\[1ex]
\mathrm{ast}_{\mathrm{pp\_cell}} &= 0.15 \cdot \mathrm{ast}_{\mathrm{z1\_cell}} + 0.15 \cdot \mathrm{ast}_{\mathrm{z2\_cell}} + 0.15 \cdot \mathrm{ast}_{\mathrm{z3\_cell}} + 0.15 \cdot \mathrm{ast}_{\mathrm{z4\_cell}} \\
&\quad {} + 0.15 \cdot \mathrm{ast}_{\mathrm{z5\_cell}} + 0.15 \cdot \mathrm{ast}_{\mathrm{z6\_cell}} + 0.1 \cdot \mathrm{ast}_{\mathrm{z7\_cell}} \\[1ex]
\mathrm{ldh}_{\mathrm{pp\_cell}} &= 0.15 \cdot \mathrm{ldh}_{\mathrm{z1\_cell}} + 0.15 \cdot \mathrm{ldh}_{\mathrm{z2\_cell}} + 0.15 \cdot \mathrm{ldh}_{\mathrm{z3\_cell}} + 0.15 \cdot \mathrm{ldh}_{\mathrm{z4\_cell}} \\
&\quad {} + 0.15 \cdot \mathrm{ldh}_{\mathrm{z5\_cell}} + 0.15 \cdot \mathrm{ldh}_{\mathrm{z6\_cell}} + 0.1 \cdot \mathrm{ldh}_{\mathrm{z7\_cell}} \\[1ex]
f_{\mathrm{alive\_pp}} &= 0.15 \cdot f_{\mathrm{alive\_z1}} + 0.15 \cdot f_{\mathrm{alive\_z2}} + 0.15 \cdot f_{\mathrm{alive\_z3}} + 0.15 \cdot f_{\mathrm{alive\_z4}} \\
&\quad {} + 0.15 \cdot f_{\mathrm{alive\_z5}} + 0.15 \cdot f_{\mathrm{alive\_z6}} + 0.1 \cdot f_{\mathrm{alive\_z7}} \\[1ex]
\mathrm{pH}_{\mathrm{pp}} &= 3 - \log_{10}\mathopen{}\left(\frac{h_{\mathrm{pp}}}{1}\right) \\[1ex]
\mathrm{pO2}_{\mathrm{pp}} &= \frac{\mathrm{o2}_{\mathrm{pp}}}{\alpha_{\mathrm{o2}}} \\[1ex]
\mathrm{pCO2}_{\mathrm{pp}} &= \frac{\mathrm{co2}_{\mathrm{pp}}}{\alpha_{\mathrm{co2}}} \\[1ex]
\mathrm{alt}_{\mathrm{act\_pp}} &= \mathrm{alt}_{\mathrm{pp}} \cdot a_{\mathrm{alt}} \\[1ex]
\mathrm{ast}_{\mathrm{act\_pp}} &= \mathrm{ast}_{\mathrm{pp}} \cdot a_{\mathrm{ast}} \\[1ex]
\mathrm{ldh}_{\mathrm{act\_pp}} &= \mathrm{ldh}_{\mathrm{pp}} \cdot a_{\mathrm{ldh}} \\[1ex]
\mathrm{glc}_{\mathrm{pc}} &= 0.1 \cdot \mathrm{glc}_{\mathrm{vas\_z14}} + 0.15 \cdot \mathrm{glc}_{\mathrm{vas\_z15}} + 0.15 \cdot \mathrm{glc}_{\mathrm{vas\_z16}} + 0.15 \cdot \mathrm{glc}_{\mathrm{vas\_z17}} \\
&\quad {} + 0.15 \cdot \mathrm{glc}_{\mathrm{vas\_z18}} + 0.15 \cdot \mathrm{glc}_{\mathrm{vas\_z19}} + 0.15 \cdot \mathrm{glc}_{\mathrm{vas\_z20}} \\[1ex]
\mathrm{o2}_{\mathrm{pc}} &= 0.1 \cdot \mathrm{o2}_{\mathrm{vas\_z14}} + 0.15 \cdot \mathrm{o2}_{\mathrm{vas\_z15}} + 0.15 \cdot \mathrm{o2}_{\mathrm{vas\_z16}} + 0.15 \cdot \mathrm{o2}_{\mathrm{vas\_z17}} \\
&\quad {} + 0.15 \cdot \mathrm{o2}_{\mathrm{vas\_z18}} + 0.15 \cdot \mathrm{o2}_{\mathrm{vas\_z19}} + 0.15 \cdot \mathrm{o2}_{\mathrm{vas\_z20}} \\[1ex]
\mathrm{lac}_{\mathrm{pc}} &= 0.1 \cdot \mathrm{lac}_{\mathrm{vas\_z14}} + 0.15 \cdot \mathrm{lac}_{\mathrm{vas\_z15}} + 0.15 \cdot \mathrm{lac}_{\mathrm{vas\_z16}} + 0.15 \cdot \mathrm{lac}_{\mathrm{vas\_z17}} \\
&\quad {} + 0.15 \cdot \mathrm{lac}_{\mathrm{vas\_z18}} + 0.15 \cdot \mathrm{lac}_{\mathrm{vas\_z19}} + 0.15 \cdot \mathrm{lac}_{\mathrm{vas\_z20}} \\[1ex]
\mathrm{co2}_{\mathrm{pc}} &= 0.1 \cdot \mathrm{co2}_{\mathrm{vas\_z14}} + 0.15 \cdot \mathrm{co2}_{\mathrm{vas\_z15}} + 0.15 \cdot \mathrm{co2}_{\mathrm{vas\_z16}} + 0.15 \cdot \mathrm{co2}_{\mathrm{vas\_z17}} \\
&\quad {} + 0.15 \cdot \mathrm{co2}_{\mathrm{vas\_z18}} + 0.15 \cdot \mathrm{co2}_{\mathrm{vas\_z19}} + 0.15 \cdot \mathrm{co2}_{\mathrm{vas\_z20}} \\[1ex]
\mathrm{hco3}_{\mathrm{pc}} &= 0.1 \cdot \mathrm{hco3}_{\mathrm{vas\_z14}} + 0.15 \cdot \mathrm{hco3}_{\mathrm{vas\_z15}} + 0.15 \cdot \mathrm{hco3}_{\mathrm{vas\_z16}} + 0.15 \cdot \mathrm{hco3}_{\mathrm{vas\_z17}} \\
&\quad {} + 0.15 \cdot \mathrm{hco3}_{\mathrm{vas\_z18}} + 0.15 \cdot \mathrm{hco3}_{\mathrm{vas\_z19}} + 0.15 \cdot \mathrm{hco3}_{\mathrm{vas\_z20}} \\[1ex]
h_{\mathrm{pc}} &= 0.1 \cdot h_{\mathrm{vas\_z14}} + 0.15 \cdot h_{\mathrm{vas\_z15}} + 0.15 \cdot h_{\mathrm{vas\_z16}} + 0.15 \cdot h_{\mathrm{vas\_z17}} \\
&\quad {} + 0.15 \cdot h_{\mathrm{vas\_z18}} + 0.15 \cdot h_{\mathrm{vas\_z19}} + 0.15 \cdot h_{\mathrm{vas\_z20}} \\[1ex]
k_{\mathrm{pc}} &= 0.1 \cdot k_{\mathrm{vas\_z14}} + 0.15 \cdot k_{\mathrm{vas\_z15}} + 0.15 \cdot k_{\mathrm{vas\_z16}} + 0.15 \cdot k_{\mathrm{vas\_z17}} \\
&\quad {} + 0.15 \cdot k_{\mathrm{vas\_z18}} + 0.15 \cdot k_{\mathrm{vas\_z19}} + 0.15 \cdot k_{\mathrm{vas\_z20}} \\[1ex]
\mathrm{alt}_{\mathrm{pc}} &= 0.1 \cdot \mathrm{alt}_{\mathrm{vas\_z14}} + 0.15 \cdot \mathrm{alt}_{\mathrm{vas\_z15}} + 0.15 \cdot \mathrm{alt}_{\mathrm{vas\_z16}} + 0.15 \cdot \mathrm{alt}_{\mathrm{vas\_z17}} \\
&\quad {} + 0.15 \cdot \mathrm{alt}_{\mathrm{vas\_z18}} + 0.15 \cdot \mathrm{alt}_{\mathrm{vas\_z19}} + 0.15 \cdot \mathrm{alt}_{\mathrm{vas\_z20}} \\[1ex]
\mathrm{ast}_{\mathrm{pc}} &= 0.1 \cdot \mathrm{ast}_{\mathrm{vas\_z14}} + 0.15 \cdot \mathrm{ast}_{\mathrm{vas\_z15}} + 0.15 \cdot \mathrm{ast}_{\mathrm{vas\_z16}} + 0.15 \cdot \mathrm{ast}_{\mathrm{vas\_z17}} \\
&\quad {} + 0.15 \cdot \mathrm{ast}_{\mathrm{vas\_z18}} + 0.15 \cdot \mathrm{ast}_{\mathrm{vas\_z19}} + 0.15 \cdot \mathrm{ast}_{\mathrm{vas\_z20}} \\[1ex]
\mathrm{ldh}_{\mathrm{pc}} &= 0.1 \cdot \mathrm{ldh}_{\mathrm{vas\_z14}} + 0.15 \cdot \mathrm{ldh}_{\mathrm{vas\_z15}} + 0.15 \cdot \mathrm{ldh}_{\mathrm{vas\_z16}} + 0.15 \cdot \mathrm{ldh}_{\mathrm{vas\_z17}} \\
&\quad {} + 0.15 \cdot \mathrm{ldh}_{\mathrm{vas\_z18}} + 0.15 \cdot \mathrm{ldh}_{\mathrm{vas\_z19}} + 0.15 \cdot \mathrm{ldh}_{\mathrm{vas\_z20}} \\[1ex]
\mathrm{damp}_{\mathrm{pc}} &= 0.1 \cdot \mathrm{damp}_{\mathrm{vas\_z14}} + 0.15 \cdot \mathrm{damp}_{\mathrm{vas\_z15}} + 0.15 \cdot \mathrm{damp}_{\mathrm{vas\_z16}} + 0.15 \cdot \mathrm{damp}_{\mathrm{vas\_z17}} \\
&\quad {} + 0.15 \cdot \mathrm{damp}_{\mathrm{vas\_z18}} + 0.15 \cdot \mathrm{damp}_{\mathrm{vas\_z19}} + 0.15 \cdot \mathrm{damp}_{\mathrm{vas\_z20}} \\[1ex]
\mathrm{hbo2}_{\mathrm{pc}} &= 0.1 \cdot \mathrm{hbo2}_{\mathrm{vas\_z14}} + 0.15 \cdot \mathrm{hbo2}_{\mathrm{vas\_z15}} + 0.15 \cdot \mathrm{hbo2}_{\mathrm{vas\_z16}} + 0.15 \cdot \mathrm{hbo2}_{\mathrm{vas\_z17}} \\
&\quad {} + 0.15 \cdot \mathrm{hbo2}_{\mathrm{vas\_z18}} + 0.15 \cdot \mathrm{hbo2}_{\mathrm{vas\_z19}} + 0.15 \cdot \mathrm{hbo2}_{\mathrm{vas\_z20}} \\[1ex]
\mathrm{tca}_{\mathrm{pc}} &= 0.1 \cdot \mathrm{tca}_{\mathrm{vas\_z14}} + 0.15 \cdot \mathrm{tca}_{\mathrm{vas\_z15}} + 0.15 \cdot \mathrm{tca}_{\mathrm{vas\_z16}} + 0.15 \cdot \mathrm{tca}_{\mathrm{vas\_z17}} \\
&\quad {} + 0.15 \cdot \mathrm{tca}_{\mathrm{vas\_z18}} + 0.15 \cdot \mathrm{tca}_{\mathrm{vas\_z19}} + 0.15 \cdot \mathrm{tca}_{\mathrm{vas\_z20}} \\[1ex]
\mathrm{glc}_{\mathrm{pc\_cell}} &= 0.1 \cdot \mathrm{glc}_{\mathrm{z14\_cell}} + 0.15 \cdot \mathrm{glc}_{\mathrm{z15\_cell}} + 0.15 \cdot \mathrm{glc}_{\mathrm{z16\_cell}} + 0.15 \cdot \mathrm{glc}_{\mathrm{z17\_cell}} \\
&\quad {} + 0.15 \cdot \mathrm{glc}_{\mathrm{z18\_cell}} + 0.15 \cdot \mathrm{glc}_{\mathrm{z19\_cell}} + 0.15 \cdot \mathrm{glc}_{\mathrm{z20\_cell}} \\[1ex]
\mathrm{glyc}_{\mathrm{pc\_cell}} &= 0.1 \cdot \mathrm{glyc}_{\mathrm{z14\_cell}} + 0.15 \cdot \mathrm{glyc}_{\mathrm{z15\_cell}} + 0.15 \cdot \mathrm{glyc}_{\mathrm{z16\_cell}} + 0.15 \cdot \mathrm{glyc}_{\mathrm{z17\_cell}} \\
&\quad {} + 0.15 \cdot \mathrm{glyc}_{\mathrm{z18\_cell}} + 0.15 \cdot \mathrm{glyc}_{\mathrm{z19\_cell}} + 0.15 \cdot \mathrm{glyc}_{\mathrm{z20\_cell}} \\[1ex]
\mathrm{o2}_{\mathrm{pc\_cell}} &= 0.1 \cdot \mathrm{o2}_{\mathrm{z14\_cell}} + 0.15 \cdot \mathrm{o2}_{\mathrm{z15\_cell}} + 0.15 \cdot \mathrm{o2}_{\mathrm{z16\_cell}} + 0.15 \cdot \mathrm{o2}_{\mathrm{z17\_cell}} \\
&\quad {} + 0.15 \cdot \mathrm{o2}_{\mathrm{z18\_cell}} + 0.15 \cdot \mathrm{o2}_{\mathrm{z19\_cell}} + 0.15 \cdot \mathrm{o2}_{\mathrm{z20\_cell}} \\[1ex]
\mathrm{pyr}_{\mathrm{pc\_cell}} &= 0.1 \cdot \mathrm{pyr}_{\mathrm{z14\_cell}} + 0.15 \cdot \mathrm{pyr}_{\mathrm{z15\_cell}} + 0.15 \cdot \mathrm{pyr}_{\mathrm{z16\_cell}} + 0.15 \cdot \mathrm{pyr}_{\mathrm{z17\_cell}} \\
&\quad {} + 0.15 \cdot \mathrm{pyr}_{\mathrm{z18\_cell}} + 0.15 \cdot \mathrm{pyr}_{\mathrm{z19\_cell}} + 0.15 \cdot \mathrm{pyr}_{\mathrm{z20\_cell}} \\[1ex]
\mathrm{lac}_{\mathrm{pc\_cell}} &= 0.1 \cdot \mathrm{lac}_{\mathrm{z14\_cell}} + 0.15 \cdot \mathrm{lac}_{\mathrm{z15\_cell}} + 0.15 \cdot \mathrm{lac}_{\mathrm{z16\_cell}} + 0.15 \cdot \mathrm{lac}_{\mathrm{z17\_cell}} \\
&\quad {} + 0.15 \cdot \mathrm{lac}_{\mathrm{z18\_cell}} + 0.15 \cdot \mathrm{lac}_{\mathrm{z19\_cell}} + 0.15 \cdot \mathrm{lac}_{\mathrm{z20\_cell}} \\[1ex]
\mathrm{atp}_{\mathrm{pc\_cell}} &= 0.1 \cdot \mathrm{atp}_{\mathrm{z14\_cell}} + 0.15 \cdot \mathrm{atp}_{\mathrm{z15\_cell}} + 0.15 \cdot \mathrm{atp}_{\mathrm{z16\_cell}} + 0.15 \cdot \mathrm{atp}_{\mathrm{z17\_cell}} \\
&\quad {} + 0.15 \cdot \mathrm{atp}_{\mathrm{z18\_cell}} + 0.15 \cdot \mathrm{atp}_{\mathrm{z19\_cell}} + 0.15 \cdot \mathrm{atp}_{\mathrm{z20\_cell}} \\[1ex]
\mathrm{adp}_{\mathrm{pc\_cell}} &= 0.1 \cdot \mathrm{adp}_{\mathrm{z14\_cell}} + 0.15 \cdot \mathrm{adp}_{\mathrm{z15\_cell}} + 0.15 \cdot \mathrm{adp}_{\mathrm{z16\_cell}} + 0.15 \cdot \mathrm{adp}_{\mathrm{z17\_cell}} \\
&\quad {} + 0.15 \cdot \mathrm{adp}_{\mathrm{z18\_cell}} + 0.15 \cdot \mathrm{adp}_{\mathrm{z19\_cell}} + 0.15 \cdot \mathrm{adp}_{\mathrm{z20\_cell}} \\[1ex]
\mathrm{nad}_{\mathrm{pc\_cell}} &= 0.1 \cdot \mathrm{nad}_{\mathrm{z14\_cell}} + 0.15 \cdot \mathrm{nad}_{\mathrm{z15\_cell}} + 0.15 \cdot \mathrm{nad}_{\mathrm{z16\_cell}} + 0.15 \cdot \mathrm{nad}_{\mathrm{z17\_cell}} \\
&\quad {} + 0.15 \cdot \mathrm{nad}_{\mathrm{z18\_cell}} + 0.15 \cdot \mathrm{nad}_{\mathrm{z19\_cell}} + 0.15 \cdot \mathrm{nad}_{\mathrm{z20\_cell}} \\[1ex]
\mathrm{nadh}_{\mathrm{pc\_cell}} &= 0.1 \cdot \mathrm{nadh}_{\mathrm{z14\_cell}} + 0.15 \cdot \mathrm{nadh}_{\mathrm{z15\_cell}} + 0.15 \cdot \mathrm{nadh}_{\mathrm{z16\_cell}} + 0.15 \cdot \mathrm{nadh}_{\mathrm{z17\_cell}} \\
&\quad {} + 0.15 \cdot \mathrm{nadh}_{\mathrm{z18\_cell}} + 0.15 \cdot \mathrm{nadh}_{\mathrm{z19\_cell}} + 0.15 \cdot \mathrm{nadh}_{\mathrm{z20\_cell}} \\[1ex]
\mathrm{nadp}_{\mathrm{pc\_cell}} &= 0.1 \cdot \mathrm{nadp}_{\mathrm{z14\_cell}} + 0.15 \cdot \mathrm{nadp}_{\mathrm{z15\_cell}} + 0.15 \cdot \mathrm{nadp}_{\mathrm{z16\_cell}} + 0.15 \cdot \mathrm{nadp}_{\mathrm{z17\_cell}} \\
&\quad {} + 0.15 \cdot \mathrm{nadp}_{\mathrm{z18\_cell}} + 0.15 \cdot \mathrm{nadp}_{\mathrm{z19\_cell}} + 0.15 \cdot \mathrm{nadp}_{\mathrm{z20\_cell}} \\[1ex]
\mathrm{nadph}_{\mathrm{pc\_cell}} &= 0.1 \cdot \mathrm{nadph}_{\mathrm{z14\_cell}} + 0.15 \cdot \mathrm{nadph}_{\mathrm{z15\_cell}} + 0.15 \cdot \mathrm{nadph}_{\mathrm{z16\_cell}} + 0.15 \cdot \mathrm{nadph}_{\mathrm{z17\_cell}} \\
&\quad {} + 0.15 \cdot \mathrm{nadph}_{\mathrm{z18\_cell}} + 0.15 \cdot \mathrm{nadph}_{\mathrm{z19\_cell}} + 0.15 \cdot \mathrm{nadph}_{\mathrm{z20\_cell}} \\[1ex]
\mathrm{ros}_{\mathrm{pc\_cell}} &= 0.1 \cdot \mathrm{ros}_{\mathrm{z14\_cell}} + 0.15 \cdot \mathrm{ros}_{\mathrm{z15\_cell}} + 0.15 \cdot \mathrm{ros}_{\mathrm{z16\_cell}} + 0.15 \cdot \mathrm{ros}_{\mathrm{z17\_cell}} \\
&\quad {} + 0.15 \cdot \mathrm{ros}_{\mathrm{z18\_cell}} + 0.15 \cdot \mathrm{ros}_{\mathrm{z19\_cell}} + 0.15 \cdot \mathrm{ros}_{\mathrm{z20\_cell}} \\[1ex]
\mathrm{gsh}_{\mathrm{pc\_cell}} &= 0.1 \cdot \mathrm{gsh}_{\mathrm{z14\_cell}} + 0.15 \cdot \mathrm{gsh}_{\mathrm{z15\_cell}} + 0.15 \cdot \mathrm{gsh}_{\mathrm{z16\_cell}} + 0.15 \cdot \mathrm{gsh}_{\mathrm{z17\_cell}} \\
&\quad {} + 0.15 \cdot \mathrm{gsh}_{\mathrm{z18\_cell}} + 0.15 \cdot \mathrm{gsh}_{\mathrm{z19\_cell}} + 0.15 \cdot \mathrm{gsh}_{\mathrm{z20\_cell}} \\[1ex]
\mathrm{gssg}_{\mathrm{pc\_cell}} &= 0.1 \cdot \mathrm{gssg}_{\mathrm{z14\_cell}} + 0.15 \cdot \mathrm{gssg}_{\mathrm{z15\_cell}} + 0.15 \cdot \mathrm{gssg}_{\mathrm{z16\_cell}} + 0.15 \cdot \mathrm{gssg}_{\mathrm{z17\_cell}} \\
&\quad {} + 0.15 \cdot \mathrm{gssg}_{\mathrm{z18\_cell}} + 0.15 \cdot \mathrm{gssg}_{\mathrm{z19\_cell}} + 0.15 \cdot \mathrm{gssg}_{\mathrm{z20\_cell}} \\[1ex]
k_{\mathrm{pc\_cell}} &= 0.1 \cdot k_{\mathrm{z14\_cell}} + 0.15 \cdot k_{\mathrm{z15\_cell}} + 0.15 \cdot k_{\mathrm{z16\_cell}} + 0.15 \cdot k_{\mathrm{z17\_cell}} \\
&\quad {} + 0.15 \cdot k_{\mathrm{z18\_cell}} + 0.15 \cdot k_{\mathrm{z19\_cell}} + 0.15 \cdot k_{\mathrm{z20\_cell}} \\[1ex]
\mathrm{alt}_{\mathrm{pc\_cell}} &= 0.1 \cdot \mathrm{alt}_{\mathrm{z14\_cell}} + 0.15 \cdot \mathrm{alt}_{\mathrm{z15\_cell}} + 0.15 \cdot \mathrm{alt}_{\mathrm{z16\_cell}} + 0.15 \cdot \mathrm{alt}_{\mathrm{z17\_cell}} \\
&\quad {} + 0.15 \cdot \mathrm{alt}_{\mathrm{z18\_cell}} + 0.15 \cdot \mathrm{alt}_{\mathrm{z19\_cell}} + 0.15 \cdot \mathrm{alt}_{\mathrm{z20\_cell}} \\[1ex]
\mathrm{ast}_{\mathrm{pc\_cell}} &= 0.1 \cdot \mathrm{ast}_{\mathrm{z14\_cell}} + 0.15 \cdot \mathrm{ast}_{\mathrm{z15\_cell}} + 0.15 \cdot \mathrm{ast}_{\mathrm{z16\_cell}} + 0.15 \cdot \mathrm{ast}_{\mathrm{z17\_cell}} \\
&\quad {} + 0.15 \cdot \mathrm{ast}_{\mathrm{z18\_cell}} + 0.15 \cdot \mathrm{ast}_{\mathrm{z19\_cell}} + 0.15 \cdot \mathrm{ast}_{\mathrm{z20\_cell}} \\[1ex]
\mathrm{ldh}_{\mathrm{pc\_cell}} &= 0.1 \cdot \mathrm{ldh}_{\mathrm{z14\_cell}} + 0.15 \cdot \mathrm{ldh}_{\mathrm{z15\_cell}} + 0.15 \cdot \mathrm{ldh}_{\mathrm{z16\_cell}} + 0.15 \cdot \mathrm{ldh}_{\mathrm{z17\_cell}} \\
&\quad {} + 0.15 \cdot \mathrm{ldh}_{\mathrm{z18\_cell}} + 0.15 \cdot \mathrm{ldh}_{\mathrm{z19\_cell}} + 0.15 \cdot \mathrm{ldh}_{\mathrm{z20\_cell}} \\[1ex]
f_{\mathrm{alive\_pc}} &= 0.1 \cdot f_{\mathrm{alive\_z14}} + 0.15 \cdot f_{\mathrm{alive\_z15}} + 0.15 \cdot f_{\mathrm{alive\_z16}} + 0.15 \cdot f_{\mathrm{alive\_z17}} \\
&\quad {} + 0.15 \cdot f_{\mathrm{alive\_z18}} + 0.15 \cdot f_{\mathrm{alive\_z19}} + 0.15 \cdot f_{\mathrm{alive\_z20}} \\[1ex]
\mathrm{pH}_{\mathrm{pc}} &= 3 - \log_{10}\mathopen{}\left(\frac{h_{\mathrm{pc}}}{1}\right) \\[1ex]
\mathrm{pO2}_{\mathrm{pc}} &= \frac{\mathrm{o2}_{\mathrm{pc}}}{\alpha_{\mathrm{o2}}} \\[1ex]
\mathrm{pCO2}_{\mathrm{pc}} &= \frac{\mathrm{co2}_{\mathrm{pc}}}{\alpha_{\mathrm{co2}}} \\[1ex]
\mathrm{alt}_{\mathrm{act\_pc}} &= \mathrm{alt}_{\mathrm{pc}} \cdot a_{\mathrm{alt}} \\[1ex]
\mathrm{ast}_{\mathrm{act\_pc}} &= \mathrm{ast}_{\mathrm{pc}} \cdot a_{\mathrm{ast}} \\[1ex]
\mathrm{ldh}_{\mathrm{act\_pc}} &= \mathrm{ldh}_{\mathrm{pc}} \cdot a_{\mathrm{ldh}} \\[1ex]
\mathrm{bile}_{\mathrm{rate}} &= 1000000 \cdot \mathopen{}\left(\frac{f_{\mathrm{T}} \cdot f_{\mathrm{alive\_z1}} \cdot V_{\mathrm{cell\_z1}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BILE}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z1\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z1\_cell}}} + \frac{\frac{\mathrm{BS}_{\mathrm{chol}} \cdot f_{\mathrm{T}} \cdot f_{\mathrm{alive\_z1}} \cdot V_{\mathrm{cell\_z1}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z1\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z1\_cell}}} \cdot \mathrm{atp}_{\mathrm{z1\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z1\_cell}}} + \frac{f_{\mathrm{T}} \cdot f_{\mathrm{alive\_z2}} \cdot V_{\mathrm{cell\_z2}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BILE}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z2\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z2\_cell}}} + \frac{\frac{\mathrm{BS}_{\mathrm{chol}} \cdot f_{\mathrm{T}} \cdot f_{\mathrm{alive\_z2}} \cdot V_{\mathrm{cell\_z2}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z2\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z2\_cell}}} \cdot \mathrm{atp}_{\mathrm{z2\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z2\_cell}}} + \frac{f_{\mathrm{T}} \cdot f_{\mathrm{alive\_z3}} \cdot V_{\mathrm{cell\_z3}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BILE}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z3\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z3\_cell}}} + \frac{\frac{\mathrm{BS}_{\mathrm{chol}} \cdot f_{\mathrm{T}} \cdot f_{\mathrm{alive\_z3}} \cdot V_{\mathrm{cell\_z3}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z3\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z3\_cell}}} \cdot \mathrm{atp}_{\mathrm{z3\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z3\_cell}}} + \frac{f_{\mathrm{T}} \cdot f_{\mathrm{alive\_z4}} \cdot V_{\mathrm{cell\_z4}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BILE}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z4\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z4\_cell}}} + \frac{\frac{\mathrm{BS}_{\mathrm{chol}} \cdot f_{\mathrm{T}} \cdot f_{\mathrm{alive\_z4}} \cdot V_{\mathrm{cell\_z4}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z4\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z4\_cell}}} \cdot \mathrm{atp}_{\mathrm{z4\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z4\_cell}}} + \frac{f_{\mathrm{T}} \cdot f_{\mathrm{alive\_z5}} \cdot V_{\mathrm{cell\_z5}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BILE}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z5\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z5\_cell}}} + \frac{\frac{\mathrm{BS}_{\mathrm{chol}} \cdot f_{\mathrm{T}} \cdot f_{\mathrm{alive\_z5}} \cdot V_{\mathrm{cell\_z5}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z5\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z5\_cell}}} \cdot \mathrm{atp}_{\mathrm{z5\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z5\_cell}}} + \frac{f_{\mathrm{T}} \cdot f_{\mathrm{alive\_z6}} \cdot V_{\mathrm{cell\_z6}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BILE}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z6\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z6\_cell}}} + \frac{\frac{\mathrm{BS}_{\mathrm{chol}} \cdot f_{\mathrm{T}} \cdot f_{\mathrm{alive\_z6}} \cdot V_{\mathrm{cell\_z6}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z6\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z6\_cell}}} \cdot \mathrm{atp}_{\mathrm{z6\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z6\_cell}}} + \frac{f_{\mathrm{T}} \cdot f_{\mathrm{alive\_z7}} \cdot V_{\mathrm{cell\_z7}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BILE}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z7\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z7\_cell}}} + \frac{\frac{\mathrm{BS}_{\mathrm{chol}} \cdot f_{\mathrm{T}} \cdot f_{\mathrm{alive\_z7}} \cdot V_{\mathrm{cell\_z7}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z7\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z7\_cell}}} \cdot \mathrm{atp}_{\mathrm{z7\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z7\_cell}}} + \frac{f_{\mathrm{T}} \cdot f_{\mathrm{alive\_z8}} \cdot V_{\mathrm{cell\_z8}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BILE}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z8\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z8\_cell}}} + \frac{\frac{\mathrm{BS}_{\mathrm{chol}} \cdot f_{\mathrm{T}} \cdot f_{\mathrm{alive\_z8}} \cdot V_{\mathrm{cell\_z8}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z8\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z8\_cell}}} \cdot \mathrm{atp}_{\mathrm{z8\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z8\_cell}}} + \frac{f_{\mathrm{T}} \cdot f_{\mathrm{alive\_z9}} \cdot V_{\mathrm{cell\_z9}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BILE}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z9\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z9\_cell}}} + \frac{\frac{\mathrm{BS}_{\mathrm{chol}} \cdot f_{\mathrm{T}} \cdot f_{\mathrm{alive\_z9}} \cdot V_{\mathrm{cell\_z9}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z9\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z9\_cell}}} \cdot \mathrm{atp}_{\mathrm{z9\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z9\_cell}}} + \frac{f_{\mathrm{T}} \cdot f_{\mathrm{alive\_z10}} \cdot V_{\mathrm{cell\_z10}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BILE}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z10\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z10\_cell}}} + \frac{\frac{\mathrm{BS}_{\mathrm{chol}} \cdot f_{\mathrm{T}} \cdot f_{\mathrm{alive\_z10}} \cdot V_{\mathrm{cell\_z10}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z10\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z10\_cell}}} \cdot \mathrm{atp}_{\mathrm{z10\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z10\_cell}}} + \frac{f_{\mathrm{T}} \cdot f_{\mathrm{alive\_z11}} \cdot V_{\mathrm{cell\_z11}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BILE}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z11\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z11\_cell}}} + \frac{\frac{\mathrm{BS}_{\mathrm{chol}} \cdot f_{\mathrm{T}} \cdot f_{\mathrm{alive\_z11}} \cdot V_{\mathrm{cell\_z11}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z11\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z11\_cell}}} \cdot \mathrm{atp}_{\mathrm{z11\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z11\_cell}}} + \frac{f_{\mathrm{T}} \cdot f_{\mathrm{alive\_z12}} \cdot V_{\mathrm{cell\_z12}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BILE}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z12\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z12\_cell}}} + \frac{\frac{\mathrm{BS}_{\mathrm{chol}} \cdot f_{\mathrm{T}} \cdot f_{\mathrm{alive\_z12}} \cdot V_{\mathrm{cell\_z12}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z12\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z12\_cell}}} \cdot \mathrm{atp}_{\mathrm{z12\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z12\_cell}}} + \frac{f_{\mathrm{T}} \cdot f_{\mathrm{alive\_z13}} \cdot V_{\mathrm{cell\_z13}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BILE}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z13\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z13\_cell}}} + \frac{\frac{\mathrm{BS}_{\mathrm{chol}} \cdot f_{\mathrm{T}} \cdot f_{\mathrm{alive\_z13}} \cdot V_{\mathrm{cell\_z13}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z13\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z13\_cell}}} \cdot \mathrm{atp}_{\mathrm{z13\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z13\_cell}}} + \frac{f_{\mathrm{T}} \cdot f_{\mathrm{alive\_z14}} \cdot V_{\mathrm{cell\_z14}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BILE}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z14\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z14\_cell}}} + \frac{\frac{\mathrm{BS}_{\mathrm{chol}} \cdot f_{\mathrm{T}} \cdot f_{\mathrm{alive\_z14}} \cdot V_{\mathrm{cell\_z14}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z14\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z14\_cell}}} \cdot \mathrm{atp}_{\mathrm{z14\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z14\_cell}}} + \frac{f_{\mathrm{T}} \cdot f_{\mathrm{alive\_z15}} \cdot V_{\mathrm{cell\_z15}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BILE}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z15\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z15\_cell}}} + \frac{\frac{\mathrm{BS}_{\mathrm{chol}} \cdot f_{\mathrm{T}} \cdot f_{\mathrm{alive\_z15}} \cdot V_{\mathrm{cell\_z15}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z15\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z15\_cell}}} \cdot \mathrm{atp}_{\mathrm{z15\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z15\_cell}}} + \frac{f_{\mathrm{T}} \cdot f_{\mathrm{alive\_z16}} \cdot V_{\mathrm{cell\_z16}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BILE}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z16\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z16\_cell}}} + \frac{\frac{\mathrm{BS}_{\mathrm{chol}} \cdot f_{\mathrm{T}} \cdot f_{\mathrm{alive\_z16}} \cdot V_{\mathrm{cell\_z16}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z16\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z16\_cell}}} \cdot \mathrm{atp}_{\mathrm{z16\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z16\_cell}}} + \frac{f_{\mathrm{T}} \cdot f_{\mathrm{alive\_z17}} \cdot V_{\mathrm{cell\_z17}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BILE}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z17\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z17\_cell}}} + \frac{\frac{\mathrm{BS}_{\mathrm{chol}} \cdot f_{\mathrm{T}} \cdot f_{\mathrm{alive\_z17}} \cdot V_{\mathrm{cell\_z17}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z17\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z17\_cell}}} \cdot \mathrm{atp}_{\mathrm{z17\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z17\_cell}}} + \frac{f_{\mathrm{T}} \cdot f_{\mathrm{alive\_z18}} \cdot V_{\mathrm{cell\_z18}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BILE}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z18\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z18\_cell}}} + \frac{\frac{\mathrm{BS}_{\mathrm{chol}} \cdot f_{\mathrm{T}} \cdot f_{\mathrm{alive\_z18}} \cdot V_{\mathrm{cell\_z18}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z18\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z18\_cell}}} \cdot \mathrm{atp}_{\mathrm{z18\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z18\_cell}}} + \frac{f_{\mathrm{T}} \cdot f_{\mathrm{alive\_z19}} \cdot V_{\mathrm{cell\_z19}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BILE}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z19\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z19\_cell}}} + \frac{\frac{\mathrm{BS}_{\mathrm{chol}} \cdot f_{\mathrm{T}} \cdot f_{\mathrm{alive\_z19}} \cdot V_{\mathrm{cell\_z19}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z19\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z19\_cell}}} \cdot \mathrm{atp}_{\mathrm{z19\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z19\_cell}}} + \frac{f_{\mathrm{T}} \cdot f_{\mathrm{alive\_z20}} \cdot V_{\mathrm{cell\_z20}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BILE}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z20\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z20\_cell}}} + \frac{\frac{\mathrm{BS}_{\mathrm{chol}} \cdot f_{\mathrm{T}} \cdot f_{\mathrm{alive\_z20}} \cdot V_{\mathrm{cell\_z20}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z20\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z20\_cell}}} \cdot \mathrm{atp}_{\mathrm{z20\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z20\_cell}}}\right) \\[1ex]
\mathrm{bile} &= 1000000 \cdot \mathopen{}\left(\mathrm{Vbile}_{\mathrm{z1}} + \mathrm{Vbile}_{\mathrm{z2}} + \mathrm{Vbile}_{\mathrm{z3}} + \mathrm{Vbile}_{\mathrm{z4}} + \mathrm{Vbile}_{\mathrm{z5}} + \mathrm{Vbile}_{\mathrm{z6}} + \mathrm{Vbile}_{\mathrm{z7}} + \mathrm{Vbile}_{\mathrm{z8}} + \mathrm{Vbile}_{\mathrm{z9}} + \mathrm{Vbile}_{\mathrm{z10}} + \mathrm{Vbile}_{\mathrm{z11}} + \mathrm{Vbile}_{\mathrm{z12}} + \mathrm{Vbile}_{\mathrm{z13}} + \mathrm{Vbile}_{\mathrm{z14}} + \mathrm{Vbile}_{\mathrm{z15}} + \mathrm{Vbile}_{\mathrm{z16}} + \mathrm{Vbile}_{\mathrm{z17}} + \mathrm{Vbile}_{\mathrm{z18}} + \mathrm{Vbile}_{\mathrm{z19}} + \mathrm{Vbile}_{\mathrm{z20}}\right) \\[1ex]
\mathrm{bile}_{\mathrm{per\_mass}} &= \frac{\mathrm{bile}}{1000 \cdot M_{\mathrm{li}}} \\[1ex]
f_{\mathrm{D\_o2}} &= \exp\mathopen{}\left(k_{\mathrm{D\_O2}} \cdot \mathopen{}\left(T - T_{\mathrm{ref}}\right)\right) \\[1ex]
\mathrm{DO}_{2} &= Q_{\mathrm{pump}} \cdot \mathopen{}\left(\mathrm{o2}_{\mathrm{in}} + \mathrm{hbo2}_{\mathrm{in}}\right) \\[1ex]
\mathrm{ATP}_{\mathrm{per\_mass}} &= \frac{f_{\mathrm{alive\_z1}} \cdot V_{\mathrm{cell\_z1}} \cdot \mathrm{atp}_{\mathrm{z1\_cell}} + f_{\mathrm{alive\_z2}} \cdot V_{\mathrm{cell\_z2}} \cdot \mathrm{atp}_{\mathrm{z2\_cell}} + f_{\mathrm{alive\_z3}} \cdot V_{\mathrm{cell\_z3}} \cdot \mathrm{atp}_{\mathrm{z3\_cell}} + f_{\mathrm{alive\_z4}} \cdot V_{\mathrm{cell\_z4}} \cdot \mathrm{atp}_{\mathrm{z4\_cell}} + f_{\mathrm{alive\_z5}} \cdot V_{\mathrm{cell\_z5}} \cdot \mathrm{atp}_{\mathrm{z5\_cell}} + f_{\mathrm{alive\_z6}} \cdot V_{\mathrm{cell\_z6}} \cdot \mathrm{atp}_{\mathrm{z6\_cell}} + f_{\mathrm{alive\_z7}} \cdot V_{\mathrm{cell\_z7}} \cdot \mathrm{atp}_{\mathrm{z7\_cell}} + f_{\mathrm{alive\_z8}} \cdot V_{\mathrm{cell\_z8}} \cdot \mathrm{atp}_{\mathrm{z8\_cell}} + f_{\mathrm{alive\_z9}} \cdot V_{\mathrm{cell\_z9}} \cdot \mathrm{atp}_{\mathrm{z9\_cell}} + f_{\mathrm{alive\_z10}} \cdot V_{\mathrm{cell\_z10}} \cdot \mathrm{atp}_{\mathrm{z10\_cell}} + f_{\mathrm{alive\_z11}} \cdot V_{\mathrm{cell\_z11}} \cdot \mathrm{atp}_{\mathrm{z11\_cell}} + f_{\mathrm{alive\_z12}} \cdot V_{\mathrm{cell\_z12}} \cdot \mathrm{atp}_{\mathrm{z12\_cell}} + f_{\mathrm{alive\_z13}} \cdot V_{\mathrm{cell\_z13}} \cdot \mathrm{atp}_{\mathrm{z13\_cell}} + f_{\mathrm{alive\_z14}} \cdot V_{\mathrm{cell\_z14}} \cdot \mathrm{atp}_{\mathrm{z14\_cell}} + f_{\mathrm{alive\_z15}} \cdot V_{\mathrm{cell\_z15}} \cdot \mathrm{atp}_{\mathrm{z15\_cell}} + f_{\mathrm{alive\_z16}} \cdot V_{\mathrm{cell\_z16}} \cdot \mathrm{atp}_{\mathrm{z16\_cell}} + f_{\mathrm{alive\_z17}} \cdot V_{\mathrm{cell\_z17}} \cdot \mathrm{atp}_{\mathrm{z17\_cell}} + f_{\mathrm{alive\_z18}} \cdot V_{\mathrm{cell\_z18}} \cdot \mathrm{atp}_{\mathrm{z18\_cell}} + f_{\mathrm{alive\_z19}} \cdot V_{\mathrm{cell\_z19}} \cdot \mathrm{atp}_{\mathrm{z19\_cell}} + f_{\mathrm{alive\_z20}} \cdot V_{\mathrm{cell\_z20}} \cdot \mathrm{atp}_{\mathrm{z20\_cell}}}{M_{\mathrm{li}}} \\[1ex]
s_{\mathrm{wi}} &= \frac{\mathrm{WIT}}{\mathrm{WIT} + \mathrm{WI}_{\mathrm{ref}}} \cdot \exp\mathopen{}\left(-\mathrm{WI}_{\mathrm{k}} \cdot f_{\mathrm{T}} \cdot t\right) \\[1ex]
\mathrm{bile}_{\mathrm{rate\_per\_mass}} &= \frac{\mathrm{bile}_{\mathrm{rate}}}{1000 \cdot M_{\mathrm{li}}} \\[1ex]
\mathrm{hmgb1}_{\mathrm{area\_pp}} &= \frac{\mathrm{HMGB1}_{\mathrm{area}} \cdot \mathopen{}\left(0.15 \cdot \mathrm{hmgb1}_{\mathrm{z1\_cell}} + 0.15 \cdot \mathrm{hmgb1}_{\mathrm{z2\_cell}} + 0.15 \cdot \mathrm{hmgb1}_{\mathrm{z3\_cell}} + 0.15 \cdot \mathrm{hmgb1}_{\mathrm{z4\_cell}} + 0.15 \cdot \mathrm{hmgb1}_{\mathrm{z5\_cell}} + 0.15 \cdot \mathrm{hmgb1}_{\mathrm{z6\_cell}} + 0.1 \cdot \mathrm{hmgb1}_{\mathrm{z7\_cell}}\right)}{\mathrm{HMGB1}_{\mathrm{content}}} \\[1ex]
\mathrm{hmgb1}_{\mathrm{area\_pc}} &= \frac{\mathrm{HMGB1}_{\mathrm{area}} \cdot \mathopen{}\left(0.1 \cdot \mathrm{hmgb1}_{\mathrm{z14\_cell}} + 0.15 \cdot \mathrm{hmgb1}_{\mathrm{z15\_cell}} + 0.15 \cdot \mathrm{hmgb1}_{\mathrm{z16\_cell}} + 0.15 \cdot \mathrm{hmgb1}_{\mathrm{z17\_cell}} + 0.15 \cdot \mathrm{hmgb1}_{\mathrm{z18\_cell}} + 0.15 \cdot \mathrm{hmgb1}_{\mathrm{z19\_cell}} + 0.15 \cdot \mathrm{hmgb1}_{\mathrm{z20\_cell}}\right)}{\mathrm{HMGB1}_{\mathrm{content}}} \\[1ex]
\mathrm{pH}_{\mathrm{z1}} &= 3 - \log_{10}\mathopen{}\left(\frac{h_{\mathrm{vas\_z1}}}{1}\right) \\[1ex]
v_{\mathrm{nec\_z1}} &= f_{\mathrm{nec\_donor}} \cdot \mathrm{NEC}_{\mathrm{k}} \cdot \mathrm{M01}_{\mathrm{\_f\_T}} \cdot \mathrm{dmg}_{\mathrm{z1}} + \mathrm{WI}_{\mathrm{nec}} \cdot s_{\mathrm{wi}} \\[1ex]
s_{\mathrm{hyp\_z1}} &= \begin{cases} 1 & \text{if } \mathrm{o2}_{\mathrm{z1\_cell}} \leq 0 \\ \frac{\mathrm{ROSP}_{\mathrm{o2}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}}}{\mathrm{ROSP}_{\mathrm{o2}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}} + \mathrm{o2}_{\mathrm{z1\_cell}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}}} & \text{otherwise} \end{cases} \\[1ex]
s_{\mathrm{sig\_z1}} &= \frac{\mathrm{damp}_{\mathrm{vas\_z1}}}{\mathrm{DAMP}_{\mathrm{Km}} + \mathrm{damp}_{\mathrm{vas\_z1}}} \\[1ex]
s_{\mathrm{atp\_z1}} &= \begin{cases} 1 & \text{if } \mathrm{atp}_{\mathrm{z1\_cell}} \leq 0 \\ \frac{\mathrm{NEC}_{\mathrm{atp}}^{\mathrm{NEC}_{\mathrm{n\_atp}}}}{\mathrm{NEC}_{\mathrm{atp}}^{\mathrm{NEC}_{\mathrm{n\_atp}}} + \mathrm{atp}_{\mathrm{z1\_cell}}^{\mathrm{NEC}_{\mathrm{n\_atp}}}} & \text{otherwise} \end{cases} \\[1ex]
\mathrm{pH}_{\mathrm{z2}} &= 3 - \log_{10}\mathopen{}\left(\frac{h_{\mathrm{vas\_z2}}}{1}\right) \\[1ex]
v_{\mathrm{nec\_z2}} &= f_{\mathrm{nec\_donor}} \cdot \mathrm{NEC}_{\mathrm{k}} \cdot \mathrm{M02}_{\mathrm{\_f\_T}} \cdot \mathrm{dmg}_{\mathrm{z2}} + \mathrm{WI}_{\mathrm{nec}} \cdot s_{\mathrm{wi}} \\[1ex]
s_{\mathrm{hyp\_z2}} &= \begin{cases} 1 & \text{if } \mathrm{o2}_{\mathrm{z2\_cell}} \leq 0 \\ \frac{\mathrm{ROSP}_{\mathrm{o2}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}}}{\mathrm{ROSP}_{\mathrm{o2}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}} + \mathrm{o2}_{\mathrm{z2\_cell}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}}} & \text{otherwise} \end{cases} \\[1ex]
s_{\mathrm{sig\_z2}} &= \frac{\mathrm{damp}_{\mathrm{vas\_z2}}}{\mathrm{DAMP}_{\mathrm{Km}} + \mathrm{damp}_{\mathrm{vas\_z2}}} \\[1ex]
s_{\mathrm{atp\_z2}} &= \begin{cases} 1 & \text{if } \mathrm{atp}_{\mathrm{z2\_cell}} \leq 0 \\ \frac{\mathrm{NEC}_{\mathrm{atp}}^{\mathrm{NEC}_{\mathrm{n\_atp}}}}{\mathrm{NEC}_{\mathrm{atp}}^{\mathrm{NEC}_{\mathrm{n\_atp}}} + \mathrm{atp}_{\mathrm{z2\_cell}}^{\mathrm{NEC}_{\mathrm{n\_atp}}}} & \text{otherwise} \end{cases} \\[1ex]
\mathrm{pH}_{\mathrm{z3}} &= 3 - \log_{10}\mathopen{}\left(\frac{h_{\mathrm{vas\_z3}}}{1}\right) \\[1ex]
v_{\mathrm{nec\_z3}} &= f_{\mathrm{nec\_donor}} \cdot \mathrm{NEC}_{\mathrm{k}} \cdot \mathrm{M03}_{\mathrm{\_f\_T}} \cdot \mathrm{dmg}_{\mathrm{z3}} + \mathrm{WI}_{\mathrm{nec}} \cdot s_{\mathrm{wi}} \\[1ex]
s_{\mathrm{hyp\_z3}} &= \begin{cases} 1 & \text{if } \mathrm{o2}_{\mathrm{z3\_cell}} \leq 0 \\ \frac{\mathrm{ROSP}_{\mathrm{o2}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}}}{\mathrm{ROSP}_{\mathrm{o2}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}} + \mathrm{o2}_{\mathrm{z3\_cell}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}}} & \text{otherwise} \end{cases} \\[1ex]
s_{\mathrm{sig\_z3}} &= \frac{\mathrm{damp}_{\mathrm{vas\_z3}}}{\mathrm{DAMP}_{\mathrm{Km}} + \mathrm{damp}_{\mathrm{vas\_z3}}} \\[1ex]
s_{\mathrm{atp\_z3}} &= \begin{cases} 1 & \text{if } \mathrm{atp}_{\mathrm{z3\_cell}} \leq 0 \\ \frac{\mathrm{NEC}_{\mathrm{atp}}^{\mathrm{NEC}_{\mathrm{n\_atp}}}}{\mathrm{NEC}_{\mathrm{atp}}^{\mathrm{NEC}_{\mathrm{n\_atp}}} + \mathrm{atp}_{\mathrm{z3\_cell}}^{\mathrm{NEC}_{\mathrm{n\_atp}}}} & \text{otherwise} \end{cases} \\[1ex]
\mathrm{pH}_{\mathrm{z4}} &= 3 - \log_{10}\mathopen{}\left(\frac{h_{\mathrm{vas\_z4}}}{1}\right) \\[1ex]
v_{\mathrm{nec\_z4}} &= f_{\mathrm{nec\_donor}} \cdot \mathrm{NEC}_{\mathrm{k}} \cdot \mathrm{M04}_{\mathrm{\_f\_T}} \cdot \mathrm{dmg}_{\mathrm{z4}} + \mathrm{WI}_{\mathrm{nec}} \cdot s_{\mathrm{wi}} \\[1ex]
s_{\mathrm{hyp\_z4}} &= \begin{cases} 1 & \text{if } \mathrm{o2}_{\mathrm{z4\_cell}} \leq 0 \\ \frac{\mathrm{ROSP}_{\mathrm{o2}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}}}{\mathrm{ROSP}_{\mathrm{o2}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}} + \mathrm{o2}_{\mathrm{z4\_cell}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}}} & \text{otherwise} \end{cases} \\[1ex]
s_{\mathrm{sig\_z4}} &= \frac{\mathrm{damp}_{\mathrm{vas\_z4}}}{\mathrm{DAMP}_{\mathrm{Km}} + \mathrm{damp}_{\mathrm{vas\_z4}}} \\[1ex]
s_{\mathrm{atp\_z4}} &= \begin{cases} 1 & \text{if } \mathrm{atp}_{\mathrm{z4\_cell}} \leq 0 \\ \frac{\mathrm{NEC}_{\mathrm{atp}}^{\mathrm{NEC}_{\mathrm{n\_atp}}}}{\mathrm{NEC}_{\mathrm{atp}}^{\mathrm{NEC}_{\mathrm{n\_atp}}} + \mathrm{atp}_{\mathrm{z4\_cell}}^{\mathrm{NEC}_{\mathrm{n\_atp}}}} & \text{otherwise} \end{cases} \\[1ex]
\mathrm{pH}_{\mathrm{z5}} &= 3 - \log_{10}\mathopen{}\left(\frac{h_{\mathrm{vas\_z5}}}{1}\right) \\[1ex]
v_{\mathrm{nec\_z5}} &= f_{\mathrm{nec\_donor}} \cdot \mathrm{NEC}_{\mathrm{k}} \cdot \mathrm{M05}_{\mathrm{\_f\_T}} \cdot \mathrm{dmg}_{\mathrm{z5}} + \mathrm{WI}_{\mathrm{nec}} \cdot s_{\mathrm{wi}} \\[1ex]
s_{\mathrm{hyp\_z5}} &= \begin{cases} 1 & \text{if } \mathrm{o2}_{\mathrm{z5\_cell}} \leq 0 \\ \frac{\mathrm{ROSP}_{\mathrm{o2}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}}}{\mathrm{ROSP}_{\mathrm{o2}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}} + \mathrm{o2}_{\mathrm{z5\_cell}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}}} & \text{otherwise} \end{cases} \\[1ex]
s_{\mathrm{sig\_z5}} &= \frac{\mathrm{damp}_{\mathrm{vas\_z5}}}{\mathrm{DAMP}_{\mathrm{Km}} + \mathrm{damp}_{\mathrm{vas\_z5}}} \\[1ex]
s_{\mathrm{atp\_z5}} &= \begin{cases} 1 & \text{if } \mathrm{atp}_{\mathrm{z5\_cell}} \leq 0 \\ \frac{\mathrm{NEC}_{\mathrm{atp}}^{\mathrm{NEC}_{\mathrm{n\_atp}}}}{\mathrm{NEC}_{\mathrm{atp}}^{\mathrm{NEC}_{\mathrm{n\_atp}}} + \mathrm{atp}_{\mathrm{z5\_cell}}^{\mathrm{NEC}_{\mathrm{n\_atp}}}} & \text{otherwise} \end{cases} \\[1ex]
\mathrm{pH}_{\mathrm{z6}} &= 3 - \log_{10}\mathopen{}\left(\frac{h_{\mathrm{vas\_z6}}}{1}\right) \\[1ex]
v_{\mathrm{nec\_z6}} &= f_{\mathrm{nec\_donor}} \cdot \mathrm{NEC}_{\mathrm{k}} \cdot \mathrm{M06}_{\mathrm{\_f\_T}} \cdot \mathrm{dmg}_{\mathrm{z6}} + \mathrm{WI}_{\mathrm{nec}} \cdot s_{\mathrm{wi}} \\[1ex]
s_{\mathrm{hyp\_z6}} &= \begin{cases} 1 & \text{if } \mathrm{o2}_{\mathrm{z6\_cell}} \leq 0 \\ \frac{\mathrm{ROSP}_{\mathrm{o2}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}}}{\mathrm{ROSP}_{\mathrm{o2}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}} + \mathrm{o2}_{\mathrm{z6\_cell}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}}} & \text{otherwise} \end{cases} \\[1ex]
s_{\mathrm{sig\_z6}} &= \frac{\mathrm{damp}_{\mathrm{vas\_z6}}}{\mathrm{DAMP}_{\mathrm{Km}} + \mathrm{damp}_{\mathrm{vas\_z6}}} \\[1ex]
s_{\mathrm{atp\_z6}} &= \begin{cases} 1 & \text{if } \mathrm{atp}_{\mathrm{z6\_cell}} \leq 0 \\ \frac{\mathrm{NEC}_{\mathrm{atp}}^{\mathrm{NEC}_{\mathrm{n\_atp}}}}{\mathrm{NEC}_{\mathrm{atp}}^{\mathrm{NEC}_{\mathrm{n\_atp}}} + \mathrm{atp}_{\mathrm{z6\_cell}}^{\mathrm{NEC}_{\mathrm{n\_atp}}}} & \text{otherwise} \end{cases} \\[1ex]
\mathrm{pH}_{\mathrm{z7}} &= 3 - \log_{10}\mathopen{}\left(\frac{h_{\mathrm{vas\_z7}}}{1}\right) \\[1ex]
v_{\mathrm{nec\_z7}} &= f_{\mathrm{nec\_donor}} \cdot \mathrm{NEC}_{\mathrm{k}} \cdot \mathrm{M07}_{\mathrm{\_f\_T}} \cdot \mathrm{dmg}_{\mathrm{z7}} + \mathrm{WI}_{\mathrm{nec}} \cdot s_{\mathrm{wi}} \\[1ex]
s_{\mathrm{hyp\_z7}} &= \begin{cases} 1 & \text{if } \mathrm{o2}_{\mathrm{z7\_cell}} \leq 0 \\ \frac{\mathrm{ROSP}_{\mathrm{o2}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}}}{\mathrm{ROSP}_{\mathrm{o2}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}} + \mathrm{o2}_{\mathrm{z7\_cell}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}}} & \text{otherwise} \end{cases} \\[1ex]
s_{\mathrm{sig\_z7}} &= \frac{\mathrm{damp}_{\mathrm{vas\_z7}}}{\mathrm{DAMP}_{\mathrm{Km}} + \mathrm{damp}_{\mathrm{vas\_z7}}} \\[1ex]
s_{\mathrm{atp\_z7}} &= \begin{cases} 1 & \text{if } \mathrm{atp}_{\mathrm{z7\_cell}} \leq 0 \\ \frac{\mathrm{NEC}_{\mathrm{atp}}^{\mathrm{NEC}_{\mathrm{n\_atp}}}}{\mathrm{NEC}_{\mathrm{atp}}^{\mathrm{NEC}_{\mathrm{n\_atp}}} + \mathrm{atp}_{\mathrm{z7\_cell}}^{\mathrm{NEC}_{\mathrm{n\_atp}}}} & \text{otherwise} \end{cases} \\[1ex]
\mathrm{pH}_{\mathrm{z8}} &= 3 - \log_{10}\mathopen{}\left(\frac{h_{\mathrm{vas\_z8}}}{1}\right) \\[1ex]
v_{\mathrm{nec\_z8}} &= f_{\mathrm{nec\_donor}} \cdot \mathrm{NEC}_{\mathrm{k}} \cdot \mathrm{M08}_{\mathrm{\_f\_T}} \cdot \mathrm{dmg}_{\mathrm{z8}} + \mathrm{WI}_{\mathrm{nec}} \cdot s_{\mathrm{wi}} \\[1ex]
s_{\mathrm{hyp\_z8}} &= \begin{cases} 1 & \text{if } \mathrm{o2}_{\mathrm{z8\_cell}} \leq 0 \\ \frac{\mathrm{ROSP}_{\mathrm{o2}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}}}{\mathrm{ROSP}_{\mathrm{o2}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}} + \mathrm{o2}_{\mathrm{z8\_cell}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}}} & \text{otherwise} \end{cases} \\[1ex]
s_{\mathrm{sig\_z8}} &= \frac{\mathrm{damp}_{\mathrm{vas\_z8}}}{\mathrm{DAMP}_{\mathrm{Km}} + \mathrm{damp}_{\mathrm{vas\_z8}}} \\[1ex]
s_{\mathrm{atp\_z8}} &= \begin{cases} 1 & \text{if } \mathrm{atp}_{\mathrm{z8\_cell}} \leq 0 \\ \frac{\mathrm{NEC}_{\mathrm{atp}}^{\mathrm{NEC}_{\mathrm{n\_atp}}}}{\mathrm{NEC}_{\mathrm{atp}}^{\mathrm{NEC}_{\mathrm{n\_atp}}} + \mathrm{atp}_{\mathrm{z8\_cell}}^{\mathrm{NEC}_{\mathrm{n\_atp}}}} & \text{otherwise} \end{cases} \\[1ex]
\mathrm{pH}_{\mathrm{z9}} &= 3 - \log_{10}\mathopen{}\left(\frac{h_{\mathrm{vas\_z9}}}{1}\right) \\[1ex]
v_{\mathrm{nec\_z9}} &= f_{\mathrm{nec\_donor}} \cdot \mathrm{NEC}_{\mathrm{k}} \cdot \mathrm{M09}_{\mathrm{\_f\_T}} \cdot \mathrm{dmg}_{\mathrm{z9}} + \mathrm{WI}_{\mathrm{nec}} \cdot s_{\mathrm{wi}} \\[1ex]
s_{\mathrm{hyp\_z9}} &= \begin{cases} 1 & \text{if } \mathrm{o2}_{\mathrm{z9\_cell}} \leq 0 \\ \frac{\mathrm{ROSP}_{\mathrm{o2}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}}}{\mathrm{ROSP}_{\mathrm{o2}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}} + \mathrm{o2}_{\mathrm{z9\_cell}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}}} & \text{otherwise} \end{cases} \\[1ex]
s_{\mathrm{sig\_z9}} &= \frac{\mathrm{damp}_{\mathrm{vas\_z9}}}{\mathrm{DAMP}_{\mathrm{Km}} + \mathrm{damp}_{\mathrm{vas\_z9}}} \\[1ex]
s_{\mathrm{atp\_z9}} &= \begin{cases} 1 & \text{if } \mathrm{atp}_{\mathrm{z9\_cell}} \leq 0 \\ \frac{\mathrm{NEC}_{\mathrm{atp}}^{\mathrm{NEC}_{\mathrm{n\_atp}}}}{\mathrm{NEC}_{\mathrm{atp}}^{\mathrm{NEC}_{\mathrm{n\_atp}}} + \mathrm{atp}_{\mathrm{z9\_cell}}^{\mathrm{NEC}_{\mathrm{n\_atp}}}} & \text{otherwise} \end{cases} \\[1ex]
\mathrm{pH}_{\mathrm{z10}} &= 3 - \log_{10}\mathopen{}\left(\frac{h_{\mathrm{vas\_z10}}}{1}\right) \\[1ex]
v_{\mathrm{nec\_z10}} &= f_{\mathrm{nec\_donor}} \cdot \mathrm{NEC}_{\mathrm{k}} \cdot \mathrm{M10}_{\mathrm{\_f\_T}} \cdot \mathrm{dmg}_{\mathrm{z10}} + \mathrm{WI}_{\mathrm{nec}} \cdot s_{\mathrm{wi}} \\[1ex]
s_{\mathrm{hyp\_z10}} &= \begin{cases} 1 & \text{if } \mathrm{o2}_{\mathrm{z10\_cell}} \leq 0 \\ \frac{\mathrm{ROSP}_{\mathrm{o2}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}}}{\mathrm{ROSP}_{\mathrm{o2}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}} + \mathrm{o2}_{\mathrm{z10\_cell}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}}} & \text{otherwise} \end{cases} \\[1ex]
s_{\mathrm{sig\_z10}} &= \frac{\mathrm{damp}_{\mathrm{vas\_z10}}}{\mathrm{DAMP}_{\mathrm{Km}} + \mathrm{damp}_{\mathrm{vas\_z10}}} \\[1ex]
s_{\mathrm{atp\_z10}} &= \begin{cases} 1 & \text{if } \mathrm{atp}_{\mathrm{z10\_cell}} \leq 0 \\ \frac{\mathrm{NEC}_{\mathrm{atp}}^{\mathrm{NEC}_{\mathrm{n\_atp}}}}{\mathrm{NEC}_{\mathrm{atp}}^{\mathrm{NEC}_{\mathrm{n\_atp}}} + \mathrm{atp}_{\mathrm{z10\_cell}}^{\mathrm{NEC}_{\mathrm{n\_atp}}}} & \text{otherwise} \end{cases} \\[1ex]
\mathrm{pH}_{\mathrm{z11}} &= 3 - \log_{10}\mathopen{}\left(\frac{h_{\mathrm{vas\_z11}}}{1}\right) \\[1ex]
v_{\mathrm{nec\_z11}} &= f_{\mathrm{nec\_donor}} \cdot \mathrm{NEC}_{\mathrm{k}} \cdot \mathrm{M11}_{\mathrm{\_f\_T}} \cdot \mathrm{dmg}_{\mathrm{z11}} + \mathrm{WI}_{\mathrm{nec}} \cdot s_{\mathrm{wi}} \\[1ex]
s_{\mathrm{hyp\_z11}} &= \begin{cases} 1 & \text{if } \mathrm{o2}_{\mathrm{z11\_cell}} \leq 0 \\ \frac{\mathrm{ROSP}_{\mathrm{o2}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}}}{\mathrm{ROSP}_{\mathrm{o2}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}} + \mathrm{o2}_{\mathrm{z11\_cell}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}}} & \text{otherwise} \end{cases} \\[1ex]
s_{\mathrm{sig\_z11}} &= \frac{\mathrm{damp}_{\mathrm{vas\_z11}}}{\mathrm{DAMP}_{\mathrm{Km}} + \mathrm{damp}_{\mathrm{vas\_z11}}} \\[1ex]
s_{\mathrm{atp\_z11}} &= \begin{cases} 1 & \text{if } \mathrm{atp}_{\mathrm{z11\_cell}} \leq 0 \\ \frac{\mathrm{NEC}_{\mathrm{atp}}^{\mathrm{NEC}_{\mathrm{n\_atp}}}}{\mathrm{NEC}_{\mathrm{atp}}^{\mathrm{NEC}_{\mathrm{n\_atp}}} + \mathrm{atp}_{\mathrm{z11\_cell}}^{\mathrm{NEC}_{\mathrm{n\_atp}}}} & \text{otherwise} \end{cases} \\[1ex]
\mathrm{pH}_{\mathrm{z12}} &= 3 - \log_{10}\mathopen{}\left(\frac{h_{\mathrm{vas\_z12}}}{1}\right) \\[1ex]
v_{\mathrm{nec\_z12}} &= f_{\mathrm{nec\_donor}} \cdot \mathrm{NEC}_{\mathrm{k}} \cdot \mathrm{M12}_{\mathrm{\_f\_T}} \cdot \mathrm{dmg}_{\mathrm{z12}} + \mathrm{WI}_{\mathrm{nec}} \cdot s_{\mathrm{wi}} \\[1ex]
s_{\mathrm{hyp\_z12}} &= \begin{cases} 1 & \text{if } \mathrm{o2}_{\mathrm{z12\_cell}} \leq 0 \\ \frac{\mathrm{ROSP}_{\mathrm{o2}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}}}{\mathrm{ROSP}_{\mathrm{o2}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}} + \mathrm{o2}_{\mathrm{z12\_cell}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}}} & \text{otherwise} \end{cases} \\[1ex]
s_{\mathrm{sig\_z12}} &= \frac{\mathrm{damp}_{\mathrm{vas\_z12}}}{\mathrm{DAMP}_{\mathrm{Km}} + \mathrm{damp}_{\mathrm{vas\_z12}}} \\[1ex]
s_{\mathrm{atp\_z12}} &= \begin{cases} 1 & \text{if } \mathrm{atp}_{\mathrm{z12\_cell}} \leq 0 \\ \frac{\mathrm{NEC}_{\mathrm{atp}}^{\mathrm{NEC}_{\mathrm{n\_atp}}}}{\mathrm{NEC}_{\mathrm{atp}}^{\mathrm{NEC}_{\mathrm{n\_atp}}} + \mathrm{atp}_{\mathrm{z12\_cell}}^{\mathrm{NEC}_{\mathrm{n\_atp}}}} & \text{otherwise} \end{cases} \\[1ex]
\mathrm{pH}_{\mathrm{z13}} &= 3 - \log_{10}\mathopen{}\left(\frac{h_{\mathrm{vas\_z13}}}{1}\right) \\[1ex]
v_{\mathrm{nec\_z13}} &= f_{\mathrm{nec\_donor}} \cdot \mathrm{NEC}_{\mathrm{k}} \cdot \mathrm{M13}_{\mathrm{\_f\_T}} \cdot \mathrm{dmg}_{\mathrm{z13}} + \mathrm{WI}_{\mathrm{nec}} \cdot s_{\mathrm{wi}} \\[1ex]
s_{\mathrm{hyp\_z13}} &= \begin{cases} 1 & \text{if } \mathrm{o2}_{\mathrm{z13\_cell}} \leq 0 \\ \frac{\mathrm{ROSP}_{\mathrm{o2}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}}}{\mathrm{ROSP}_{\mathrm{o2}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}} + \mathrm{o2}_{\mathrm{z13\_cell}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}}} & \text{otherwise} \end{cases} \\[1ex]
s_{\mathrm{sig\_z13}} &= \frac{\mathrm{damp}_{\mathrm{vas\_z13}}}{\mathrm{DAMP}_{\mathrm{Km}} + \mathrm{damp}_{\mathrm{vas\_z13}}} \\[1ex]
s_{\mathrm{atp\_z13}} &= \begin{cases} 1 & \text{if } \mathrm{atp}_{\mathrm{z13\_cell}} \leq 0 \\ \frac{\mathrm{NEC}_{\mathrm{atp}}^{\mathrm{NEC}_{\mathrm{n\_atp}}}}{\mathrm{NEC}_{\mathrm{atp}}^{\mathrm{NEC}_{\mathrm{n\_atp}}} + \mathrm{atp}_{\mathrm{z13\_cell}}^{\mathrm{NEC}_{\mathrm{n\_atp}}}} & \text{otherwise} \end{cases} \\[1ex]
\mathrm{pH}_{\mathrm{z14}} &= 3 - \log_{10}\mathopen{}\left(\frac{h_{\mathrm{vas\_z14}}}{1}\right) \\[1ex]
v_{\mathrm{nec\_z14}} &= f_{\mathrm{nec\_donor}} \cdot \mathrm{NEC}_{\mathrm{k}} \cdot \mathrm{M14}_{\mathrm{\_f\_T}} \cdot \mathrm{dmg}_{\mathrm{z14}} + \mathrm{WI}_{\mathrm{nec}} \cdot s_{\mathrm{wi}} \\[1ex]
s_{\mathrm{hyp\_z14}} &= \begin{cases} 1 & \text{if } \mathrm{o2}_{\mathrm{z14\_cell}} \leq 0 \\ \frac{\mathrm{ROSP}_{\mathrm{o2}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}}}{\mathrm{ROSP}_{\mathrm{o2}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}} + \mathrm{o2}_{\mathrm{z14\_cell}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}}} & \text{otherwise} \end{cases} \\[1ex]
s_{\mathrm{sig\_z14}} &= \frac{\mathrm{damp}_{\mathrm{vas\_z14}}}{\mathrm{DAMP}_{\mathrm{Km}} + \mathrm{damp}_{\mathrm{vas\_z14}}} \\[1ex]
s_{\mathrm{atp\_z14}} &= \begin{cases} 1 & \text{if } \mathrm{atp}_{\mathrm{z14\_cell}} \leq 0 \\ \frac{\mathrm{NEC}_{\mathrm{atp}}^{\mathrm{NEC}_{\mathrm{n\_atp}}}}{\mathrm{NEC}_{\mathrm{atp}}^{\mathrm{NEC}_{\mathrm{n\_atp}}} + \mathrm{atp}_{\mathrm{z14\_cell}}^{\mathrm{NEC}_{\mathrm{n\_atp}}}} & \text{otherwise} \end{cases} \\[1ex]
\mathrm{pH}_{\mathrm{z15}} &= 3 - \log_{10}\mathopen{}\left(\frac{h_{\mathrm{vas\_z15}}}{1}\right) \\[1ex]
v_{\mathrm{nec\_z15}} &= f_{\mathrm{nec\_donor}} \cdot \mathrm{NEC}_{\mathrm{k}} \cdot \mathrm{M15}_{\mathrm{\_f\_T}} \cdot \mathrm{dmg}_{\mathrm{z15}} + \mathrm{WI}_{\mathrm{nec}} \cdot s_{\mathrm{wi}} \\[1ex]
s_{\mathrm{hyp\_z15}} &= \begin{cases} 1 & \text{if } \mathrm{o2}_{\mathrm{z15\_cell}} \leq 0 \\ \frac{\mathrm{ROSP}_{\mathrm{o2}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}}}{\mathrm{ROSP}_{\mathrm{o2}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}} + \mathrm{o2}_{\mathrm{z15\_cell}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}}} & \text{otherwise} \end{cases} \\[1ex]
s_{\mathrm{sig\_z15}} &= \frac{\mathrm{damp}_{\mathrm{vas\_z15}}}{\mathrm{DAMP}_{\mathrm{Km}} + \mathrm{damp}_{\mathrm{vas\_z15}}} \\[1ex]
s_{\mathrm{atp\_z15}} &= \begin{cases} 1 & \text{if } \mathrm{atp}_{\mathrm{z15\_cell}} \leq 0 \\ \frac{\mathrm{NEC}_{\mathrm{atp}}^{\mathrm{NEC}_{\mathrm{n\_atp}}}}{\mathrm{NEC}_{\mathrm{atp}}^{\mathrm{NEC}_{\mathrm{n\_atp}}} + \mathrm{atp}_{\mathrm{z15\_cell}}^{\mathrm{NEC}_{\mathrm{n\_atp}}}} & \text{otherwise} \end{cases} \\[1ex]
\mathrm{pH}_{\mathrm{z16}} &= 3 - \log_{10}\mathopen{}\left(\frac{h_{\mathrm{vas\_z16}}}{1}\right) \\[1ex]
v_{\mathrm{nec\_z16}} &= f_{\mathrm{nec\_donor}} \cdot \mathrm{NEC}_{\mathrm{k}} \cdot \mathrm{M16}_{\mathrm{\_f\_T}} \cdot \mathrm{dmg}_{\mathrm{z16}} + \mathrm{WI}_{\mathrm{nec}} \cdot s_{\mathrm{wi}} \\[1ex]
s_{\mathrm{hyp\_z16}} &= \begin{cases} 1 & \text{if } \mathrm{o2}_{\mathrm{z16\_cell}} \leq 0 \\ \frac{\mathrm{ROSP}_{\mathrm{o2}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}}}{\mathrm{ROSP}_{\mathrm{o2}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}} + \mathrm{o2}_{\mathrm{z16\_cell}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}}} & \text{otherwise} \end{cases} \\[1ex]
s_{\mathrm{sig\_z16}} &= \frac{\mathrm{damp}_{\mathrm{vas\_z16}}}{\mathrm{DAMP}_{\mathrm{Km}} + \mathrm{damp}_{\mathrm{vas\_z16}}} \\[1ex]
s_{\mathrm{atp\_z16}} &= \begin{cases} 1 & \text{if } \mathrm{atp}_{\mathrm{z16\_cell}} \leq 0 \\ \frac{\mathrm{NEC}_{\mathrm{atp}}^{\mathrm{NEC}_{\mathrm{n\_atp}}}}{\mathrm{NEC}_{\mathrm{atp}}^{\mathrm{NEC}_{\mathrm{n\_atp}}} + \mathrm{atp}_{\mathrm{z16\_cell}}^{\mathrm{NEC}_{\mathrm{n\_atp}}}} & \text{otherwise} \end{cases} \\[1ex]
\mathrm{pH}_{\mathrm{z17}} &= 3 - \log_{10}\mathopen{}\left(\frac{h_{\mathrm{vas\_z17}}}{1}\right) \\[1ex]
v_{\mathrm{nec\_z17}} &= f_{\mathrm{nec\_donor}} \cdot \mathrm{NEC}_{\mathrm{k}} \cdot \mathrm{M17}_{\mathrm{\_f\_T}} \cdot \mathrm{dmg}_{\mathrm{z17}} + \mathrm{WI}_{\mathrm{nec}} \cdot s_{\mathrm{wi}} \\[1ex]
s_{\mathrm{hyp\_z17}} &= \begin{cases} 1 & \text{if } \mathrm{o2}_{\mathrm{z17\_cell}} \leq 0 \\ \frac{\mathrm{ROSP}_{\mathrm{o2}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}}}{\mathrm{ROSP}_{\mathrm{o2}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}} + \mathrm{o2}_{\mathrm{z17\_cell}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}}} & \text{otherwise} \end{cases} \\[1ex]
s_{\mathrm{sig\_z17}} &= \frac{\mathrm{damp}_{\mathrm{vas\_z17}}}{\mathrm{DAMP}_{\mathrm{Km}} + \mathrm{damp}_{\mathrm{vas\_z17}}} \\[1ex]
s_{\mathrm{atp\_z17}} &= \begin{cases} 1 & \text{if } \mathrm{atp}_{\mathrm{z17\_cell}} \leq 0 \\ \frac{\mathrm{NEC}_{\mathrm{atp}}^{\mathrm{NEC}_{\mathrm{n\_atp}}}}{\mathrm{NEC}_{\mathrm{atp}}^{\mathrm{NEC}_{\mathrm{n\_atp}}} + \mathrm{atp}_{\mathrm{z17\_cell}}^{\mathrm{NEC}_{\mathrm{n\_atp}}}} & \text{otherwise} \end{cases} \\[1ex]
\mathrm{pH}_{\mathrm{z18}} &= 3 - \log_{10}\mathopen{}\left(\frac{h_{\mathrm{vas\_z18}}}{1}\right) \\[1ex]
v_{\mathrm{nec\_z18}} &= f_{\mathrm{nec\_donor}} \cdot \mathrm{NEC}_{\mathrm{k}} \cdot \mathrm{M18}_{\mathrm{\_f\_T}} \cdot \mathrm{dmg}_{\mathrm{z18}} + \mathrm{WI}_{\mathrm{nec}} \cdot s_{\mathrm{wi}} \\[1ex]
s_{\mathrm{hyp\_z18}} &= \begin{cases} 1 & \text{if } \mathrm{o2}_{\mathrm{z18\_cell}} \leq 0 \\ \frac{\mathrm{ROSP}_{\mathrm{o2}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}}}{\mathrm{ROSP}_{\mathrm{o2}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}} + \mathrm{o2}_{\mathrm{z18\_cell}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}}} & \text{otherwise} \end{cases} \\[1ex]
s_{\mathrm{sig\_z18}} &= \frac{\mathrm{damp}_{\mathrm{vas\_z18}}}{\mathrm{DAMP}_{\mathrm{Km}} + \mathrm{damp}_{\mathrm{vas\_z18}}} \\[1ex]
s_{\mathrm{atp\_z18}} &= \begin{cases} 1 & \text{if } \mathrm{atp}_{\mathrm{z18\_cell}} \leq 0 \\ \frac{\mathrm{NEC}_{\mathrm{atp}}^{\mathrm{NEC}_{\mathrm{n\_atp}}}}{\mathrm{NEC}_{\mathrm{atp}}^{\mathrm{NEC}_{\mathrm{n\_atp}}} + \mathrm{atp}_{\mathrm{z18\_cell}}^{\mathrm{NEC}_{\mathrm{n\_atp}}}} & \text{otherwise} \end{cases} \\[1ex]
\mathrm{pH}_{\mathrm{z19}} &= 3 - \log_{10}\mathopen{}\left(\frac{h_{\mathrm{vas\_z19}}}{1}\right) \\[1ex]
v_{\mathrm{nec\_z19}} &= f_{\mathrm{nec\_donor}} \cdot \mathrm{NEC}_{\mathrm{k}} \cdot \mathrm{M19}_{\mathrm{\_f\_T}} \cdot \mathrm{dmg}_{\mathrm{z19}} + \mathrm{WI}_{\mathrm{nec}} \cdot s_{\mathrm{wi}} \\[1ex]
s_{\mathrm{hyp\_z19}} &= \begin{cases} 1 & \text{if } \mathrm{o2}_{\mathrm{z19\_cell}} \leq 0 \\ \frac{\mathrm{ROSP}_{\mathrm{o2}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}}}{\mathrm{ROSP}_{\mathrm{o2}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}} + \mathrm{o2}_{\mathrm{z19\_cell}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}}} & \text{otherwise} \end{cases} \\[1ex]
s_{\mathrm{sig\_z19}} &= \frac{\mathrm{damp}_{\mathrm{vas\_z19}}}{\mathrm{DAMP}_{\mathrm{Km}} + \mathrm{damp}_{\mathrm{vas\_z19}}} \\[1ex]
s_{\mathrm{atp\_z19}} &= \begin{cases} 1 & \text{if } \mathrm{atp}_{\mathrm{z19\_cell}} \leq 0 \\ \frac{\mathrm{NEC}_{\mathrm{atp}}^{\mathrm{NEC}_{\mathrm{n\_atp}}}}{\mathrm{NEC}_{\mathrm{atp}}^{\mathrm{NEC}_{\mathrm{n\_atp}}} + \mathrm{atp}_{\mathrm{z19\_cell}}^{\mathrm{NEC}_{\mathrm{n\_atp}}}} & \text{otherwise} \end{cases} \\[1ex]
\mathrm{pH}_{\mathrm{z20}} &= 3 - \log_{10}\mathopen{}\left(\frac{h_{\mathrm{vas\_z20}}}{1}\right) \\[1ex]
v_{\mathrm{nec\_z20}} &= f_{\mathrm{nec\_donor}} \cdot \mathrm{NEC}_{\mathrm{k}} \cdot \mathrm{M20}_{\mathrm{\_f\_T}} \cdot \mathrm{dmg}_{\mathrm{z20}} + \mathrm{WI}_{\mathrm{nec}} \cdot s_{\mathrm{wi}} \\[1ex]
s_{\mathrm{hyp\_z20}} &= \begin{cases} 1 & \text{if } \mathrm{o2}_{\mathrm{z20\_cell}} \leq 0 \\ \frac{\mathrm{ROSP}_{\mathrm{o2}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}}}{\mathrm{ROSP}_{\mathrm{o2}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}} + \mathrm{o2}_{\mathrm{z20\_cell}}^{\mathrm{ROSP}_{\mathrm{n\_o2}}}} & \text{otherwise} \end{cases} \\[1ex]
s_{\mathrm{sig\_z20}} &= \frac{\mathrm{damp}_{\mathrm{vas\_z20}}}{\mathrm{DAMP}_{\mathrm{Km}} + \mathrm{damp}_{\mathrm{vas\_z20}}} \\[1ex]
s_{\mathrm{atp\_z20}} &= \begin{cases} 1 & \text{if } \mathrm{atp}_{\mathrm{z20\_cell}} \leq 0 \\ \frac{\mathrm{NEC}_{\mathrm{atp}}^{\mathrm{NEC}_{\mathrm{n\_atp}}}}{\mathrm{NEC}_{\mathrm{atp}}^{\mathrm{NEC}_{\mathrm{n\_atp}}} + \mathrm{atp}_{\mathrm{z20\_cell}}^{\mathrm{NEC}_{\mathrm{n\_atp}}}} & \text{otherwise} \end{cases} \\[1ex]
\mathrm{VO}_{2} &= v_{\mathrm{O2IM\_z1}} + v_{\mathrm{O2IM\_z2}} + v_{\mathrm{O2IM\_z3}} + v_{\mathrm{O2IM\_z4}} \\
&\quad {} + v_{\mathrm{O2IM\_z5}} + v_{\mathrm{O2IM\_z6}} + v_{\mathrm{O2IM\_z7}} + v_{\mathrm{O2IM\_z8}} \\
&\quad {} + v_{\mathrm{O2IM\_z9}} + v_{\mathrm{O2IM\_z10}} + v_{\mathrm{O2IM\_z11}} + v_{\mathrm{O2IM\_z12}} \\
&\quad {} + v_{\mathrm{O2IM\_z13}} + v_{\mathrm{O2IM\_z14}} + v_{\mathrm{O2IM\_z15}} + v_{\mathrm{O2IM\_z16}} \\
&\quad {} + v_{\mathrm{O2IM\_z17}} + v_{\mathrm{O2IM\_z18}} + v_{\mathrm{O2IM\_z19}} + v_{\mathrm{O2IM\_z20}} \\
&\quad {} + v_{\mathrm{HBUP\_z1}} + v_{\mathrm{HBUP\_z2}} + v_{\mathrm{HBUP\_z3}} + v_{\mathrm{HBUP\_z4}} \\
&\quad {} + v_{\mathrm{HBUP\_z5}} + v_{\mathrm{HBUP\_z6}} + v_{\mathrm{HBUP\_z7}} + v_{\mathrm{HBUP\_z8}} \\
&\quad {} + v_{\mathrm{HBUP\_z9}} + v_{\mathrm{HBUP\_z10}} + v_{\mathrm{HBUP\_z11}} + v_{\mathrm{HBUP\_z12}} \\
&\quad {} + v_{\mathrm{HBUP\_z13}} + v_{\mathrm{HBUP\_z14}} + v_{\mathrm{HBUP\_z15}} + v_{\mathrm{HBUP\_z16}} \\
&\quad {} + v_{\mathrm{HBUP\_z17}} + v_{\mathrm{HBUP\_z18}} + v_{\mathrm{HBUP\_z19}} + v_{\mathrm{HBUP\_z20}} \\[1ex]
\mathrm{VO2}_{\mathrm{per\_mass}} &= \frac{\mathrm{VO}_{2}}{M_{\mathrm{li}}}
\end{aligned}
$$

## Reactions

| Rate | Id | Name | Equation | Modifiers |
| --- | --- | --- | --- | --- |
| $v_{\mathrm{BUF\_res}}$ | `BUF_res` | bicarbonate buffer (res) | $h_{\mathrm{res}} + \mathrm{hco3}_{\mathrm{res}} \rightleftharpoons \mathrm{co2}_{\mathrm{res}}$ |  |
| $v_{\mathrm{BUF\_in}}$ | `BUF_in` | bicarbonate buffer (in) | $h_{\mathrm{in}} + \mathrm{hco3}_{\mathrm{in}} \rightleftharpoons \mathrm{co2}_{\mathrm{in}}$ |  |
| $v_{\mathrm{BUF\_out}}$ | `BUF_out` | bicarbonate buffer (out) | $h_{\mathrm{out}} + \mathrm{hco3}_{\mathrm{out}} \rightleftharpoons \mathrm{co2}_{\mathrm{out}}$ |  |
| $v_{\mathrm{OXY\_in}}$ | `OXY_in` | oxygenator | $\varnothing \rightleftharpoons \mathrm{o2}_{\mathrm{in}}$ |  |
| $v_{\mathrm{OXY\_co2\_in}}$ | `OXY_co2_in` | oxygenator (CO2) | $\mathrm{co2}_{\mathrm{in}} \rightleftharpoons \varnothing$ |  |
| $v_{\mathrm{FLOW\_glc\_vas\_z1\_vas\_z2}}$ | `FLOW_glc_vas_z1_vas_z2` | flow of glucose in the vascular space from z1 to z2 | $\mathrm{glc}_{\mathrm{vas\_z1}} \longrightarrow \mathrm{glc}_{\mathrm{vas\_z2}}$ |  |
| $v_{\mathrm{FLOW\_glc\_vas\_z2\_vas\_z3}}$ | `FLOW_glc_vas_z2_vas_z3` | flow of glucose in the vascular space from z2 to z3 | $\mathrm{glc}_{\mathrm{vas\_z2}} \longrightarrow \mathrm{glc}_{\mathrm{vas\_z3}}$ |  |
| $v_{\mathrm{FLOW\_glc\_vas\_z3\_vas\_z4}}$ | `FLOW_glc_vas_z3_vas_z4` | flow of glucose in the vascular space from z3 to z4 | $\mathrm{glc}_{\mathrm{vas\_z3}} \longrightarrow \mathrm{glc}_{\mathrm{vas\_z4}}$ |  |
| $v_{\mathrm{FLOW\_glc\_vas\_z4\_vas\_z5}}$ | `FLOW_glc_vas_z4_vas_z5` | flow of glucose in the vascular space from z4 to z5 | $\mathrm{glc}_{\mathrm{vas\_z4}} \longrightarrow \mathrm{glc}_{\mathrm{vas\_z5}}$ |  |
| $v_{\mathrm{FLOW\_glc\_vas\_z5\_vas\_z6}}$ | `FLOW_glc_vas_z5_vas_z6` | flow of glucose in the vascular space from z5 to z6 | $\mathrm{glc}_{\mathrm{vas\_z5}} \longrightarrow \mathrm{glc}_{\mathrm{vas\_z6}}$ |  |
| $v_{\mathrm{FLOW\_glc\_vas\_z6\_vas\_z7}}$ | `FLOW_glc_vas_z6_vas_z7` | flow of glucose in the vascular space from z6 to z7 | $\mathrm{glc}_{\mathrm{vas\_z6}} \longrightarrow \mathrm{glc}_{\mathrm{vas\_z7}}$ |  |
| $v_{\mathrm{FLOW\_glc\_vas\_z7\_vas\_z8}}$ | `FLOW_glc_vas_z7_vas_z8` | flow of glucose in the vascular space from z7 to z8 | $\mathrm{glc}_{\mathrm{vas\_z7}} \longrightarrow \mathrm{glc}_{\mathrm{vas\_z8}}$ |  |
| $v_{\mathrm{FLOW\_glc\_vas\_z8\_vas\_z9}}$ | `FLOW_glc_vas_z8_vas_z9` | flow of glucose in the vascular space from z8 to z9 | $\mathrm{glc}_{\mathrm{vas\_z8}} \longrightarrow \mathrm{glc}_{\mathrm{vas\_z9}}$ |  |
| $v_{\mathrm{FLOW\_glc\_vas\_z9\_vas\_z10}}$ | `FLOW_glc_vas_z9_vas_z10` | flow of glucose in the vascular space from z9 to z10 | $\mathrm{glc}_{\mathrm{vas\_z9}} \longrightarrow \mathrm{glc}_{\mathrm{vas\_z10}}$ |  |
| $v_{\mathrm{FLOW\_glc\_vas\_z10\_vas\_z11}}$ | `FLOW_glc_vas_z10_vas_z11` | flow of glucose in the vascular space from z10 to z11 | $\mathrm{glc}_{\mathrm{vas\_z10}} \longrightarrow \mathrm{glc}_{\mathrm{vas\_z11}}$ |  |
| $v_{\mathrm{FLOW\_glc\_vas\_z11\_vas\_z12}}$ | `FLOW_glc_vas_z11_vas_z12` | flow of glucose in the vascular space from z11 to z12 | $\mathrm{glc}_{\mathrm{vas\_z11}} \longrightarrow \mathrm{glc}_{\mathrm{vas\_z12}}$ |  |
| $v_{\mathrm{FLOW\_glc\_vas\_z12\_vas\_z13}}$ | `FLOW_glc_vas_z12_vas_z13` | flow of glucose in the vascular space from z12 to z13 | $\mathrm{glc}_{\mathrm{vas\_z12}} \longrightarrow \mathrm{glc}_{\mathrm{vas\_z13}}$ |  |
| $v_{\mathrm{FLOW\_glc\_vas\_z13\_vas\_z14}}$ | `FLOW_glc_vas_z13_vas_z14` | flow of glucose in the vascular space from z13 to z14 | $\mathrm{glc}_{\mathrm{vas\_z13}} \longrightarrow \mathrm{glc}_{\mathrm{vas\_z14}}$ |  |
| $v_{\mathrm{FLOW\_glc\_vas\_z14\_vas\_z15}}$ | `FLOW_glc_vas_z14_vas_z15` | flow of glucose in the vascular space from z14 to z15 | $\mathrm{glc}_{\mathrm{vas\_z14}} \longrightarrow \mathrm{glc}_{\mathrm{vas\_z15}}$ |  |
| $v_{\mathrm{FLOW\_glc\_vas\_z15\_vas\_z16}}$ | `FLOW_glc_vas_z15_vas_z16` | flow of glucose in the vascular space from z15 to z16 | $\mathrm{glc}_{\mathrm{vas\_z15}} \longrightarrow \mathrm{glc}_{\mathrm{vas\_z16}}$ |  |
| $v_{\mathrm{FLOW\_glc\_vas\_z16\_vas\_z17}}$ | `FLOW_glc_vas_z16_vas_z17` | flow of glucose in the vascular space from z16 to z17 | $\mathrm{glc}_{\mathrm{vas\_z16}} \longrightarrow \mathrm{glc}_{\mathrm{vas\_z17}}$ |  |
| $v_{\mathrm{FLOW\_glc\_vas\_z17\_vas\_z18}}$ | `FLOW_glc_vas_z17_vas_z18` | flow of glucose in the vascular space from z17 to z18 | $\mathrm{glc}_{\mathrm{vas\_z17}} \longrightarrow \mathrm{glc}_{\mathrm{vas\_z18}}$ |  |
| $v_{\mathrm{FLOW\_glc\_vas\_z18\_vas\_z19}}$ | `FLOW_glc_vas_z18_vas_z19` | flow of glucose in the vascular space from z18 to z19 | $\mathrm{glc}_{\mathrm{vas\_z18}} \longrightarrow \mathrm{glc}_{\mathrm{vas\_z19}}$ |  |
| $v_{\mathrm{FLOW\_glc\_vas\_z19\_vas\_z20}}$ | `FLOW_glc_vas_z19_vas_z20` | flow of glucose in the vascular space from z19 to z20 | $\mathrm{glc}_{\mathrm{vas\_z19}} \longrightarrow \mathrm{glc}_{\mathrm{vas\_z20}}$ |  |
| $v_{\mathrm{FLOW\_o2\_vas\_z1\_vas\_z2}}$ | `FLOW_o2_vas_z1_vas_z2` | flow of oxygen in the vascular space from z1 to z2 | $\mathrm{o2}_{\mathrm{vas\_z1}} \longrightarrow \mathrm{o2}_{\mathrm{vas\_z2}}$ |  |
| $v_{\mathrm{FLOW\_o2\_vas\_z2\_vas\_z3}}$ | `FLOW_o2_vas_z2_vas_z3` | flow of oxygen in the vascular space from z2 to z3 | $\mathrm{o2}_{\mathrm{vas\_z2}} \longrightarrow \mathrm{o2}_{\mathrm{vas\_z3}}$ |  |
| $v_{\mathrm{FLOW\_o2\_vas\_z3\_vas\_z4}}$ | `FLOW_o2_vas_z3_vas_z4` | flow of oxygen in the vascular space from z3 to z4 | $\mathrm{o2}_{\mathrm{vas\_z3}} \longrightarrow \mathrm{o2}_{\mathrm{vas\_z4}}$ |  |
| $v_{\mathrm{FLOW\_o2\_vas\_z4\_vas\_z5}}$ | `FLOW_o2_vas_z4_vas_z5` | flow of oxygen in the vascular space from z4 to z5 | $\mathrm{o2}_{\mathrm{vas\_z4}} \longrightarrow \mathrm{o2}_{\mathrm{vas\_z5}}$ |  |
| $v_{\mathrm{FLOW\_o2\_vas\_z5\_vas\_z6}}$ | `FLOW_o2_vas_z5_vas_z6` | flow of oxygen in the vascular space from z5 to z6 | $\mathrm{o2}_{\mathrm{vas\_z5}} \longrightarrow \mathrm{o2}_{\mathrm{vas\_z6}}$ |  |
| $v_{\mathrm{FLOW\_o2\_vas\_z6\_vas\_z7}}$ | `FLOW_o2_vas_z6_vas_z7` | flow of oxygen in the vascular space from z6 to z7 | $\mathrm{o2}_{\mathrm{vas\_z6}} \longrightarrow \mathrm{o2}_{\mathrm{vas\_z7}}$ |  |
| $v_{\mathrm{FLOW\_o2\_vas\_z7\_vas\_z8}}$ | `FLOW_o2_vas_z7_vas_z8` | flow of oxygen in the vascular space from z7 to z8 | $\mathrm{o2}_{\mathrm{vas\_z7}} \longrightarrow \mathrm{o2}_{\mathrm{vas\_z8}}$ |  |
| $v_{\mathrm{FLOW\_o2\_vas\_z8\_vas\_z9}}$ | `FLOW_o2_vas_z8_vas_z9` | flow of oxygen in the vascular space from z8 to z9 | $\mathrm{o2}_{\mathrm{vas\_z8}} \longrightarrow \mathrm{o2}_{\mathrm{vas\_z9}}$ |  |
| $v_{\mathrm{FLOW\_o2\_vas\_z9\_vas\_z10}}$ | `FLOW_o2_vas_z9_vas_z10` | flow of oxygen in the vascular space from z9 to z10 | $\mathrm{o2}_{\mathrm{vas\_z9}} \longrightarrow \mathrm{o2}_{\mathrm{vas\_z10}}$ |  |
| $v_{\mathrm{FLOW\_o2\_vas\_z10\_vas\_z11}}$ | `FLOW_o2_vas_z10_vas_z11` | flow of oxygen in the vascular space from z10 to z11 | $\mathrm{o2}_{\mathrm{vas\_z10}} \longrightarrow \mathrm{o2}_{\mathrm{vas\_z11}}$ |  |
| $v_{\mathrm{FLOW\_o2\_vas\_z11\_vas\_z12}}$ | `FLOW_o2_vas_z11_vas_z12` | flow of oxygen in the vascular space from z11 to z12 | $\mathrm{o2}_{\mathrm{vas\_z11}} \longrightarrow \mathrm{o2}_{\mathrm{vas\_z12}}$ |  |
| $v_{\mathrm{FLOW\_o2\_vas\_z12\_vas\_z13}}$ | `FLOW_o2_vas_z12_vas_z13` | flow of oxygen in the vascular space from z12 to z13 | $\mathrm{o2}_{\mathrm{vas\_z12}} \longrightarrow \mathrm{o2}_{\mathrm{vas\_z13}}$ |  |
| $v_{\mathrm{FLOW\_o2\_vas\_z13\_vas\_z14}}$ | `FLOW_o2_vas_z13_vas_z14` | flow of oxygen in the vascular space from z13 to z14 | $\mathrm{o2}_{\mathrm{vas\_z13}} \longrightarrow \mathrm{o2}_{\mathrm{vas\_z14}}$ |  |
| $v_{\mathrm{FLOW\_o2\_vas\_z14\_vas\_z15}}$ | `FLOW_o2_vas_z14_vas_z15` | flow of oxygen in the vascular space from z14 to z15 | $\mathrm{o2}_{\mathrm{vas\_z14}} \longrightarrow \mathrm{o2}_{\mathrm{vas\_z15}}$ |  |
| $v_{\mathrm{FLOW\_o2\_vas\_z15\_vas\_z16}}$ | `FLOW_o2_vas_z15_vas_z16` | flow of oxygen in the vascular space from z15 to z16 | $\mathrm{o2}_{\mathrm{vas\_z15}} \longrightarrow \mathrm{o2}_{\mathrm{vas\_z16}}$ |  |
| $v_{\mathrm{FLOW\_o2\_vas\_z16\_vas\_z17}}$ | `FLOW_o2_vas_z16_vas_z17` | flow of oxygen in the vascular space from z16 to z17 | $\mathrm{o2}_{\mathrm{vas\_z16}} \longrightarrow \mathrm{o2}_{\mathrm{vas\_z17}}$ |  |
| $v_{\mathrm{FLOW\_o2\_vas\_z17\_vas\_z18}}$ | `FLOW_o2_vas_z17_vas_z18` | flow of oxygen in the vascular space from z17 to z18 | $\mathrm{o2}_{\mathrm{vas\_z17}} \longrightarrow \mathrm{o2}_{\mathrm{vas\_z18}}$ |  |
| $v_{\mathrm{FLOW\_o2\_vas\_z18\_vas\_z19}}$ | `FLOW_o2_vas_z18_vas_z19` | flow of oxygen in the vascular space from z18 to z19 | $\mathrm{o2}_{\mathrm{vas\_z18}} \longrightarrow \mathrm{o2}_{\mathrm{vas\_z19}}$ |  |
| $v_{\mathrm{FLOW\_o2\_vas\_z19\_vas\_z20}}$ | `FLOW_o2_vas_z19_vas_z20` | flow of oxygen in the vascular space from z19 to z20 | $\mathrm{o2}_{\mathrm{vas\_z19}} \longrightarrow \mathrm{o2}_{\mathrm{vas\_z20}}$ |  |
| $v_{\mathrm{FLOW\_lac\_vas\_z1\_vas\_z2}}$ | `FLOW_lac_vas_z1_vas_z2` | flow of lactate in the vascular space from z1 to z2 | $\mathrm{lac}_{\mathrm{vas\_z1}} \longrightarrow \mathrm{lac}_{\mathrm{vas\_z2}}$ |  |
| $v_{\mathrm{FLOW\_lac\_vas\_z2\_vas\_z3}}$ | `FLOW_lac_vas_z2_vas_z3` | flow of lactate in the vascular space from z2 to z3 | $\mathrm{lac}_{\mathrm{vas\_z2}} \longrightarrow \mathrm{lac}_{\mathrm{vas\_z3}}$ |  |
| $v_{\mathrm{FLOW\_lac\_vas\_z3\_vas\_z4}}$ | `FLOW_lac_vas_z3_vas_z4` | flow of lactate in the vascular space from z3 to z4 | $\mathrm{lac}_{\mathrm{vas\_z3}} \longrightarrow \mathrm{lac}_{\mathrm{vas\_z4}}$ |  |
| $v_{\mathrm{FLOW\_lac\_vas\_z4\_vas\_z5}}$ | `FLOW_lac_vas_z4_vas_z5` | flow of lactate in the vascular space from z4 to z5 | $\mathrm{lac}_{\mathrm{vas\_z4}} \longrightarrow \mathrm{lac}_{\mathrm{vas\_z5}}$ |  |
| $v_{\mathrm{FLOW\_lac\_vas\_z5\_vas\_z6}}$ | `FLOW_lac_vas_z5_vas_z6` | flow of lactate in the vascular space from z5 to z6 | $\mathrm{lac}_{\mathrm{vas\_z5}} \longrightarrow \mathrm{lac}_{\mathrm{vas\_z6}}$ |  |
| $v_{\mathrm{FLOW\_lac\_vas\_z6\_vas\_z7}}$ | `FLOW_lac_vas_z6_vas_z7` | flow of lactate in the vascular space from z6 to z7 | $\mathrm{lac}_{\mathrm{vas\_z6}} \longrightarrow \mathrm{lac}_{\mathrm{vas\_z7}}$ |  |
| $v_{\mathrm{FLOW\_lac\_vas\_z7\_vas\_z8}}$ | `FLOW_lac_vas_z7_vas_z8` | flow of lactate in the vascular space from z7 to z8 | $\mathrm{lac}_{\mathrm{vas\_z7}} \longrightarrow \mathrm{lac}_{\mathrm{vas\_z8}}$ |  |
| $v_{\mathrm{FLOW\_lac\_vas\_z8\_vas\_z9}}$ | `FLOW_lac_vas_z8_vas_z9` | flow of lactate in the vascular space from z8 to z9 | $\mathrm{lac}_{\mathrm{vas\_z8}} \longrightarrow \mathrm{lac}_{\mathrm{vas\_z9}}$ |  |
| $v_{\mathrm{FLOW\_lac\_vas\_z9\_vas\_z10}}$ | `FLOW_lac_vas_z9_vas_z10` | flow of lactate in the vascular space from z9 to z10 | $\mathrm{lac}_{\mathrm{vas\_z9}} \longrightarrow \mathrm{lac}_{\mathrm{vas\_z10}}$ |  |
| $v_{\mathrm{FLOW\_lac\_vas\_z10\_vas\_z11}}$ | `FLOW_lac_vas_z10_vas_z11` | flow of lactate in the vascular space from z10 to z11 | $\mathrm{lac}_{\mathrm{vas\_z10}} \longrightarrow \mathrm{lac}_{\mathrm{vas\_z11}}$ |  |
| $v_{\mathrm{FLOW\_lac\_vas\_z11\_vas\_z12}}$ | `FLOW_lac_vas_z11_vas_z12` | flow of lactate in the vascular space from z11 to z12 | $\mathrm{lac}_{\mathrm{vas\_z11}} \longrightarrow \mathrm{lac}_{\mathrm{vas\_z12}}$ |  |
| $v_{\mathrm{FLOW\_lac\_vas\_z12\_vas\_z13}}$ | `FLOW_lac_vas_z12_vas_z13` | flow of lactate in the vascular space from z12 to z13 | $\mathrm{lac}_{\mathrm{vas\_z12}} \longrightarrow \mathrm{lac}_{\mathrm{vas\_z13}}$ |  |
| $v_{\mathrm{FLOW\_lac\_vas\_z13\_vas\_z14}}$ | `FLOW_lac_vas_z13_vas_z14` | flow of lactate in the vascular space from z13 to z14 | $\mathrm{lac}_{\mathrm{vas\_z13}} \longrightarrow \mathrm{lac}_{\mathrm{vas\_z14}}$ |  |
| $v_{\mathrm{FLOW\_lac\_vas\_z14\_vas\_z15}}$ | `FLOW_lac_vas_z14_vas_z15` | flow of lactate in the vascular space from z14 to z15 | $\mathrm{lac}_{\mathrm{vas\_z14}} \longrightarrow \mathrm{lac}_{\mathrm{vas\_z15}}$ |  |
| $v_{\mathrm{FLOW\_lac\_vas\_z15\_vas\_z16}}$ | `FLOW_lac_vas_z15_vas_z16` | flow of lactate in the vascular space from z15 to z16 | $\mathrm{lac}_{\mathrm{vas\_z15}} \longrightarrow \mathrm{lac}_{\mathrm{vas\_z16}}$ |  |
| $v_{\mathrm{FLOW\_lac\_vas\_z16\_vas\_z17}}$ | `FLOW_lac_vas_z16_vas_z17` | flow of lactate in the vascular space from z16 to z17 | $\mathrm{lac}_{\mathrm{vas\_z16}} \longrightarrow \mathrm{lac}_{\mathrm{vas\_z17}}$ |  |
| $v_{\mathrm{FLOW\_lac\_vas\_z17\_vas\_z18}}$ | `FLOW_lac_vas_z17_vas_z18` | flow of lactate in the vascular space from z17 to z18 | $\mathrm{lac}_{\mathrm{vas\_z17}} \longrightarrow \mathrm{lac}_{\mathrm{vas\_z18}}$ |  |
| $v_{\mathrm{FLOW\_lac\_vas\_z18\_vas\_z19}}$ | `FLOW_lac_vas_z18_vas_z19` | flow of lactate in the vascular space from z18 to z19 | $\mathrm{lac}_{\mathrm{vas\_z18}} \longrightarrow \mathrm{lac}_{\mathrm{vas\_z19}}$ |  |
| $v_{\mathrm{FLOW\_lac\_vas\_z19\_vas\_z20}}$ | `FLOW_lac_vas_z19_vas_z20` | flow of lactate in the vascular space from z19 to z20 | $\mathrm{lac}_{\mathrm{vas\_z19}} \longrightarrow \mathrm{lac}_{\mathrm{vas\_z20}}$ |  |
| $v_{\mathrm{FLOW\_co2\_vas\_z1\_vas\_z2}}$ | `FLOW_co2_vas_z1_vas_z2` | flow of CO2 in the vascular space from z1 to z2 | $\mathrm{co2}_{\mathrm{vas\_z1}} \longrightarrow \mathrm{co2}_{\mathrm{vas\_z2}}$ |  |
| $v_{\mathrm{FLOW\_co2\_vas\_z2\_vas\_z3}}$ | `FLOW_co2_vas_z2_vas_z3` | flow of CO2 in the vascular space from z2 to z3 | $\mathrm{co2}_{\mathrm{vas\_z2}} \longrightarrow \mathrm{co2}_{\mathrm{vas\_z3}}$ |  |
| $v_{\mathrm{FLOW\_co2\_vas\_z3\_vas\_z4}}$ | `FLOW_co2_vas_z3_vas_z4` | flow of CO2 in the vascular space from z3 to z4 | $\mathrm{co2}_{\mathrm{vas\_z3}} \longrightarrow \mathrm{co2}_{\mathrm{vas\_z4}}$ |  |
| $v_{\mathrm{FLOW\_co2\_vas\_z4\_vas\_z5}}$ | `FLOW_co2_vas_z4_vas_z5` | flow of CO2 in the vascular space from z4 to z5 | $\mathrm{co2}_{\mathrm{vas\_z4}} \longrightarrow \mathrm{co2}_{\mathrm{vas\_z5}}$ |  |
| $v_{\mathrm{FLOW\_co2\_vas\_z5\_vas\_z6}}$ | `FLOW_co2_vas_z5_vas_z6` | flow of CO2 in the vascular space from z5 to z6 | $\mathrm{co2}_{\mathrm{vas\_z5}} \longrightarrow \mathrm{co2}_{\mathrm{vas\_z6}}$ |  |
| $v_{\mathrm{FLOW\_co2\_vas\_z6\_vas\_z7}}$ | `FLOW_co2_vas_z6_vas_z7` | flow of CO2 in the vascular space from z6 to z7 | $\mathrm{co2}_{\mathrm{vas\_z6}} \longrightarrow \mathrm{co2}_{\mathrm{vas\_z7}}$ |  |
| $v_{\mathrm{FLOW\_co2\_vas\_z7\_vas\_z8}}$ | `FLOW_co2_vas_z7_vas_z8` | flow of CO2 in the vascular space from z7 to z8 | $\mathrm{co2}_{\mathrm{vas\_z7}} \longrightarrow \mathrm{co2}_{\mathrm{vas\_z8}}$ |  |
| $v_{\mathrm{FLOW\_co2\_vas\_z8\_vas\_z9}}$ | `FLOW_co2_vas_z8_vas_z9` | flow of CO2 in the vascular space from z8 to z9 | $\mathrm{co2}_{\mathrm{vas\_z8}} \longrightarrow \mathrm{co2}_{\mathrm{vas\_z9}}$ |  |
| $v_{\mathrm{FLOW\_co2\_vas\_z9\_vas\_z10}}$ | `FLOW_co2_vas_z9_vas_z10` | flow of CO2 in the vascular space from z9 to z10 | $\mathrm{co2}_{\mathrm{vas\_z9}} \longrightarrow \mathrm{co2}_{\mathrm{vas\_z10}}$ |  |
| $v_{\mathrm{FLOW\_co2\_vas\_z10\_vas\_z11}}$ | `FLOW_co2_vas_z10_vas_z11` | flow of CO2 in the vascular space from z10 to z11 | $\mathrm{co2}_{\mathrm{vas\_z10}} \longrightarrow \mathrm{co2}_{\mathrm{vas\_z11}}$ |  |
| $v_{\mathrm{FLOW\_co2\_vas\_z11\_vas\_z12}}$ | `FLOW_co2_vas_z11_vas_z12` | flow of CO2 in the vascular space from z11 to z12 | $\mathrm{co2}_{\mathrm{vas\_z11}} \longrightarrow \mathrm{co2}_{\mathrm{vas\_z12}}$ |  |
| $v_{\mathrm{FLOW\_co2\_vas\_z12\_vas\_z13}}$ | `FLOW_co2_vas_z12_vas_z13` | flow of CO2 in the vascular space from z12 to z13 | $\mathrm{co2}_{\mathrm{vas\_z12}} \longrightarrow \mathrm{co2}_{\mathrm{vas\_z13}}$ |  |
| $v_{\mathrm{FLOW\_co2\_vas\_z13\_vas\_z14}}$ | `FLOW_co2_vas_z13_vas_z14` | flow of CO2 in the vascular space from z13 to z14 | $\mathrm{co2}_{\mathrm{vas\_z13}} \longrightarrow \mathrm{co2}_{\mathrm{vas\_z14}}$ |  |
| $v_{\mathrm{FLOW\_co2\_vas\_z14\_vas\_z15}}$ | `FLOW_co2_vas_z14_vas_z15` | flow of CO2 in the vascular space from z14 to z15 | $\mathrm{co2}_{\mathrm{vas\_z14}} \longrightarrow \mathrm{co2}_{\mathrm{vas\_z15}}$ |  |
| $v_{\mathrm{FLOW\_co2\_vas\_z15\_vas\_z16}}$ | `FLOW_co2_vas_z15_vas_z16` | flow of CO2 in the vascular space from z15 to z16 | $\mathrm{co2}_{\mathrm{vas\_z15}} \longrightarrow \mathrm{co2}_{\mathrm{vas\_z16}}$ |  |
| $v_{\mathrm{FLOW\_co2\_vas\_z16\_vas\_z17}}$ | `FLOW_co2_vas_z16_vas_z17` | flow of CO2 in the vascular space from z16 to z17 | $\mathrm{co2}_{\mathrm{vas\_z16}} \longrightarrow \mathrm{co2}_{\mathrm{vas\_z17}}$ |  |
| $v_{\mathrm{FLOW\_co2\_vas\_z17\_vas\_z18}}$ | `FLOW_co2_vas_z17_vas_z18` | flow of CO2 in the vascular space from z17 to z18 | $\mathrm{co2}_{\mathrm{vas\_z17}} \longrightarrow \mathrm{co2}_{\mathrm{vas\_z18}}$ |  |
| $v_{\mathrm{FLOW\_co2\_vas\_z18\_vas\_z19}}$ | `FLOW_co2_vas_z18_vas_z19` | flow of CO2 in the vascular space from z18 to z19 | $\mathrm{co2}_{\mathrm{vas\_z18}} \longrightarrow \mathrm{co2}_{\mathrm{vas\_z19}}$ |  |
| $v_{\mathrm{FLOW\_co2\_vas\_z19\_vas\_z20}}$ | `FLOW_co2_vas_z19_vas_z20` | flow of CO2 in the vascular space from z19 to z20 | $\mathrm{co2}_{\mathrm{vas\_z19}} \longrightarrow \mathrm{co2}_{\mathrm{vas\_z20}}$ |  |
| $v_{\mathrm{FLOW\_hco3\_vas\_z1\_vas\_z2}}$ | `FLOW_hco3_vas_z1_vas_z2` | flow of bicarbonate in the vascular space from z1 to z2 | $\mathrm{hco3}_{\mathrm{vas\_z1}} \longrightarrow \mathrm{hco3}_{\mathrm{vas\_z2}}$ |  |
| $v_{\mathrm{FLOW\_hco3\_vas\_z2\_vas\_z3}}$ | `FLOW_hco3_vas_z2_vas_z3` | flow of bicarbonate in the vascular space from z2 to z3 | $\mathrm{hco3}_{\mathrm{vas\_z2}} \longrightarrow \mathrm{hco3}_{\mathrm{vas\_z3}}$ |  |
| $v_{\mathrm{FLOW\_hco3\_vas\_z3\_vas\_z4}}$ | `FLOW_hco3_vas_z3_vas_z4` | flow of bicarbonate in the vascular space from z3 to z4 | $\mathrm{hco3}_{\mathrm{vas\_z3}} \longrightarrow \mathrm{hco3}_{\mathrm{vas\_z4}}$ |  |
| $v_{\mathrm{FLOW\_hco3\_vas\_z4\_vas\_z5}}$ | `FLOW_hco3_vas_z4_vas_z5` | flow of bicarbonate in the vascular space from z4 to z5 | $\mathrm{hco3}_{\mathrm{vas\_z4}} \longrightarrow \mathrm{hco3}_{\mathrm{vas\_z5}}$ |  |
| $v_{\mathrm{FLOW\_hco3\_vas\_z5\_vas\_z6}}$ | `FLOW_hco3_vas_z5_vas_z6` | flow of bicarbonate in the vascular space from z5 to z6 | $\mathrm{hco3}_{\mathrm{vas\_z5}} \longrightarrow \mathrm{hco3}_{\mathrm{vas\_z6}}$ |  |
| $v_{\mathrm{FLOW\_hco3\_vas\_z6\_vas\_z7}}$ | `FLOW_hco3_vas_z6_vas_z7` | flow of bicarbonate in the vascular space from z6 to z7 | $\mathrm{hco3}_{\mathrm{vas\_z6}} \longrightarrow \mathrm{hco3}_{\mathrm{vas\_z7}}$ |  |
| $v_{\mathrm{FLOW\_hco3\_vas\_z7\_vas\_z8}}$ | `FLOW_hco3_vas_z7_vas_z8` | flow of bicarbonate in the vascular space from z7 to z8 | $\mathrm{hco3}_{\mathrm{vas\_z7}} \longrightarrow \mathrm{hco3}_{\mathrm{vas\_z8}}$ |  |
| $v_{\mathrm{FLOW\_hco3\_vas\_z8\_vas\_z9}}$ | `FLOW_hco3_vas_z8_vas_z9` | flow of bicarbonate in the vascular space from z8 to z9 | $\mathrm{hco3}_{\mathrm{vas\_z8}} \longrightarrow \mathrm{hco3}_{\mathrm{vas\_z9}}$ |  |
| $v_{\mathrm{FLOW\_hco3\_vas\_z9\_vas\_z10}}$ | `FLOW_hco3_vas_z9_vas_z10` | flow of bicarbonate in the vascular space from z9 to z10 | $\mathrm{hco3}_{\mathrm{vas\_z9}} \longrightarrow \mathrm{hco3}_{\mathrm{vas\_z10}}$ |  |
| $v_{\mathrm{FLOW\_hco3\_vas\_z10\_vas\_z11}}$ | `FLOW_hco3_vas_z10_vas_z11` | flow of bicarbonate in the vascular space from z10 to z11 | $\mathrm{hco3}_{\mathrm{vas\_z10}} \longrightarrow \mathrm{hco3}_{\mathrm{vas\_z11}}$ |  |
| $v_{\mathrm{FLOW\_hco3\_vas\_z11\_vas\_z12}}$ | `FLOW_hco3_vas_z11_vas_z12` | flow of bicarbonate in the vascular space from z11 to z12 | $\mathrm{hco3}_{\mathrm{vas\_z11}} \longrightarrow \mathrm{hco3}_{\mathrm{vas\_z12}}$ |  |
| $v_{\mathrm{FLOW\_hco3\_vas\_z12\_vas\_z13}}$ | `FLOW_hco3_vas_z12_vas_z13` | flow of bicarbonate in the vascular space from z12 to z13 | $\mathrm{hco3}_{\mathrm{vas\_z12}} \longrightarrow \mathrm{hco3}_{\mathrm{vas\_z13}}$ |  |
| $v_{\mathrm{FLOW\_hco3\_vas\_z13\_vas\_z14}}$ | `FLOW_hco3_vas_z13_vas_z14` | flow of bicarbonate in the vascular space from z13 to z14 | $\mathrm{hco3}_{\mathrm{vas\_z13}} \longrightarrow \mathrm{hco3}_{\mathrm{vas\_z14}}$ |  |
| $v_{\mathrm{FLOW\_hco3\_vas\_z14\_vas\_z15}}$ | `FLOW_hco3_vas_z14_vas_z15` | flow of bicarbonate in the vascular space from z14 to z15 | $\mathrm{hco3}_{\mathrm{vas\_z14}} \longrightarrow \mathrm{hco3}_{\mathrm{vas\_z15}}$ |  |
| $v_{\mathrm{FLOW\_hco3\_vas\_z15\_vas\_z16}}$ | `FLOW_hco3_vas_z15_vas_z16` | flow of bicarbonate in the vascular space from z15 to z16 | $\mathrm{hco3}_{\mathrm{vas\_z15}} \longrightarrow \mathrm{hco3}_{\mathrm{vas\_z16}}$ |  |
| $v_{\mathrm{FLOW\_hco3\_vas\_z16\_vas\_z17}}$ | `FLOW_hco3_vas_z16_vas_z17` | flow of bicarbonate in the vascular space from z16 to z17 | $\mathrm{hco3}_{\mathrm{vas\_z16}} \longrightarrow \mathrm{hco3}_{\mathrm{vas\_z17}}$ |  |
| $v_{\mathrm{FLOW\_hco3\_vas\_z17\_vas\_z18}}$ | `FLOW_hco3_vas_z17_vas_z18` | flow of bicarbonate in the vascular space from z17 to z18 | $\mathrm{hco3}_{\mathrm{vas\_z17}} \longrightarrow \mathrm{hco3}_{\mathrm{vas\_z18}}$ |  |
| $v_{\mathrm{FLOW\_hco3\_vas\_z18\_vas\_z19}}$ | `FLOW_hco3_vas_z18_vas_z19` | flow of bicarbonate in the vascular space from z18 to z19 | $\mathrm{hco3}_{\mathrm{vas\_z18}} \longrightarrow \mathrm{hco3}_{\mathrm{vas\_z19}}$ |  |
| $v_{\mathrm{FLOW\_hco3\_vas\_z19\_vas\_z20}}$ | `FLOW_hco3_vas_z19_vas_z20` | flow of bicarbonate in the vascular space from z19 to z20 | $\mathrm{hco3}_{\mathrm{vas\_z19}} \longrightarrow \mathrm{hco3}_{\mathrm{vas\_z20}}$ |  |
| $v_{\mathrm{FLOW\_h\_vas\_z1\_vas\_z2}}$ | `FLOW_h_vas_z1_vas_z2` | flow of protons in the vascular space from z1 to z2 | $h_{\mathrm{vas\_z1}} \longrightarrow h_{\mathrm{vas\_z2}}$ |  |
| $v_{\mathrm{FLOW\_h\_vas\_z2\_vas\_z3}}$ | `FLOW_h_vas_z2_vas_z3` | flow of protons in the vascular space from z2 to z3 | $h_{\mathrm{vas\_z2}} \longrightarrow h_{\mathrm{vas\_z3}}$ |  |
| $v_{\mathrm{FLOW\_h\_vas\_z3\_vas\_z4}}$ | `FLOW_h_vas_z3_vas_z4` | flow of protons in the vascular space from z3 to z4 | $h_{\mathrm{vas\_z3}} \longrightarrow h_{\mathrm{vas\_z4}}$ |  |
| $v_{\mathrm{FLOW\_h\_vas\_z4\_vas\_z5}}$ | `FLOW_h_vas_z4_vas_z5` | flow of protons in the vascular space from z4 to z5 | $h_{\mathrm{vas\_z4}} \longrightarrow h_{\mathrm{vas\_z5}}$ |  |
| $v_{\mathrm{FLOW\_h\_vas\_z5\_vas\_z6}}$ | `FLOW_h_vas_z5_vas_z6` | flow of protons in the vascular space from z5 to z6 | $h_{\mathrm{vas\_z5}} \longrightarrow h_{\mathrm{vas\_z6}}$ |  |
| $v_{\mathrm{FLOW\_h\_vas\_z6\_vas\_z7}}$ | `FLOW_h_vas_z6_vas_z7` | flow of protons in the vascular space from z6 to z7 | $h_{\mathrm{vas\_z6}} \longrightarrow h_{\mathrm{vas\_z7}}$ |  |
| $v_{\mathrm{FLOW\_h\_vas\_z7\_vas\_z8}}$ | `FLOW_h_vas_z7_vas_z8` | flow of protons in the vascular space from z7 to z8 | $h_{\mathrm{vas\_z7}} \longrightarrow h_{\mathrm{vas\_z8}}$ |  |
| $v_{\mathrm{FLOW\_h\_vas\_z8\_vas\_z9}}$ | `FLOW_h_vas_z8_vas_z9` | flow of protons in the vascular space from z8 to z9 | $h_{\mathrm{vas\_z8}} \longrightarrow h_{\mathrm{vas\_z9}}$ |  |
| $v_{\mathrm{FLOW\_h\_vas\_z9\_vas\_z10}}$ | `FLOW_h_vas_z9_vas_z10` | flow of protons in the vascular space from z9 to z10 | $h_{\mathrm{vas\_z9}} \longrightarrow h_{\mathrm{vas\_z10}}$ |  |
| $v_{\mathrm{FLOW\_h\_vas\_z10\_vas\_z11}}$ | `FLOW_h_vas_z10_vas_z11` | flow of protons in the vascular space from z10 to z11 | $h_{\mathrm{vas\_z10}} \longrightarrow h_{\mathrm{vas\_z11}}$ |  |
| $v_{\mathrm{FLOW\_h\_vas\_z11\_vas\_z12}}$ | `FLOW_h_vas_z11_vas_z12` | flow of protons in the vascular space from z11 to z12 | $h_{\mathrm{vas\_z11}} \longrightarrow h_{\mathrm{vas\_z12}}$ |  |
| $v_{\mathrm{FLOW\_h\_vas\_z12\_vas\_z13}}$ | `FLOW_h_vas_z12_vas_z13` | flow of protons in the vascular space from z12 to z13 | $h_{\mathrm{vas\_z12}} \longrightarrow h_{\mathrm{vas\_z13}}$ |  |
| $v_{\mathrm{FLOW\_h\_vas\_z13\_vas\_z14}}$ | `FLOW_h_vas_z13_vas_z14` | flow of protons in the vascular space from z13 to z14 | $h_{\mathrm{vas\_z13}} \longrightarrow h_{\mathrm{vas\_z14}}$ |  |
| $v_{\mathrm{FLOW\_h\_vas\_z14\_vas\_z15}}$ | `FLOW_h_vas_z14_vas_z15` | flow of protons in the vascular space from z14 to z15 | $h_{\mathrm{vas\_z14}} \longrightarrow h_{\mathrm{vas\_z15}}$ |  |
| $v_{\mathrm{FLOW\_h\_vas\_z15\_vas\_z16}}$ | `FLOW_h_vas_z15_vas_z16` | flow of protons in the vascular space from z15 to z16 | $h_{\mathrm{vas\_z15}} \longrightarrow h_{\mathrm{vas\_z16}}$ |  |
| $v_{\mathrm{FLOW\_h\_vas\_z16\_vas\_z17}}$ | `FLOW_h_vas_z16_vas_z17` | flow of protons in the vascular space from z16 to z17 | $h_{\mathrm{vas\_z16}} \longrightarrow h_{\mathrm{vas\_z17}}$ |  |
| $v_{\mathrm{FLOW\_h\_vas\_z17\_vas\_z18}}$ | `FLOW_h_vas_z17_vas_z18` | flow of protons in the vascular space from z17 to z18 | $h_{\mathrm{vas\_z17}} \longrightarrow h_{\mathrm{vas\_z18}}$ |  |
| $v_{\mathrm{FLOW\_h\_vas\_z18\_vas\_z19}}$ | `FLOW_h_vas_z18_vas_z19` | flow of protons in the vascular space from z18 to z19 | $h_{\mathrm{vas\_z18}} \longrightarrow h_{\mathrm{vas\_z19}}$ |  |
| $v_{\mathrm{FLOW\_h\_vas\_z19\_vas\_z20}}$ | `FLOW_h_vas_z19_vas_z20` | flow of protons in the vascular space from z19 to z20 | $h_{\mathrm{vas\_z19}} \longrightarrow h_{\mathrm{vas\_z20}}$ |  |
| $v_{\mathrm{FLOW\_k\_vas\_z1\_vas\_z2}}$ | `FLOW_k_vas_z1_vas_z2` | flow of potassium in the vascular space from z1 to z2 | $k_{\mathrm{vas\_z1}} \longrightarrow k_{\mathrm{vas\_z2}}$ |  |
| $v_{\mathrm{FLOW\_k\_vas\_z2\_vas\_z3}}$ | `FLOW_k_vas_z2_vas_z3` | flow of potassium in the vascular space from z2 to z3 | $k_{\mathrm{vas\_z2}} \longrightarrow k_{\mathrm{vas\_z3}}$ |  |
| $v_{\mathrm{FLOW\_k\_vas\_z3\_vas\_z4}}$ | `FLOW_k_vas_z3_vas_z4` | flow of potassium in the vascular space from z3 to z4 | $k_{\mathrm{vas\_z3}} \longrightarrow k_{\mathrm{vas\_z4}}$ |  |
| $v_{\mathrm{FLOW\_k\_vas\_z4\_vas\_z5}}$ | `FLOW_k_vas_z4_vas_z5` | flow of potassium in the vascular space from z4 to z5 | $k_{\mathrm{vas\_z4}} \longrightarrow k_{\mathrm{vas\_z5}}$ |  |
| $v_{\mathrm{FLOW\_k\_vas\_z5\_vas\_z6}}$ | `FLOW_k_vas_z5_vas_z6` | flow of potassium in the vascular space from z5 to z6 | $k_{\mathrm{vas\_z5}} \longrightarrow k_{\mathrm{vas\_z6}}$ |  |
| $v_{\mathrm{FLOW\_k\_vas\_z6\_vas\_z7}}$ | `FLOW_k_vas_z6_vas_z7` | flow of potassium in the vascular space from z6 to z7 | $k_{\mathrm{vas\_z6}} \longrightarrow k_{\mathrm{vas\_z7}}$ |  |
| $v_{\mathrm{FLOW\_k\_vas\_z7\_vas\_z8}}$ | `FLOW_k_vas_z7_vas_z8` | flow of potassium in the vascular space from z7 to z8 | $k_{\mathrm{vas\_z7}} \longrightarrow k_{\mathrm{vas\_z8}}$ |  |
| $v_{\mathrm{FLOW\_k\_vas\_z8\_vas\_z9}}$ | `FLOW_k_vas_z8_vas_z9` | flow of potassium in the vascular space from z8 to z9 | $k_{\mathrm{vas\_z8}} \longrightarrow k_{\mathrm{vas\_z9}}$ |  |
| $v_{\mathrm{FLOW\_k\_vas\_z9\_vas\_z10}}$ | `FLOW_k_vas_z9_vas_z10` | flow of potassium in the vascular space from z9 to z10 | $k_{\mathrm{vas\_z9}} \longrightarrow k_{\mathrm{vas\_z10}}$ |  |
| $v_{\mathrm{FLOW\_k\_vas\_z10\_vas\_z11}}$ | `FLOW_k_vas_z10_vas_z11` | flow of potassium in the vascular space from z10 to z11 | $k_{\mathrm{vas\_z10}} \longrightarrow k_{\mathrm{vas\_z11}}$ |  |
| $v_{\mathrm{FLOW\_k\_vas\_z11\_vas\_z12}}$ | `FLOW_k_vas_z11_vas_z12` | flow of potassium in the vascular space from z11 to z12 | $k_{\mathrm{vas\_z11}} \longrightarrow k_{\mathrm{vas\_z12}}$ |  |
| $v_{\mathrm{FLOW\_k\_vas\_z12\_vas\_z13}}$ | `FLOW_k_vas_z12_vas_z13` | flow of potassium in the vascular space from z12 to z13 | $k_{\mathrm{vas\_z12}} \longrightarrow k_{\mathrm{vas\_z13}}$ |  |
| $v_{\mathrm{FLOW\_k\_vas\_z13\_vas\_z14}}$ | `FLOW_k_vas_z13_vas_z14` | flow of potassium in the vascular space from z13 to z14 | $k_{\mathrm{vas\_z13}} \longrightarrow k_{\mathrm{vas\_z14}}$ |  |
| $v_{\mathrm{FLOW\_k\_vas\_z14\_vas\_z15}}$ | `FLOW_k_vas_z14_vas_z15` | flow of potassium in the vascular space from z14 to z15 | $k_{\mathrm{vas\_z14}} \longrightarrow k_{\mathrm{vas\_z15}}$ |  |
| $v_{\mathrm{FLOW\_k\_vas\_z15\_vas\_z16}}$ | `FLOW_k_vas_z15_vas_z16` | flow of potassium in the vascular space from z15 to z16 | $k_{\mathrm{vas\_z15}} \longrightarrow k_{\mathrm{vas\_z16}}$ |  |
| $v_{\mathrm{FLOW\_k\_vas\_z16\_vas\_z17}}$ | `FLOW_k_vas_z16_vas_z17` | flow of potassium in the vascular space from z16 to z17 | $k_{\mathrm{vas\_z16}} \longrightarrow k_{\mathrm{vas\_z17}}$ |  |
| $v_{\mathrm{FLOW\_k\_vas\_z17\_vas\_z18}}$ | `FLOW_k_vas_z17_vas_z18` | flow of potassium in the vascular space from z17 to z18 | $k_{\mathrm{vas\_z17}} \longrightarrow k_{\mathrm{vas\_z18}}$ |  |
| $v_{\mathrm{FLOW\_k\_vas\_z18\_vas\_z19}}$ | `FLOW_k_vas_z18_vas_z19` | flow of potassium in the vascular space from z18 to z19 | $k_{\mathrm{vas\_z18}} \longrightarrow k_{\mathrm{vas\_z19}}$ |  |
| $v_{\mathrm{FLOW\_k\_vas\_z19\_vas\_z20}}$ | `FLOW_k_vas_z19_vas_z20` | flow of potassium in the vascular space from z19 to z20 | $k_{\mathrm{vas\_z19}} \longrightarrow k_{\mathrm{vas\_z20}}$ |  |
| $v_{\mathrm{FLOW\_alt\_vas\_z1\_vas\_z2}}$ | `FLOW_alt_vas_z1_vas_z2` | flow of ALT in the vascular space from z1 to z2 | $\mathrm{alt}_{\mathrm{vas\_z1}} \longrightarrow \mathrm{alt}_{\mathrm{vas\_z2}}$ |  |
| $v_{\mathrm{FLOW\_alt\_vas\_z2\_vas\_z3}}$ | `FLOW_alt_vas_z2_vas_z3` | flow of ALT in the vascular space from z2 to z3 | $\mathrm{alt}_{\mathrm{vas\_z2}} \longrightarrow \mathrm{alt}_{\mathrm{vas\_z3}}$ |  |
| $v_{\mathrm{FLOW\_alt\_vas\_z3\_vas\_z4}}$ | `FLOW_alt_vas_z3_vas_z4` | flow of ALT in the vascular space from z3 to z4 | $\mathrm{alt}_{\mathrm{vas\_z3}} \longrightarrow \mathrm{alt}_{\mathrm{vas\_z4}}$ |  |
| $v_{\mathrm{FLOW\_alt\_vas\_z4\_vas\_z5}}$ | `FLOW_alt_vas_z4_vas_z5` | flow of ALT in the vascular space from z4 to z5 | $\mathrm{alt}_{\mathrm{vas\_z4}} \longrightarrow \mathrm{alt}_{\mathrm{vas\_z5}}$ |  |
| $v_{\mathrm{FLOW\_alt\_vas\_z5\_vas\_z6}}$ | `FLOW_alt_vas_z5_vas_z6` | flow of ALT in the vascular space from z5 to z6 | $\mathrm{alt}_{\mathrm{vas\_z5}} \longrightarrow \mathrm{alt}_{\mathrm{vas\_z6}}$ |  |
| $v_{\mathrm{FLOW\_alt\_vas\_z6\_vas\_z7}}$ | `FLOW_alt_vas_z6_vas_z7` | flow of ALT in the vascular space from z6 to z7 | $\mathrm{alt}_{\mathrm{vas\_z6}} \longrightarrow \mathrm{alt}_{\mathrm{vas\_z7}}$ |  |
| $v_{\mathrm{FLOW\_alt\_vas\_z7\_vas\_z8}}$ | `FLOW_alt_vas_z7_vas_z8` | flow of ALT in the vascular space from z7 to z8 | $\mathrm{alt}_{\mathrm{vas\_z7}} \longrightarrow \mathrm{alt}_{\mathrm{vas\_z8}}$ |  |
| $v_{\mathrm{FLOW\_alt\_vas\_z8\_vas\_z9}}$ | `FLOW_alt_vas_z8_vas_z9` | flow of ALT in the vascular space from z8 to z9 | $\mathrm{alt}_{\mathrm{vas\_z8}} \longrightarrow \mathrm{alt}_{\mathrm{vas\_z9}}$ |  |
| $v_{\mathrm{FLOW\_alt\_vas\_z9\_vas\_z10}}$ | `FLOW_alt_vas_z9_vas_z10` | flow of ALT in the vascular space from z9 to z10 | $\mathrm{alt}_{\mathrm{vas\_z9}} \longrightarrow \mathrm{alt}_{\mathrm{vas\_z10}}$ |  |
| $v_{\mathrm{FLOW\_alt\_vas\_z10\_vas\_z11}}$ | `FLOW_alt_vas_z10_vas_z11` | flow of ALT in the vascular space from z10 to z11 | $\mathrm{alt}_{\mathrm{vas\_z10}} \longrightarrow \mathrm{alt}_{\mathrm{vas\_z11}}$ |  |
| $v_{\mathrm{FLOW\_alt\_vas\_z11\_vas\_z12}}$ | `FLOW_alt_vas_z11_vas_z12` | flow of ALT in the vascular space from z11 to z12 | $\mathrm{alt}_{\mathrm{vas\_z11}} \longrightarrow \mathrm{alt}_{\mathrm{vas\_z12}}$ |  |
| $v_{\mathrm{FLOW\_alt\_vas\_z12\_vas\_z13}}$ | `FLOW_alt_vas_z12_vas_z13` | flow of ALT in the vascular space from z12 to z13 | $\mathrm{alt}_{\mathrm{vas\_z12}} \longrightarrow \mathrm{alt}_{\mathrm{vas\_z13}}$ |  |
| $v_{\mathrm{FLOW\_alt\_vas\_z13\_vas\_z14}}$ | `FLOW_alt_vas_z13_vas_z14` | flow of ALT in the vascular space from z13 to z14 | $\mathrm{alt}_{\mathrm{vas\_z13}} \longrightarrow \mathrm{alt}_{\mathrm{vas\_z14}}$ |  |
| $v_{\mathrm{FLOW\_alt\_vas\_z14\_vas\_z15}}$ | `FLOW_alt_vas_z14_vas_z15` | flow of ALT in the vascular space from z14 to z15 | $\mathrm{alt}_{\mathrm{vas\_z14}} \longrightarrow \mathrm{alt}_{\mathrm{vas\_z15}}$ |  |
| $v_{\mathrm{FLOW\_alt\_vas\_z15\_vas\_z16}}$ | `FLOW_alt_vas_z15_vas_z16` | flow of ALT in the vascular space from z15 to z16 | $\mathrm{alt}_{\mathrm{vas\_z15}} \longrightarrow \mathrm{alt}_{\mathrm{vas\_z16}}$ |  |
| $v_{\mathrm{FLOW\_alt\_vas\_z16\_vas\_z17}}$ | `FLOW_alt_vas_z16_vas_z17` | flow of ALT in the vascular space from z16 to z17 | $\mathrm{alt}_{\mathrm{vas\_z16}} \longrightarrow \mathrm{alt}_{\mathrm{vas\_z17}}$ |  |
| $v_{\mathrm{FLOW\_alt\_vas\_z17\_vas\_z18}}$ | `FLOW_alt_vas_z17_vas_z18` | flow of ALT in the vascular space from z17 to z18 | $\mathrm{alt}_{\mathrm{vas\_z17}} \longrightarrow \mathrm{alt}_{\mathrm{vas\_z18}}$ |  |
| $v_{\mathrm{FLOW\_alt\_vas\_z18\_vas\_z19}}$ | `FLOW_alt_vas_z18_vas_z19` | flow of ALT in the vascular space from z18 to z19 | $\mathrm{alt}_{\mathrm{vas\_z18}} \longrightarrow \mathrm{alt}_{\mathrm{vas\_z19}}$ |  |
| $v_{\mathrm{FLOW\_alt\_vas\_z19\_vas\_z20}}$ | `FLOW_alt_vas_z19_vas_z20` | flow of ALT in the vascular space from z19 to z20 | $\mathrm{alt}_{\mathrm{vas\_z19}} \longrightarrow \mathrm{alt}_{\mathrm{vas\_z20}}$ |  |
| $v_{\mathrm{FLOW\_ast\_vas\_z1\_vas\_z2}}$ | `FLOW_ast_vas_z1_vas_z2` | flow of AST in the vascular space from z1 to z2 | $\mathrm{ast}_{\mathrm{vas\_z1}} \longrightarrow \mathrm{ast}_{\mathrm{vas\_z2}}$ |  |
| $v_{\mathrm{FLOW\_ast\_vas\_z2\_vas\_z3}}$ | `FLOW_ast_vas_z2_vas_z3` | flow of AST in the vascular space from z2 to z3 | $\mathrm{ast}_{\mathrm{vas\_z2}} \longrightarrow \mathrm{ast}_{\mathrm{vas\_z3}}$ |  |
| $v_{\mathrm{FLOW\_ast\_vas\_z3\_vas\_z4}}$ | `FLOW_ast_vas_z3_vas_z4` | flow of AST in the vascular space from z3 to z4 | $\mathrm{ast}_{\mathrm{vas\_z3}} \longrightarrow \mathrm{ast}_{\mathrm{vas\_z4}}$ |  |
| $v_{\mathrm{FLOW\_ast\_vas\_z4\_vas\_z5}}$ | `FLOW_ast_vas_z4_vas_z5` | flow of AST in the vascular space from z4 to z5 | $\mathrm{ast}_{\mathrm{vas\_z4}} \longrightarrow \mathrm{ast}_{\mathrm{vas\_z5}}$ |  |
| $v_{\mathrm{FLOW\_ast\_vas\_z5\_vas\_z6}}$ | `FLOW_ast_vas_z5_vas_z6` | flow of AST in the vascular space from z5 to z6 | $\mathrm{ast}_{\mathrm{vas\_z5}} \longrightarrow \mathrm{ast}_{\mathrm{vas\_z6}}$ |  |
| $v_{\mathrm{FLOW\_ast\_vas\_z6\_vas\_z7}}$ | `FLOW_ast_vas_z6_vas_z7` | flow of AST in the vascular space from z6 to z7 | $\mathrm{ast}_{\mathrm{vas\_z6}} \longrightarrow \mathrm{ast}_{\mathrm{vas\_z7}}$ |  |
| $v_{\mathrm{FLOW\_ast\_vas\_z7\_vas\_z8}}$ | `FLOW_ast_vas_z7_vas_z8` | flow of AST in the vascular space from z7 to z8 | $\mathrm{ast}_{\mathrm{vas\_z7}} \longrightarrow \mathrm{ast}_{\mathrm{vas\_z8}}$ |  |
| $v_{\mathrm{FLOW\_ast\_vas\_z8\_vas\_z9}}$ | `FLOW_ast_vas_z8_vas_z9` | flow of AST in the vascular space from z8 to z9 | $\mathrm{ast}_{\mathrm{vas\_z8}} \longrightarrow \mathrm{ast}_{\mathrm{vas\_z9}}$ |  |
| $v_{\mathrm{FLOW\_ast\_vas\_z9\_vas\_z10}}$ | `FLOW_ast_vas_z9_vas_z10` | flow of AST in the vascular space from z9 to z10 | $\mathrm{ast}_{\mathrm{vas\_z9}} \longrightarrow \mathrm{ast}_{\mathrm{vas\_z10}}$ |  |
| $v_{\mathrm{FLOW\_ast\_vas\_z10\_vas\_z11}}$ | `FLOW_ast_vas_z10_vas_z11` | flow of AST in the vascular space from z10 to z11 | $\mathrm{ast}_{\mathrm{vas\_z10}} \longrightarrow \mathrm{ast}_{\mathrm{vas\_z11}}$ |  |
| $v_{\mathrm{FLOW\_ast\_vas\_z11\_vas\_z12}}$ | `FLOW_ast_vas_z11_vas_z12` | flow of AST in the vascular space from z11 to z12 | $\mathrm{ast}_{\mathrm{vas\_z11}} \longrightarrow \mathrm{ast}_{\mathrm{vas\_z12}}$ |  |
| $v_{\mathrm{FLOW\_ast\_vas\_z12\_vas\_z13}}$ | `FLOW_ast_vas_z12_vas_z13` | flow of AST in the vascular space from z12 to z13 | $\mathrm{ast}_{\mathrm{vas\_z12}} \longrightarrow \mathrm{ast}_{\mathrm{vas\_z13}}$ |  |
| $v_{\mathrm{FLOW\_ast\_vas\_z13\_vas\_z14}}$ | `FLOW_ast_vas_z13_vas_z14` | flow of AST in the vascular space from z13 to z14 | $\mathrm{ast}_{\mathrm{vas\_z13}} \longrightarrow \mathrm{ast}_{\mathrm{vas\_z14}}$ |  |
| $v_{\mathrm{FLOW\_ast\_vas\_z14\_vas\_z15}}$ | `FLOW_ast_vas_z14_vas_z15` | flow of AST in the vascular space from z14 to z15 | $\mathrm{ast}_{\mathrm{vas\_z14}} \longrightarrow \mathrm{ast}_{\mathrm{vas\_z15}}$ |  |
| $v_{\mathrm{FLOW\_ast\_vas\_z15\_vas\_z16}}$ | `FLOW_ast_vas_z15_vas_z16` | flow of AST in the vascular space from z15 to z16 | $\mathrm{ast}_{\mathrm{vas\_z15}} \longrightarrow \mathrm{ast}_{\mathrm{vas\_z16}}$ |  |
| $v_{\mathrm{FLOW\_ast\_vas\_z16\_vas\_z17}}$ | `FLOW_ast_vas_z16_vas_z17` | flow of AST in the vascular space from z16 to z17 | $\mathrm{ast}_{\mathrm{vas\_z16}} \longrightarrow \mathrm{ast}_{\mathrm{vas\_z17}}$ |  |
| $v_{\mathrm{FLOW\_ast\_vas\_z17\_vas\_z18}}$ | `FLOW_ast_vas_z17_vas_z18` | flow of AST in the vascular space from z17 to z18 | $\mathrm{ast}_{\mathrm{vas\_z17}} \longrightarrow \mathrm{ast}_{\mathrm{vas\_z18}}$ |  |
| $v_{\mathrm{FLOW\_ast\_vas\_z18\_vas\_z19}}$ | `FLOW_ast_vas_z18_vas_z19` | flow of AST in the vascular space from z18 to z19 | $\mathrm{ast}_{\mathrm{vas\_z18}} \longrightarrow \mathrm{ast}_{\mathrm{vas\_z19}}$ |  |
| $v_{\mathrm{FLOW\_ast\_vas\_z19\_vas\_z20}}$ | `FLOW_ast_vas_z19_vas_z20` | flow of AST in the vascular space from z19 to z20 | $\mathrm{ast}_{\mathrm{vas\_z19}} \longrightarrow \mathrm{ast}_{\mathrm{vas\_z20}}$ |  |
| $v_{\mathrm{FLOW\_ldh\_vas\_z1\_vas\_z2}}$ | `FLOW_ldh_vas_z1_vas_z2` | flow of LDH in the vascular space from z1 to z2 | $\mathrm{ldh}_{\mathrm{vas\_z1}} \longrightarrow \mathrm{ldh}_{\mathrm{vas\_z2}}$ |  |
| $v_{\mathrm{FLOW\_ldh\_vas\_z2\_vas\_z3}}$ | `FLOW_ldh_vas_z2_vas_z3` | flow of LDH in the vascular space from z2 to z3 | $\mathrm{ldh}_{\mathrm{vas\_z2}} \longrightarrow \mathrm{ldh}_{\mathrm{vas\_z3}}$ |  |
| $v_{\mathrm{FLOW\_ldh\_vas\_z3\_vas\_z4}}$ | `FLOW_ldh_vas_z3_vas_z4` | flow of LDH in the vascular space from z3 to z4 | $\mathrm{ldh}_{\mathrm{vas\_z3}} \longrightarrow \mathrm{ldh}_{\mathrm{vas\_z4}}$ |  |
| $v_{\mathrm{FLOW\_ldh\_vas\_z4\_vas\_z5}}$ | `FLOW_ldh_vas_z4_vas_z5` | flow of LDH in the vascular space from z4 to z5 | $\mathrm{ldh}_{\mathrm{vas\_z4}} \longrightarrow \mathrm{ldh}_{\mathrm{vas\_z5}}$ |  |
| $v_{\mathrm{FLOW\_ldh\_vas\_z5\_vas\_z6}}$ | `FLOW_ldh_vas_z5_vas_z6` | flow of LDH in the vascular space from z5 to z6 | $\mathrm{ldh}_{\mathrm{vas\_z5}} \longrightarrow \mathrm{ldh}_{\mathrm{vas\_z6}}$ |  |
| $v_{\mathrm{FLOW\_ldh\_vas\_z6\_vas\_z7}}$ | `FLOW_ldh_vas_z6_vas_z7` | flow of LDH in the vascular space from z6 to z7 | $\mathrm{ldh}_{\mathrm{vas\_z6}} \longrightarrow \mathrm{ldh}_{\mathrm{vas\_z7}}$ |  |
| $v_{\mathrm{FLOW\_ldh\_vas\_z7\_vas\_z8}}$ | `FLOW_ldh_vas_z7_vas_z8` | flow of LDH in the vascular space from z7 to z8 | $\mathrm{ldh}_{\mathrm{vas\_z7}} \longrightarrow \mathrm{ldh}_{\mathrm{vas\_z8}}$ |  |
| $v_{\mathrm{FLOW\_ldh\_vas\_z8\_vas\_z9}}$ | `FLOW_ldh_vas_z8_vas_z9` | flow of LDH in the vascular space from z8 to z9 | $\mathrm{ldh}_{\mathrm{vas\_z8}} \longrightarrow \mathrm{ldh}_{\mathrm{vas\_z9}}$ |  |
| $v_{\mathrm{FLOW\_ldh\_vas\_z9\_vas\_z10}}$ | `FLOW_ldh_vas_z9_vas_z10` | flow of LDH in the vascular space from z9 to z10 | $\mathrm{ldh}_{\mathrm{vas\_z9}} \longrightarrow \mathrm{ldh}_{\mathrm{vas\_z10}}$ |  |
| $v_{\mathrm{FLOW\_ldh\_vas\_z10\_vas\_z11}}$ | `FLOW_ldh_vas_z10_vas_z11` | flow of LDH in the vascular space from z10 to z11 | $\mathrm{ldh}_{\mathrm{vas\_z10}} \longrightarrow \mathrm{ldh}_{\mathrm{vas\_z11}}$ |  |
| $v_{\mathrm{FLOW\_ldh\_vas\_z11\_vas\_z12}}$ | `FLOW_ldh_vas_z11_vas_z12` | flow of LDH in the vascular space from z11 to z12 | $\mathrm{ldh}_{\mathrm{vas\_z11}} \longrightarrow \mathrm{ldh}_{\mathrm{vas\_z12}}$ |  |
| $v_{\mathrm{FLOW\_ldh\_vas\_z12\_vas\_z13}}$ | `FLOW_ldh_vas_z12_vas_z13` | flow of LDH in the vascular space from z12 to z13 | $\mathrm{ldh}_{\mathrm{vas\_z12}} \longrightarrow \mathrm{ldh}_{\mathrm{vas\_z13}}$ |  |
| $v_{\mathrm{FLOW\_ldh\_vas\_z13\_vas\_z14}}$ | `FLOW_ldh_vas_z13_vas_z14` | flow of LDH in the vascular space from z13 to z14 | $\mathrm{ldh}_{\mathrm{vas\_z13}} \longrightarrow \mathrm{ldh}_{\mathrm{vas\_z14}}$ |  |
| $v_{\mathrm{FLOW\_ldh\_vas\_z14\_vas\_z15}}$ | `FLOW_ldh_vas_z14_vas_z15` | flow of LDH in the vascular space from z14 to z15 | $\mathrm{ldh}_{\mathrm{vas\_z14}} \longrightarrow \mathrm{ldh}_{\mathrm{vas\_z15}}$ |  |
| $v_{\mathrm{FLOW\_ldh\_vas\_z15\_vas\_z16}}$ | `FLOW_ldh_vas_z15_vas_z16` | flow of LDH in the vascular space from z15 to z16 | $\mathrm{ldh}_{\mathrm{vas\_z15}} \longrightarrow \mathrm{ldh}_{\mathrm{vas\_z16}}$ |  |
| $v_{\mathrm{FLOW\_ldh\_vas\_z16\_vas\_z17}}$ | `FLOW_ldh_vas_z16_vas_z17` | flow of LDH in the vascular space from z16 to z17 | $\mathrm{ldh}_{\mathrm{vas\_z16}} \longrightarrow \mathrm{ldh}_{\mathrm{vas\_z17}}$ |  |
| $v_{\mathrm{FLOW\_ldh\_vas\_z17\_vas\_z18}}$ | `FLOW_ldh_vas_z17_vas_z18` | flow of LDH in the vascular space from z17 to z18 | $\mathrm{ldh}_{\mathrm{vas\_z17}} \longrightarrow \mathrm{ldh}_{\mathrm{vas\_z18}}$ |  |
| $v_{\mathrm{FLOW\_ldh\_vas\_z18\_vas\_z19}}$ | `FLOW_ldh_vas_z18_vas_z19` | flow of LDH in the vascular space from z18 to z19 | $\mathrm{ldh}_{\mathrm{vas\_z18}} \longrightarrow \mathrm{ldh}_{\mathrm{vas\_z19}}$ |  |
| $v_{\mathrm{FLOW\_ldh\_vas\_z19\_vas\_z20}}$ | `FLOW_ldh_vas_z19_vas_z20` | flow of LDH in the vascular space from z19 to z20 | $\mathrm{ldh}_{\mathrm{vas\_z19}} \longrightarrow \mathrm{ldh}_{\mathrm{vas\_z20}}$ |  |
| $v_{\mathrm{FLOW\_damp\_vas\_z1\_vas\_z2}}$ | `FLOW_damp_vas_z1_vas_z2` | flow of tracer damp in the vascular space from z1 to z2 | $\mathrm{damp}_{\mathrm{vas\_z1}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z2}}$ |  |
| $v_{\mathrm{FLOW\_damp\_vas\_z2\_vas\_z3}}$ | `FLOW_damp_vas_z2_vas_z3` | flow of tracer damp in the vascular space from z2 to z3 | $\mathrm{damp}_{\mathrm{vas\_z2}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z3}}$ |  |
| $v_{\mathrm{FLOW\_damp\_vas\_z3\_vas\_z4}}$ | `FLOW_damp_vas_z3_vas_z4` | flow of tracer damp in the vascular space from z3 to z4 | $\mathrm{damp}_{\mathrm{vas\_z3}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z4}}$ |  |
| $v_{\mathrm{FLOW\_damp\_vas\_z4\_vas\_z5}}$ | `FLOW_damp_vas_z4_vas_z5` | flow of tracer damp in the vascular space from z4 to z5 | $\mathrm{damp}_{\mathrm{vas\_z4}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z5}}$ |  |
| $v_{\mathrm{FLOW\_damp\_vas\_z5\_vas\_z6}}$ | `FLOW_damp_vas_z5_vas_z6` | flow of tracer damp in the vascular space from z5 to z6 | $\mathrm{damp}_{\mathrm{vas\_z5}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z6}}$ |  |
| $v_{\mathrm{FLOW\_damp\_vas\_z6\_vas\_z7}}$ | `FLOW_damp_vas_z6_vas_z7` | flow of tracer damp in the vascular space from z6 to z7 | $\mathrm{damp}_{\mathrm{vas\_z6}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z7}}$ |  |
| $v_{\mathrm{FLOW\_damp\_vas\_z7\_vas\_z8}}$ | `FLOW_damp_vas_z7_vas_z8` | flow of tracer damp in the vascular space from z7 to z8 | $\mathrm{damp}_{\mathrm{vas\_z7}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z8}}$ |  |
| $v_{\mathrm{FLOW\_damp\_vas\_z8\_vas\_z9}}$ | `FLOW_damp_vas_z8_vas_z9` | flow of tracer damp in the vascular space from z8 to z9 | $\mathrm{damp}_{\mathrm{vas\_z8}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z9}}$ |  |
| $v_{\mathrm{FLOW\_damp\_vas\_z9\_vas\_z10}}$ | `FLOW_damp_vas_z9_vas_z10` | flow of tracer damp in the vascular space from z9 to z10 | $\mathrm{damp}_{\mathrm{vas\_z9}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z10}}$ |  |
| $v_{\mathrm{FLOW\_damp\_vas\_z10\_vas\_z11}}$ | `FLOW_damp_vas_z10_vas_z11` | flow of tracer damp in the vascular space from z10 to z11 | $\mathrm{damp}_{\mathrm{vas\_z10}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z11}}$ |  |
| $v_{\mathrm{FLOW\_damp\_vas\_z11\_vas\_z12}}$ | `FLOW_damp_vas_z11_vas_z12` | flow of tracer damp in the vascular space from z11 to z12 | $\mathrm{damp}_{\mathrm{vas\_z11}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z12}}$ |  |
| $v_{\mathrm{FLOW\_damp\_vas\_z12\_vas\_z13}}$ | `FLOW_damp_vas_z12_vas_z13` | flow of tracer damp in the vascular space from z12 to z13 | $\mathrm{damp}_{\mathrm{vas\_z12}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z13}}$ |  |
| $v_{\mathrm{FLOW\_damp\_vas\_z13\_vas\_z14}}$ | `FLOW_damp_vas_z13_vas_z14` | flow of tracer damp in the vascular space from z13 to z14 | $\mathrm{damp}_{\mathrm{vas\_z13}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z14}}$ |  |
| $v_{\mathrm{FLOW\_damp\_vas\_z14\_vas\_z15}}$ | `FLOW_damp_vas_z14_vas_z15` | flow of tracer damp in the vascular space from z14 to z15 | $\mathrm{damp}_{\mathrm{vas\_z14}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z15}}$ |  |
| $v_{\mathrm{FLOW\_damp\_vas\_z15\_vas\_z16}}$ | `FLOW_damp_vas_z15_vas_z16` | flow of tracer damp in the vascular space from z15 to z16 | $\mathrm{damp}_{\mathrm{vas\_z15}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z16}}$ |  |
| $v_{\mathrm{FLOW\_damp\_vas\_z16\_vas\_z17}}$ | `FLOW_damp_vas_z16_vas_z17` | flow of tracer damp in the vascular space from z16 to z17 | $\mathrm{damp}_{\mathrm{vas\_z16}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z17}}$ |  |
| $v_{\mathrm{FLOW\_damp\_vas\_z17\_vas\_z18}}$ | `FLOW_damp_vas_z17_vas_z18` | flow of tracer damp in the vascular space from z17 to z18 | $\mathrm{damp}_{\mathrm{vas\_z17}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z18}}$ |  |
| $v_{\mathrm{FLOW\_damp\_vas\_z18\_vas\_z19}}$ | `FLOW_damp_vas_z18_vas_z19` | flow of tracer damp in the vascular space from z18 to z19 | $\mathrm{damp}_{\mathrm{vas\_z18}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z19}}$ |  |
| $v_{\mathrm{FLOW\_damp\_vas\_z19\_vas\_z20}}$ | `FLOW_damp_vas_z19_vas_z20` | flow of tracer damp in the vascular space from z19 to z20 | $\mathrm{damp}_{\mathrm{vas\_z19}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z20}}$ |  |
| $v_{\mathrm{FLOW\_hbo2\_vas\_z1\_vas\_z2}}$ | `FLOW_hbo2_vas_z1_vas_z2` | flow of tracer hbo2 in the vascular space from z1 to z2 | $\mathrm{hbo2}_{\mathrm{vas\_z1}} \longrightarrow \mathrm{hbo2}_{\mathrm{vas\_z2}}$ |  |
| $v_{\mathrm{FLOW\_hbo2\_vas\_z2\_vas\_z3}}$ | `FLOW_hbo2_vas_z2_vas_z3` | flow of tracer hbo2 in the vascular space from z2 to z3 | $\mathrm{hbo2}_{\mathrm{vas\_z2}} \longrightarrow \mathrm{hbo2}_{\mathrm{vas\_z3}}$ |  |
| $v_{\mathrm{FLOW\_hbo2\_vas\_z3\_vas\_z4}}$ | `FLOW_hbo2_vas_z3_vas_z4` | flow of tracer hbo2 in the vascular space from z3 to z4 | $\mathrm{hbo2}_{\mathrm{vas\_z3}} \longrightarrow \mathrm{hbo2}_{\mathrm{vas\_z4}}$ |  |
| $v_{\mathrm{FLOW\_hbo2\_vas\_z4\_vas\_z5}}$ | `FLOW_hbo2_vas_z4_vas_z5` | flow of tracer hbo2 in the vascular space from z4 to z5 | $\mathrm{hbo2}_{\mathrm{vas\_z4}} \longrightarrow \mathrm{hbo2}_{\mathrm{vas\_z5}}$ |  |
| $v_{\mathrm{FLOW\_hbo2\_vas\_z5\_vas\_z6}}$ | `FLOW_hbo2_vas_z5_vas_z6` | flow of tracer hbo2 in the vascular space from z5 to z6 | $\mathrm{hbo2}_{\mathrm{vas\_z5}} \longrightarrow \mathrm{hbo2}_{\mathrm{vas\_z6}}$ |  |
| $v_{\mathrm{FLOW\_hbo2\_vas\_z6\_vas\_z7}}$ | `FLOW_hbo2_vas_z6_vas_z7` | flow of tracer hbo2 in the vascular space from z6 to z7 | $\mathrm{hbo2}_{\mathrm{vas\_z6}} \longrightarrow \mathrm{hbo2}_{\mathrm{vas\_z7}}$ |  |
| $v_{\mathrm{FLOW\_hbo2\_vas\_z7\_vas\_z8}}$ | `FLOW_hbo2_vas_z7_vas_z8` | flow of tracer hbo2 in the vascular space from z7 to z8 | $\mathrm{hbo2}_{\mathrm{vas\_z7}} \longrightarrow \mathrm{hbo2}_{\mathrm{vas\_z8}}$ |  |
| $v_{\mathrm{FLOW\_hbo2\_vas\_z8\_vas\_z9}}$ | `FLOW_hbo2_vas_z8_vas_z9` | flow of tracer hbo2 in the vascular space from z8 to z9 | $\mathrm{hbo2}_{\mathrm{vas\_z8}} \longrightarrow \mathrm{hbo2}_{\mathrm{vas\_z9}}$ |  |
| $v_{\mathrm{FLOW\_hbo2\_vas\_z9\_vas\_z10}}$ | `FLOW_hbo2_vas_z9_vas_z10` | flow of tracer hbo2 in the vascular space from z9 to z10 | $\mathrm{hbo2}_{\mathrm{vas\_z9}} \longrightarrow \mathrm{hbo2}_{\mathrm{vas\_z10}}$ |  |
| $v_{\mathrm{FLOW\_hbo2\_vas\_z10\_vas\_z11}}$ | `FLOW_hbo2_vas_z10_vas_z11` | flow of tracer hbo2 in the vascular space from z10 to z11 | $\mathrm{hbo2}_{\mathrm{vas\_z10}} \longrightarrow \mathrm{hbo2}_{\mathrm{vas\_z11}}$ |  |
| $v_{\mathrm{FLOW\_hbo2\_vas\_z11\_vas\_z12}}$ | `FLOW_hbo2_vas_z11_vas_z12` | flow of tracer hbo2 in the vascular space from z11 to z12 | $\mathrm{hbo2}_{\mathrm{vas\_z11}} \longrightarrow \mathrm{hbo2}_{\mathrm{vas\_z12}}$ |  |
| $v_{\mathrm{FLOW\_hbo2\_vas\_z12\_vas\_z13}}$ | `FLOW_hbo2_vas_z12_vas_z13` | flow of tracer hbo2 in the vascular space from z12 to z13 | $\mathrm{hbo2}_{\mathrm{vas\_z12}} \longrightarrow \mathrm{hbo2}_{\mathrm{vas\_z13}}$ |  |
| $v_{\mathrm{FLOW\_hbo2\_vas\_z13\_vas\_z14}}$ | `FLOW_hbo2_vas_z13_vas_z14` | flow of tracer hbo2 in the vascular space from z13 to z14 | $\mathrm{hbo2}_{\mathrm{vas\_z13}} \longrightarrow \mathrm{hbo2}_{\mathrm{vas\_z14}}$ |  |
| $v_{\mathrm{FLOW\_hbo2\_vas\_z14\_vas\_z15}}$ | `FLOW_hbo2_vas_z14_vas_z15` | flow of tracer hbo2 in the vascular space from z14 to z15 | $\mathrm{hbo2}_{\mathrm{vas\_z14}} \longrightarrow \mathrm{hbo2}_{\mathrm{vas\_z15}}$ |  |
| $v_{\mathrm{FLOW\_hbo2\_vas\_z15\_vas\_z16}}$ | `FLOW_hbo2_vas_z15_vas_z16` | flow of tracer hbo2 in the vascular space from z15 to z16 | $\mathrm{hbo2}_{\mathrm{vas\_z15}} \longrightarrow \mathrm{hbo2}_{\mathrm{vas\_z16}}$ |  |
| $v_{\mathrm{FLOW\_hbo2\_vas\_z16\_vas\_z17}}$ | `FLOW_hbo2_vas_z16_vas_z17` | flow of tracer hbo2 in the vascular space from z16 to z17 | $\mathrm{hbo2}_{\mathrm{vas\_z16}} \longrightarrow \mathrm{hbo2}_{\mathrm{vas\_z17}}$ |  |
| $v_{\mathrm{FLOW\_hbo2\_vas\_z17\_vas\_z18}}$ | `FLOW_hbo2_vas_z17_vas_z18` | flow of tracer hbo2 in the vascular space from z17 to z18 | $\mathrm{hbo2}_{\mathrm{vas\_z17}} \longrightarrow \mathrm{hbo2}_{\mathrm{vas\_z18}}$ |  |
| $v_{\mathrm{FLOW\_hbo2\_vas\_z18\_vas\_z19}}$ | `FLOW_hbo2_vas_z18_vas_z19` | flow of tracer hbo2 in the vascular space from z18 to z19 | $\mathrm{hbo2}_{\mathrm{vas\_z18}} \longrightarrow \mathrm{hbo2}_{\mathrm{vas\_z19}}$ |  |
| $v_{\mathrm{FLOW\_hbo2\_vas\_z19\_vas\_z20}}$ | `FLOW_hbo2_vas_z19_vas_z20` | flow of tracer hbo2 in the vascular space from z19 to z20 | $\mathrm{hbo2}_{\mathrm{vas\_z19}} \longrightarrow \mathrm{hbo2}_{\mathrm{vas\_z20}}$ |  |
| $v_{\mathrm{FLOW\_tca\_vas\_z1\_vas\_z2}}$ | `FLOW_tca_vas_z1_vas_z2` | flow of tracer tca in the vascular space from z1 to z2 | $\mathrm{tca}_{\mathrm{vas\_z1}} \longrightarrow \mathrm{tca}_{\mathrm{vas\_z2}}$ |  |
| $v_{\mathrm{FLOW\_tca\_vas\_z2\_vas\_z3}}$ | `FLOW_tca_vas_z2_vas_z3` | flow of tracer tca in the vascular space from z2 to z3 | $\mathrm{tca}_{\mathrm{vas\_z2}} \longrightarrow \mathrm{tca}_{\mathrm{vas\_z3}}$ |  |
| $v_{\mathrm{FLOW\_tca\_vas\_z3\_vas\_z4}}$ | `FLOW_tca_vas_z3_vas_z4` | flow of tracer tca in the vascular space from z3 to z4 | $\mathrm{tca}_{\mathrm{vas\_z3}} \longrightarrow \mathrm{tca}_{\mathrm{vas\_z4}}$ |  |
| $v_{\mathrm{FLOW\_tca\_vas\_z4\_vas\_z5}}$ | `FLOW_tca_vas_z4_vas_z5` | flow of tracer tca in the vascular space from z4 to z5 | $\mathrm{tca}_{\mathrm{vas\_z4}} \longrightarrow \mathrm{tca}_{\mathrm{vas\_z5}}$ |  |
| $v_{\mathrm{FLOW\_tca\_vas\_z5\_vas\_z6}}$ | `FLOW_tca_vas_z5_vas_z6` | flow of tracer tca in the vascular space from z5 to z6 | $\mathrm{tca}_{\mathrm{vas\_z5}} \longrightarrow \mathrm{tca}_{\mathrm{vas\_z6}}$ |  |
| $v_{\mathrm{FLOW\_tca\_vas\_z6\_vas\_z7}}$ | `FLOW_tca_vas_z6_vas_z7` | flow of tracer tca in the vascular space from z6 to z7 | $\mathrm{tca}_{\mathrm{vas\_z6}} \longrightarrow \mathrm{tca}_{\mathrm{vas\_z7}}$ |  |
| $v_{\mathrm{FLOW\_tca\_vas\_z7\_vas\_z8}}$ | `FLOW_tca_vas_z7_vas_z8` | flow of tracer tca in the vascular space from z7 to z8 | $\mathrm{tca}_{\mathrm{vas\_z7}} \longrightarrow \mathrm{tca}_{\mathrm{vas\_z8}}$ |  |
| $v_{\mathrm{FLOW\_tca\_vas\_z8\_vas\_z9}}$ | `FLOW_tca_vas_z8_vas_z9` | flow of tracer tca in the vascular space from z8 to z9 | $\mathrm{tca}_{\mathrm{vas\_z8}} \longrightarrow \mathrm{tca}_{\mathrm{vas\_z9}}$ |  |
| $v_{\mathrm{FLOW\_tca\_vas\_z9\_vas\_z10}}$ | `FLOW_tca_vas_z9_vas_z10` | flow of tracer tca in the vascular space from z9 to z10 | $\mathrm{tca}_{\mathrm{vas\_z9}} \longrightarrow \mathrm{tca}_{\mathrm{vas\_z10}}$ |  |
| $v_{\mathrm{FLOW\_tca\_vas\_z10\_vas\_z11}}$ | `FLOW_tca_vas_z10_vas_z11` | flow of tracer tca in the vascular space from z10 to z11 | $\mathrm{tca}_{\mathrm{vas\_z10}} \longrightarrow \mathrm{tca}_{\mathrm{vas\_z11}}$ |  |
| $v_{\mathrm{FLOW\_tca\_vas\_z11\_vas\_z12}}$ | `FLOW_tca_vas_z11_vas_z12` | flow of tracer tca in the vascular space from z11 to z12 | $\mathrm{tca}_{\mathrm{vas\_z11}} \longrightarrow \mathrm{tca}_{\mathrm{vas\_z12}}$ |  |
| $v_{\mathrm{FLOW\_tca\_vas\_z12\_vas\_z13}}$ | `FLOW_tca_vas_z12_vas_z13` | flow of tracer tca in the vascular space from z12 to z13 | $\mathrm{tca}_{\mathrm{vas\_z12}} \longrightarrow \mathrm{tca}_{\mathrm{vas\_z13}}$ |  |
| $v_{\mathrm{FLOW\_tca\_vas\_z13\_vas\_z14}}$ | `FLOW_tca_vas_z13_vas_z14` | flow of tracer tca in the vascular space from z13 to z14 | $\mathrm{tca}_{\mathrm{vas\_z13}} \longrightarrow \mathrm{tca}_{\mathrm{vas\_z14}}$ |  |
| $v_{\mathrm{FLOW\_tca\_vas\_z14\_vas\_z15}}$ | `FLOW_tca_vas_z14_vas_z15` | flow of tracer tca in the vascular space from z14 to z15 | $\mathrm{tca}_{\mathrm{vas\_z14}} \longrightarrow \mathrm{tca}_{\mathrm{vas\_z15}}$ |  |
| $v_{\mathrm{FLOW\_tca\_vas\_z15\_vas\_z16}}$ | `FLOW_tca_vas_z15_vas_z16` | flow of tracer tca in the vascular space from z15 to z16 | $\mathrm{tca}_{\mathrm{vas\_z15}} \longrightarrow \mathrm{tca}_{\mathrm{vas\_z16}}$ |  |
| $v_{\mathrm{FLOW\_tca\_vas\_z16\_vas\_z17}}$ | `FLOW_tca_vas_z16_vas_z17` | flow of tracer tca in the vascular space from z16 to z17 | $\mathrm{tca}_{\mathrm{vas\_z16}} \longrightarrow \mathrm{tca}_{\mathrm{vas\_z17}}$ |  |
| $v_{\mathrm{FLOW\_tca\_vas\_z17\_vas\_z18}}$ | `FLOW_tca_vas_z17_vas_z18` | flow of tracer tca in the vascular space from z17 to z18 | $\mathrm{tca}_{\mathrm{vas\_z17}} \longrightarrow \mathrm{tca}_{\mathrm{vas\_z18}}$ |  |
| $v_{\mathrm{FLOW\_tca\_vas\_z18\_vas\_z19}}$ | `FLOW_tca_vas_z18_vas_z19` | flow of tracer tca in the vascular space from z18 to z19 | $\mathrm{tca}_{\mathrm{vas\_z18}} \longrightarrow \mathrm{tca}_{\mathrm{vas\_z19}}$ |  |
| $v_{\mathrm{FLOW\_tca\_vas\_z19\_vas\_z20}}$ | `FLOW_tca_vas_z19_vas_z20` | flow of tracer tca in the vascular space from z19 to z20 | $\mathrm{tca}_{\mathrm{vas\_z19}} \longrightarrow \mathrm{tca}_{\mathrm{vas\_z20}}$ |  |
| $v_{\mathrm{FLOW\_glc\_res\_in}}$ | `FLOW_glc_res_in` | flow of glc from res to in | $\mathrm{glc}_{\mathrm{res}} \longrightarrow \mathrm{glc}_{\mathrm{in}}$ |  |
| $v_{\mathrm{FLOW\_o2\_res\_in}}$ | `FLOW_o2_res_in` | flow of o2 from res to in | $\mathrm{o2}_{\mathrm{res}} \longrightarrow \mathrm{o2}_{\mathrm{in}}$ |  |
| $v_{\mathrm{FLOW\_lac\_res\_in}}$ | `FLOW_lac_res_in` | flow of lac from res to in | $\mathrm{lac}_{\mathrm{res}} \longrightarrow \mathrm{lac}_{\mathrm{in}}$ |  |
| $v_{\mathrm{FLOW\_co2\_res\_in}}$ | `FLOW_co2_res_in` | flow of co2 from res to in | $\mathrm{co2}_{\mathrm{res}} \longrightarrow \mathrm{co2}_{\mathrm{in}}$ |  |
| $v_{\mathrm{FLOW\_hco3\_res\_in}}$ | `FLOW_hco3_res_in` | flow of hco3 from res to in | $\mathrm{hco3}_{\mathrm{res}} \longrightarrow \mathrm{hco3}_{\mathrm{in}}$ |  |
| $v_{\mathrm{FLOW\_h\_res\_in}}$ | `FLOW_h_res_in` | flow of h from res to in | $h_{\mathrm{res}} \longrightarrow h_{\mathrm{in}}$ |  |
| $v_{\mathrm{FLOW\_k\_res\_in}}$ | `FLOW_k_res_in` | flow of k from res to in | $k_{\mathrm{res}} \longrightarrow k_{\mathrm{in}}$ |  |
| $v_{\mathrm{FLOW\_alt\_res\_in}}$ | `FLOW_alt_res_in` | flow of alt from res to in | $\mathrm{alt}_{\mathrm{res}} \longrightarrow \mathrm{alt}_{\mathrm{in}}$ |  |
| $v_{\mathrm{FLOW\_ast\_res\_in}}$ | `FLOW_ast_res_in` | flow of ast from res to in | $\mathrm{ast}_{\mathrm{res}} \longrightarrow \mathrm{ast}_{\mathrm{in}}$ |  |
| $v_{\mathrm{FLOW\_ldh\_res\_in}}$ | `FLOW_ldh_res_in` | flow of ldh from res to in | $\mathrm{ldh}_{\mathrm{res}} \longrightarrow \mathrm{ldh}_{\mathrm{in}}$ |  |
| $v_{\mathrm{FLOW\_damp\_res\_in}}$ | `FLOW_damp_res_in` | flow of damp from res to in | $\mathrm{damp}_{\mathrm{res}} \longrightarrow \mathrm{damp}_{\mathrm{in}}$ |  |
| $v_{\mathrm{FLOW\_hbo2\_res\_in}}$ | `FLOW_hbo2_res_in` | flow of hbo2 from res to in | $\mathrm{hbo2}_{\mathrm{res}} \longrightarrow \mathrm{hbo2}_{\mathrm{in}}$ |  |
| $v_{\mathrm{FLOW\_tca\_res\_in}}$ | `FLOW_tca_res_in` | flow of tca from res to in | $\mathrm{tca}_{\mathrm{res}} \longrightarrow \mathrm{tca}_{\mathrm{in}}$ |  |
| $v_{\mathrm{FLOW\_glc\_in\_vas\_z1}}$ | `FLOW_glc_in_vas_z1` | flow of glc from in to z1 | $\mathrm{glc}_{\mathrm{in}} \longrightarrow \mathrm{glc}_{\mathrm{vas\_z1}}$ |  |
| $v_{\mathrm{FLOW\_o2\_in\_vas\_z1}}$ | `FLOW_o2_in_vas_z1` | flow of o2 from in to z1 | $\mathrm{o2}_{\mathrm{in}} \longrightarrow \mathrm{o2}_{\mathrm{vas\_z1}}$ |  |
| $v_{\mathrm{FLOW\_lac\_in\_vas\_z1}}$ | `FLOW_lac_in_vas_z1` | flow of lac from in to z1 | $\mathrm{lac}_{\mathrm{in}} \longrightarrow \mathrm{lac}_{\mathrm{vas\_z1}}$ |  |
| $v_{\mathrm{FLOW\_co2\_in\_vas\_z1}}$ | `FLOW_co2_in_vas_z1` | flow of co2 from in to z1 | $\mathrm{co2}_{\mathrm{in}} \longrightarrow \mathrm{co2}_{\mathrm{vas\_z1}}$ |  |
| $v_{\mathrm{FLOW\_hco3\_in\_vas\_z1}}$ | `FLOW_hco3_in_vas_z1` | flow of hco3 from in to z1 | $\mathrm{hco3}_{\mathrm{in}} \longrightarrow \mathrm{hco3}_{\mathrm{vas\_z1}}$ |  |
| $v_{\mathrm{FLOW\_h\_in\_vas\_z1}}$ | `FLOW_h_in_vas_z1` | flow of h from in to z1 | $h_{\mathrm{in}} \longrightarrow h_{\mathrm{vas\_z1}}$ |  |
| $v_{\mathrm{FLOW\_k\_in\_vas\_z1}}$ | `FLOW_k_in_vas_z1` | flow of k from in to z1 | $k_{\mathrm{in}} \longrightarrow k_{\mathrm{vas\_z1}}$ |  |
| $v_{\mathrm{FLOW\_alt\_in\_vas\_z1}}$ | `FLOW_alt_in_vas_z1` | flow of alt from in to z1 | $\mathrm{alt}_{\mathrm{in}} \longrightarrow \mathrm{alt}_{\mathrm{vas\_z1}}$ |  |
| $v_{\mathrm{FLOW\_ast\_in\_vas\_z1}}$ | `FLOW_ast_in_vas_z1` | flow of ast from in to z1 | $\mathrm{ast}_{\mathrm{in}} \longrightarrow \mathrm{ast}_{\mathrm{vas\_z1}}$ |  |
| $v_{\mathrm{FLOW\_ldh\_in\_vas\_z1}}$ | `FLOW_ldh_in_vas_z1` | flow of ldh from in to z1 | $\mathrm{ldh}_{\mathrm{in}} \longrightarrow \mathrm{ldh}_{\mathrm{vas\_z1}}$ |  |
| $v_{\mathrm{FLOW\_damp\_in\_vas\_z1}}$ | `FLOW_damp_in_vas_z1` | flow of damp from in to z1 | $\mathrm{damp}_{\mathrm{in}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z1}}$ |  |
| $v_{\mathrm{FLOW\_hbo2\_in\_vas\_z1}}$ | `FLOW_hbo2_in_vas_z1` | flow of hbo2 from in to z1 | $\mathrm{hbo2}_{\mathrm{in}} \longrightarrow \mathrm{hbo2}_{\mathrm{vas\_z1}}$ |  |
| $v_{\mathrm{FLOW\_tca\_in\_vas\_z1}}$ | `FLOW_tca_in_vas_z1` | flow of tca from in to z1 | $\mathrm{tca}_{\mathrm{in}} \longrightarrow \mathrm{tca}_{\mathrm{vas\_z1}}$ |  |
| $v_{\mathrm{FLOW\_glc\_vas\_z20\_out}}$ | `FLOW_glc_vas_z20_out` | flow of glc from z20 to out | $\mathrm{glc}_{\mathrm{vas\_z20}} \longrightarrow \mathrm{glc}_{\mathrm{out}}$ |  |
| $v_{\mathrm{FLOW\_o2\_vas\_z20\_out}}$ | `FLOW_o2_vas_z20_out` | flow of o2 from z20 to out | $\mathrm{o2}_{\mathrm{vas\_z20}} \longrightarrow \mathrm{o2}_{\mathrm{out}}$ |  |
| $v_{\mathrm{FLOW\_lac\_vas\_z20\_out}}$ | `FLOW_lac_vas_z20_out` | flow of lac from z20 to out | $\mathrm{lac}_{\mathrm{vas\_z20}} \longrightarrow \mathrm{lac}_{\mathrm{out}}$ |  |
| $v_{\mathrm{FLOW\_co2\_vas\_z20\_out}}$ | `FLOW_co2_vas_z20_out` | flow of co2 from z20 to out | $\mathrm{co2}_{\mathrm{vas\_z20}} \longrightarrow \mathrm{co2}_{\mathrm{out}}$ |  |
| $v_{\mathrm{FLOW\_hco3\_vas\_z20\_out}}$ | `FLOW_hco3_vas_z20_out` | flow of hco3 from z20 to out | $\mathrm{hco3}_{\mathrm{vas\_z20}} \longrightarrow \mathrm{hco3}_{\mathrm{out}}$ |  |
| $v_{\mathrm{FLOW\_h\_vas\_z20\_out}}$ | `FLOW_h_vas_z20_out` | flow of h from z20 to out | $h_{\mathrm{vas\_z20}} \longrightarrow h_{\mathrm{out}}$ |  |
| $v_{\mathrm{FLOW\_k\_vas\_z20\_out}}$ | `FLOW_k_vas_z20_out` | flow of k from z20 to out | $k_{\mathrm{vas\_z20}} \longrightarrow k_{\mathrm{out}}$ |  |
| $v_{\mathrm{FLOW\_alt\_vas\_z20\_out}}$ | `FLOW_alt_vas_z20_out` | flow of alt from z20 to out | $\mathrm{alt}_{\mathrm{vas\_z20}} \longrightarrow \mathrm{alt}_{\mathrm{out}}$ |  |
| $v_{\mathrm{FLOW\_ast\_vas\_z20\_out}}$ | `FLOW_ast_vas_z20_out` | flow of ast from z20 to out | $\mathrm{ast}_{\mathrm{vas\_z20}} \longrightarrow \mathrm{ast}_{\mathrm{out}}$ |  |
| $v_{\mathrm{FLOW\_ldh\_vas\_z20\_out}}$ | `FLOW_ldh_vas_z20_out` | flow of ldh from z20 to out | $\mathrm{ldh}_{\mathrm{vas\_z20}} \longrightarrow \mathrm{ldh}_{\mathrm{out}}$ |  |
| $v_{\mathrm{FLOW\_damp\_vas\_z20\_out}}$ | `FLOW_damp_vas_z20_out` | flow of damp from z20 to out | $\mathrm{damp}_{\mathrm{vas\_z20}} \longrightarrow \mathrm{damp}_{\mathrm{out}}$ |  |
| $v_{\mathrm{FLOW\_hbo2\_vas\_z20\_out}}$ | `FLOW_hbo2_vas_z20_out` | flow of hbo2 from z20 to out | $\mathrm{hbo2}_{\mathrm{vas\_z20}} \longrightarrow \mathrm{hbo2}_{\mathrm{out}}$ |  |
| $v_{\mathrm{FLOW\_tca\_vas\_z20\_out}}$ | `FLOW_tca_vas_z20_out` | flow of tca from z20 to out | $\mathrm{tca}_{\mathrm{vas\_z20}} \longrightarrow \mathrm{tca}_{\mathrm{out}}$ |  |
| $v_{\mathrm{FLOW\_glc\_out\_res}}$ | `FLOW_glc_out_res` | flow of glc from out to res | $\mathrm{glc}_{\mathrm{out}} \longrightarrow \mathrm{glc}_{\mathrm{res}}$ |  |
| $v_{\mathrm{FLOW\_o2\_out\_res}}$ | `FLOW_o2_out_res` | flow of o2 from out to res | $\mathrm{o2}_{\mathrm{out}} \longrightarrow \mathrm{o2}_{\mathrm{res}}$ |  |
| $v_{\mathrm{FLOW\_lac\_out\_res}}$ | `FLOW_lac_out_res` | flow of lac from out to res | $\mathrm{lac}_{\mathrm{out}} \longrightarrow \mathrm{lac}_{\mathrm{res}}$ |  |
| $v_{\mathrm{FLOW\_co2\_out\_res}}$ | `FLOW_co2_out_res` | flow of co2 from out to res | $\mathrm{co2}_{\mathrm{out}} \longrightarrow \mathrm{co2}_{\mathrm{res}}$ |  |
| $v_{\mathrm{FLOW\_hco3\_out\_res}}$ | `FLOW_hco3_out_res` | flow of hco3 from out to res | $\mathrm{hco3}_{\mathrm{out}} \longrightarrow \mathrm{hco3}_{\mathrm{res}}$ |  |
| $v_{\mathrm{FLOW\_h\_out\_res}}$ | `FLOW_h_out_res` | flow of h from out to res | $h_{\mathrm{out}} \longrightarrow h_{\mathrm{res}}$ |  |
| $v_{\mathrm{FLOW\_k\_out\_res}}$ | `FLOW_k_out_res` | flow of k from out to res | $k_{\mathrm{out}} \longrightarrow k_{\mathrm{res}}$ |  |
| $v_{\mathrm{FLOW\_alt\_out\_res}}$ | `FLOW_alt_out_res` | flow of alt from out to res | $\mathrm{alt}_{\mathrm{out}} \longrightarrow \mathrm{alt}_{\mathrm{res}}$ |  |
| $v_{\mathrm{FLOW\_ast\_out\_res}}$ | `FLOW_ast_out_res` | flow of ast from out to res | $\mathrm{ast}_{\mathrm{out}} \longrightarrow \mathrm{ast}_{\mathrm{res}}$ |  |
| $v_{\mathrm{FLOW\_ldh\_out\_res}}$ | `FLOW_ldh_out_res` | flow of ldh from out to res | $\mathrm{ldh}_{\mathrm{out}} \longrightarrow \mathrm{ldh}_{\mathrm{res}}$ |  |
| $v_{\mathrm{FLOW\_damp\_out\_res}}$ | `FLOW_damp_out_res` | flow of damp from out to res | $\mathrm{damp}_{\mathrm{out}} \longrightarrow \mathrm{damp}_{\mathrm{res}}$ |  |
| $v_{\mathrm{FLOW\_hbo2\_out\_res}}$ | `FLOW_hbo2_out_res` | flow of hbo2 from out to res | $\mathrm{hbo2}_{\mathrm{out}} \longrightarrow \mathrm{hbo2}_{\mathrm{res}}$ |  |
| $v_{\mathrm{FLOW\_tca\_out\_res}}$ | `FLOW_tca_out_res` | flow of tca from out to res | $\mathrm{tca}_{\mathrm{out}} \longrightarrow \mathrm{tca}_{\mathrm{res}}$ |  |
| $v_{\mathrm{HBEX\_res}}$ | `HBEX_res` | binding of oxygen to hemoglobin (res) | $\mathrm{o2}_{\mathrm{res}} \rightleftharpoons \mathrm{hbo2}_{\mathrm{res}}$ |  |
| $v_{\mathrm{HBEX\_in}}$ | `HBEX_in` | binding of oxygen to hemoglobin (in) | $\mathrm{o2}_{\mathrm{in}} \rightleftharpoons \mathrm{hbo2}_{\mathrm{in}}$ |  |
| $v_{\mathrm{HBEX\_out}}$ | `HBEX_out` | binding of oxygen to hemoglobin (out) | $\mathrm{o2}_{\mathrm{out}} \rightleftharpoons \mathrm{hbo2}_{\mathrm{out}}$ |  |
| $v_{\mathrm{HBEX\_vas\_z1}}$ | `HBEX_vas_z1` | binding of oxygen to hemoglobin (vas\_z1) | $\mathrm{o2}_{\mathrm{vas\_z1}} \rightleftharpoons \mathrm{hbo2}_{\mathrm{vas\_z1}}$ |  |
| $v_{\mathrm{HBEX\_vas\_z2}}$ | `HBEX_vas_z2` | binding of oxygen to hemoglobin (vas\_z2) | $\mathrm{o2}_{\mathrm{vas\_z2}} \rightleftharpoons \mathrm{hbo2}_{\mathrm{vas\_z2}}$ |  |
| $v_{\mathrm{HBEX\_vas\_z3}}$ | `HBEX_vas_z3` | binding of oxygen to hemoglobin (vas\_z3) | $\mathrm{o2}_{\mathrm{vas\_z3}} \rightleftharpoons \mathrm{hbo2}_{\mathrm{vas\_z3}}$ |  |
| $v_{\mathrm{HBEX\_vas\_z4}}$ | `HBEX_vas_z4` | binding of oxygen to hemoglobin (vas\_z4) | $\mathrm{o2}_{\mathrm{vas\_z4}} \rightleftharpoons \mathrm{hbo2}_{\mathrm{vas\_z4}}$ |  |
| $v_{\mathrm{HBEX\_vas\_z5}}$ | `HBEX_vas_z5` | binding of oxygen to hemoglobin (vas\_z5) | $\mathrm{o2}_{\mathrm{vas\_z5}} \rightleftharpoons \mathrm{hbo2}_{\mathrm{vas\_z5}}$ |  |
| $v_{\mathrm{HBEX\_vas\_z6}}$ | `HBEX_vas_z6` | binding of oxygen to hemoglobin (vas\_z6) | $\mathrm{o2}_{\mathrm{vas\_z6}} \rightleftharpoons \mathrm{hbo2}_{\mathrm{vas\_z6}}$ |  |
| $v_{\mathrm{HBEX\_vas\_z7}}$ | `HBEX_vas_z7` | binding of oxygen to hemoglobin (vas\_z7) | $\mathrm{o2}_{\mathrm{vas\_z7}} \rightleftharpoons \mathrm{hbo2}_{\mathrm{vas\_z7}}$ |  |
| $v_{\mathrm{HBEX\_vas\_z8}}$ | `HBEX_vas_z8` | binding of oxygen to hemoglobin (vas\_z8) | $\mathrm{o2}_{\mathrm{vas\_z8}} \rightleftharpoons \mathrm{hbo2}_{\mathrm{vas\_z8}}$ |  |
| $v_{\mathrm{HBEX\_vas\_z9}}$ | `HBEX_vas_z9` | binding of oxygen to hemoglobin (vas\_z9) | $\mathrm{o2}_{\mathrm{vas\_z9}} \rightleftharpoons \mathrm{hbo2}_{\mathrm{vas\_z9}}$ |  |
| $v_{\mathrm{HBEX\_vas\_z10}}$ | `HBEX_vas_z10` | binding of oxygen to hemoglobin (vas\_z10) | $\mathrm{o2}_{\mathrm{vas\_z10}} \rightleftharpoons \mathrm{hbo2}_{\mathrm{vas\_z10}}$ |  |
| $v_{\mathrm{HBEX\_vas\_z11}}$ | `HBEX_vas_z11` | binding of oxygen to hemoglobin (vas\_z11) | $\mathrm{o2}_{\mathrm{vas\_z11}} \rightleftharpoons \mathrm{hbo2}_{\mathrm{vas\_z11}}$ |  |
| $v_{\mathrm{HBEX\_vas\_z12}}$ | `HBEX_vas_z12` | binding of oxygen to hemoglobin (vas\_z12) | $\mathrm{o2}_{\mathrm{vas\_z12}} \rightleftharpoons \mathrm{hbo2}_{\mathrm{vas\_z12}}$ |  |
| $v_{\mathrm{HBEX\_vas\_z13}}$ | `HBEX_vas_z13` | binding of oxygen to hemoglobin (vas\_z13) | $\mathrm{o2}_{\mathrm{vas\_z13}} \rightleftharpoons \mathrm{hbo2}_{\mathrm{vas\_z13}}$ |  |
| $v_{\mathrm{HBEX\_vas\_z14}}$ | `HBEX_vas_z14` | binding of oxygen to hemoglobin (vas\_z14) | $\mathrm{o2}_{\mathrm{vas\_z14}} \rightleftharpoons \mathrm{hbo2}_{\mathrm{vas\_z14}}$ |  |
| $v_{\mathrm{HBEX\_vas\_z15}}$ | `HBEX_vas_z15` | binding of oxygen to hemoglobin (vas\_z15) | $\mathrm{o2}_{\mathrm{vas\_z15}} \rightleftharpoons \mathrm{hbo2}_{\mathrm{vas\_z15}}$ |  |
| $v_{\mathrm{HBEX\_vas\_z16}}$ | `HBEX_vas_z16` | binding of oxygen to hemoglobin (vas\_z16) | $\mathrm{o2}_{\mathrm{vas\_z16}} \rightleftharpoons \mathrm{hbo2}_{\mathrm{vas\_z16}}$ |  |
| $v_{\mathrm{HBEX\_vas\_z17}}$ | `HBEX_vas_z17` | binding of oxygen to hemoglobin (vas\_z17) | $\mathrm{o2}_{\mathrm{vas\_z17}} \rightleftharpoons \mathrm{hbo2}_{\mathrm{vas\_z17}}$ |  |
| $v_{\mathrm{HBEX\_vas\_z18}}$ | `HBEX_vas_z18` | binding of oxygen to hemoglobin (vas\_z18) | $\mathrm{o2}_{\mathrm{vas\_z18}} \rightleftharpoons \mathrm{hbo2}_{\mathrm{vas\_z18}}$ |  |
| $v_{\mathrm{HBEX\_vas\_z19}}$ | `HBEX_vas_z19` | binding of oxygen to hemoglobin (vas\_z19) | $\mathrm{o2}_{\mathrm{vas\_z19}} \rightleftharpoons \mathrm{hbo2}_{\mathrm{vas\_z19}}$ |  |
| $v_{\mathrm{HBEX\_vas\_z20}}$ | `HBEX_vas_z20` | binding of oxygen to hemoglobin (vas\_z20) | $\mathrm{o2}_{\mathrm{vas\_z20}} \rightleftharpoons \mathrm{hbo2}_{\mathrm{vas\_z20}}$ |  |
| $v_{\mathrm{HBUP\_z1}}$ | `HBUP_z1` | uptake of the oxygen of the carrier into the cells (z1) | $\mathrm{hbo2}_{\mathrm{vas\_z1}} \longrightarrow \mathrm{o2}_{\mathrm{z1\_cell}}$ |  |
| $v_{\mathrm{HBUP\_z2}}$ | `HBUP_z2` | uptake of the oxygen of the carrier into the cells (z2) | $\mathrm{hbo2}_{\mathrm{vas\_z2}} \longrightarrow \mathrm{o2}_{\mathrm{z2\_cell}}$ |  |
| $v_{\mathrm{HBUP\_z3}}$ | `HBUP_z3` | uptake of the oxygen of the carrier into the cells (z3) | $\mathrm{hbo2}_{\mathrm{vas\_z3}} \longrightarrow \mathrm{o2}_{\mathrm{z3\_cell}}$ |  |
| $v_{\mathrm{HBUP\_z4}}$ | `HBUP_z4` | uptake of the oxygen of the carrier into the cells (z4) | $\mathrm{hbo2}_{\mathrm{vas\_z4}} \longrightarrow \mathrm{o2}_{\mathrm{z4\_cell}}$ |  |
| $v_{\mathrm{HBUP\_z5}}$ | `HBUP_z5` | uptake of the oxygen of the carrier into the cells (z5) | $\mathrm{hbo2}_{\mathrm{vas\_z5}} \longrightarrow \mathrm{o2}_{\mathrm{z5\_cell}}$ |  |
| $v_{\mathrm{HBUP\_z6}}$ | `HBUP_z6` | uptake of the oxygen of the carrier into the cells (z6) | $\mathrm{hbo2}_{\mathrm{vas\_z6}} \longrightarrow \mathrm{o2}_{\mathrm{z6\_cell}}$ |  |
| $v_{\mathrm{HBUP\_z7}}$ | `HBUP_z7` | uptake of the oxygen of the carrier into the cells (z7) | $\mathrm{hbo2}_{\mathrm{vas\_z7}} \longrightarrow \mathrm{o2}_{\mathrm{z7\_cell}}$ |  |
| $v_{\mathrm{HBUP\_z8}}$ | `HBUP_z8` | uptake of the oxygen of the carrier into the cells (z8) | $\mathrm{hbo2}_{\mathrm{vas\_z8}} \longrightarrow \mathrm{o2}_{\mathrm{z8\_cell}}$ |  |
| $v_{\mathrm{HBUP\_z9}}$ | `HBUP_z9` | uptake of the oxygen of the carrier into the cells (z9) | $\mathrm{hbo2}_{\mathrm{vas\_z9}} \longrightarrow \mathrm{o2}_{\mathrm{z9\_cell}}$ |  |
| $v_{\mathrm{HBUP\_z10}}$ | `HBUP_z10` | uptake of the oxygen of the carrier into the cells (z10) | $\mathrm{hbo2}_{\mathrm{vas\_z10}} \longrightarrow \mathrm{o2}_{\mathrm{z10\_cell}}$ |  |
| $v_{\mathrm{HBUP\_z11}}$ | `HBUP_z11` | uptake of the oxygen of the carrier into the cells (z11) | $\mathrm{hbo2}_{\mathrm{vas\_z11}} \longrightarrow \mathrm{o2}_{\mathrm{z11\_cell}}$ |  |
| $v_{\mathrm{HBUP\_z12}}$ | `HBUP_z12` | uptake of the oxygen of the carrier into the cells (z12) | $\mathrm{hbo2}_{\mathrm{vas\_z12}} \longrightarrow \mathrm{o2}_{\mathrm{z12\_cell}}$ |  |
| $v_{\mathrm{HBUP\_z13}}$ | `HBUP_z13` | uptake of the oxygen of the carrier into the cells (z13) | $\mathrm{hbo2}_{\mathrm{vas\_z13}} \longrightarrow \mathrm{o2}_{\mathrm{z13\_cell}}$ |  |
| $v_{\mathrm{HBUP\_z14}}$ | `HBUP_z14` | uptake of the oxygen of the carrier into the cells (z14) | $\mathrm{hbo2}_{\mathrm{vas\_z14}} \longrightarrow \mathrm{o2}_{\mathrm{z14\_cell}}$ |  |
| $v_{\mathrm{HBUP\_z15}}$ | `HBUP_z15` | uptake of the oxygen of the carrier into the cells (z15) | $\mathrm{hbo2}_{\mathrm{vas\_z15}} \longrightarrow \mathrm{o2}_{\mathrm{z15\_cell}}$ |  |
| $v_{\mathrm{HBUP\_z16}}$ | `HBUP_z16` | uptake of the oxygen of the carrier into the cells (z16) | $\mathrm{hbo2}_{\mathrm{vas\_z16}} \longrightarrow \mathrm{o2}_{\mathrm{z16\_cell}}$ |  |
| $v_{\mathrm{HBUP\_z17}}$ | `HBUP_z17` | uptake of the oxygen of the carrier into the cells (z17) | $\mathrm{hbo2}_{\mathrm{vas\_z17}} \longrightarrow \mathrm{o2}_{\mathrm{z17\_cell}}$ |  |
| $v_{\mathrm{HBUP\_z18}}$ | `HBUP_z18` | uptake of the oxygen of the carrier into the cells (z18) | $\mathrm{hbo2}_{\mathrm{vas\_z18}} \longrightarrow \mathrm{o2}_{\mathrm{z18\_cell}}$ |  |
| $v_{\mathrm{HBUP\_z19}}$ | `HBUP_z19` | uptake of the oxygen of the carrier into the cells (z19) | $\mathrm{hbo2}_{\mathrm{vas\_z19}} \longrightarrow \mathrm{o2}_{\mathrm{z19\_cell}}$ |  |
| $v_{\mathrm{HBUP\_z20}}$ | `HBUP_z20` | uptake of the oxygen of the carrier into the cells (z20) | $\mathrm{hbo2}_{\mathrm{vas\_z20}} \longrightarrow \mathrm{o2}_{\mathrm{z20\_cell}}$ |  |
| $v_{\mathrm{BUF\_z1}}$ | `BUF_z1` | bicarbonate buffer (ext) | $h_{\mathrm{vas\_z1}} + \mathrm{hco3}_{\mathrm{vas\_z1}} \rightleftharpoons \mathrm{co2}_{\mathrm{vas\_z1}}$ |  |
| $v_{\mathrm{GLCIM\_z1}}$ | `GLCIM_z1` | glucose import | $\mathrm{glc}_{\mathrm{vas\_z1}} \rightleftharpoons \mathrm{glc}_{\mathrm{z1\_cell}}$ |  |
| $v_{\mathrm{O2IM\_z1}}$ | `O2IM_z1` | oxygen import | $\mathrm{o2}_{\mathrm{vas\_z1}} \rightleftharpoons \mathrm{o2}_{\mathrm{z1\_cell}}$ |  |
| $v_{\mathrm{LACEX\_z1}}$ | `LACEX_z1` | lactate export with a proton | $\mathrm{lac}_{\mathrm{z1\_cell}} \rightleftharpoons \mathrm{lac}_{\mathrm{vas\_z1}} + h_{\mathrm{vas\_z1}}$ |  |
| $v_{\mathrm{GLGP\_z1}}$ | `GLGP_z1` | glycogenolysis | $\mathrm{glyc}_{\mathrm{z1\_cell}} \longrightarrow \mathrm{glc}_{\mathrm{z1\_cell}}$ |  |
| $v_{\mathrm{GLC2PYR\_z1}}$ | `GLC2PYR_z1` | glycolysis | $\mathrm{glc}_{\mathrm{z1\_cell}} + 2 \, \mathrm{adp}_{\mathrm{z1\_cell}} + 2 \, \mathrm{nad}_{\mathrm{z1\_cell}} \longrightarrow 2 \, \mathrm{pyr}_{\mathrm{z1\_cell}} + 2 \, \mathrm{atp}_{\mathrm{z1\_cell}} + 2 \, \mathrm{nadh}_{\mathrm{z1\_cell}}$ |  |
| $v_{\mathrm{LDH\_z1}}$ | `LDH_z1` | lactate dehydrogenase | $\mathrm{pyr}_{\mathrm{z1\_cell}} + \mathrm{nadh}_{\mathrm{z1\_cell}} \rightleftharpoons \mathrm{lac}_{\mathrm{z1\_cell}} + \mathrm{nad}_{\mathrm{z1\_cell}}$ |  |
| $v_{\mathrm{ATPU\_z1}}$ | `ATPU_z1` | ATP use | $\mathrm{atp}_{\mathrm{z1\_cell}} \longrightarrow \mathrm{adp}_{\mathrm{z1\_cell}}$ |  |
| $v_{\mathrm{TCA\_z1}}$ | `TCA_z1` | TCA cycle | $\mathrm{pyr}_{\mathrm{z1\_cell}} + 5 \, \mathrm{nad}_{\mathrm{z1\_cell}} \longrightarrow 5 \, \mathrm{nadh}_{\mathrm{z1\_cell}} + 3 \, \mathrm{co2}_{\mathrm{vas\_z1}}$ |  |
| $v_{\mathrm{OXPHOS\_z1}}$ | `OXPHOS_z1` | oxidative phosphorylation | $\mathrm{nadh}_{\mathrm{z1\_cell}} + 0.5 \, \mathrm{o2}_{\mathrm{z1\_cell}} + 3 \, \mathrm{adp}_{\mathrm{z1\_cell}} \longrightarrow \mathrm{nad}_{\mathrm{z1\_cell}} + 3 \, \mathrm{atp}_{\mathrm{z1\_cell}}$ |  |
| $v_{\mathrm{ROSP\_z1}}$ | `ROSP_z1` | ROS production | $\mathrm{nadh}_{\mathrm{z1\_cell}} + \mathrm{o2}_{\mathrm{z1\_cell}} \longrightarrow \mathrm{nad}_{\mathrm{z1\_cell}} + \mathrm{ros}_{\mathrm{z1\_cell}}$ |  |
| $v_{\mathrm{ROSDETOX\_z1}}$ | `ROSDETOX_z1` | ROS detoxification | $\mathrm{ros}_{\mathrm{z1\_cell}} + 2 \, \mathrm{gsh}_{\mathrm{z1\_cell}} \longrightarrow \mathrm{gssg}_{\mathrm{z1\_cell}}$ |  |
| $v_{\mathrm{GR\_z1}}$ | `GR_z1` | glutathione reductase | $\mathrm{gssg}_{\mathrm{z1\_cell}} + \mathrm{nadph}_{\mathrm{z1\_cell}} \longrightarrow 2 \, \mathrm{gsh}_{\mathrm{z1\_cell}} + \mathrm{nadp}_{\mathrm{z1\_cell}}$ |  |
| $v_{\mathrm{PPP\_z1}}$ | `PPP_z1` | pentose phosphate pathway | $\mathrm{glc}_{\mathrm{z1\_cell}} + 12 \, \mathrm{nadp}_{\mathrm{z1\_cell}} \longrightarrow 12 \, \mathrm{nadph}_{\mathrm{z1\_cell}} + 6 \, \mathrm{co2}_{\mathrm{vas\_z1}}$ |  |
| $v_{\mathrm{ALTD\_z1}}$ | `ALTD_z1` | ALT of dying cells | $\mathrm{alt}_{\mathrm{z1\_cell}} \longrightarrow \mathrm{alt}_{\mathrm{z1\_dead}}$ |  |
| $v_{\mathrm{ALTR\_z1}}$ | `ALTR_z1` | ALT release of necrotic cells | $\mathrm{alt}_{\mathrm{z1\_dead}} \longrightarrow \mathrm{alt}_{\mathrm{vas\_z1}}$ |  |
| $v_{\mathrm{ASTD\_z1}}$ | `ASTD_z1` | AST of dying cells | $\mathrm{ast}_{\mathrm{z1\_cell}} \longrightarrow \mathrm{ast}_{\mathrm{z1\_dead}}$ |  |
| $v_{\mathrm{ASTR\_z1}}$ | `ASTR_z1` | AST release of necrotic cells | $\mathrm{ast}_{\mathrm{z1\_dead}} \longrightarrow \mathrm{ast}_{\mathrm{vas\_z1}}$ |  |
| $v_{\mathrm{LDHD\_z1}}$ | `LDHD_z1` | LDH of dying cells | $\mathrm{ldh}_{\mathrm{z1\_cell}} \longrightarrow \mathrm{ldh}_{\mathrm{z1\_dead}}$ |  |
| $v_{\mathrm{LDHR\_z1}}$ | `LDHR_z1` | LDH release of necrotic cells | $\mathrm{ldh}_{\mathrm{z1\_dead}} \longrightarrow \mathrm{ldh}_{\mathrm{vas\_z1}}$ |  |
| $v_{\mathrm{KD\_z1}}$ | `KD_z1` | potassium of dying cells | $k_{\mathrm{z1\_cell}} \longrightarrow k_{\mathrm{z1\_dead}}$ |  |
| $v_{\mathrm{KR\_z1}}$ | `KR_z1` | potassium release of necrotic cells | $k_{\mathrm{z1\_dead}} \longrightarrow k_{\mathrm{vas\_z1}}$ |  |
| $v_{\mathrm{NTCP\_z1}}$ | `NTCP_z1` | uptake of bile acids into the cells | $\mathrm{tca}_{\mathrm{vas\_z1}} \longrightarrow \mathrm{bsc}_{\mathrm{z1\_cell}}$ |  |
| $v_{\mathrm{BSEP\_z1}}$ | `BSEP_z1` | secretion of bile salts into the bile | $\mathrm{bsc}_{\mathrm{z1\_cell}} \longrightarrow \varnothing$ | $\mathrm{atp}_{\mathrm{z1\_cell}}$ |
| $v_{\mathrm{REP\_z1}}$ | `REP_z1` | ATP use of the restoration | $\mathrm{atp}_{\mathrm{z1\_cell}} \longrightarrow \mathrm{adp}_{\mathrm{z1\_cell}}$ |  |
| $v_{\mathrm{SDH\_z1}}$ | `SDH_z1` | oxidation of the succinate of the ischemia | $\mathrm{suc}_{\mathrm{z1\_cell}} + 0.5 \, \mathrm{o2}_{\mathrm{z1\_cell}} \longrightarrow \varnothing$ |  |
| $v_{\mathrm{RET\_z1}}$ | `RET_z1` | ROS of the reverse electron transport | $\varnothing \longrightarrow \mathrm{ros}_{\mathrm{z1\_cell}}$ | $\mathrm{suc}_{\mathrm{z1\_cell}}, \mathrm{o2}_{\mathrm{z1\_cell}}$ |
| $v_{\mathrm{FAO\_z1}}$ | `FAO_z1` | beta-oxidation and ketogenesis of fatty acids | $\mathrm{fa}_{\mathrm{z1\_cell}} + 14 \, \mathrm{nad}_{\mathrm{z1\_cell}} \longrightarrow 14 \, \mathrm{nadh}_{\mathrm{z1\_cell}} + 4 \, h_{\mathrm{vas\_z1}}$ |  |
| $v_{\mathrm{DAMPR\_z1}}$ | `DAMPR_z1` | release of cytoplasmic HMGB1 into the sinusoid | $\mathrm{hmgb1c}_{\mathrm{z1\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z1}}$ |  |
| $v_{\mathrm{DAMPD\_z1}}$ | `DAMPD_z1` | release of the signal by dying cells | $\varnothing \longrightarrow \mathrm{damp}_{\mathrm{vas\_z1}}$ |  |
| $v_{\mathrm{HMGB1R\_z1}}$ | `HMGB1R_z1` | translocation of nuclear HMGB1 | $\mathrm{hmgb1}_{\mathrm{z1\_cell}} \longrightarrow \mathrm{hmgb1c}_{\mathrm{z1\_cell}}$ | $\mathrm{ros}_{\mathrm{z1\_cell}}$ |
| $v_{\mathrm{HMGB1D\_z1}}$ | `HMGB1D_z1` | release of the nuclear HMGB1 of dying cells | $\mathrm{hmgb1}_{\mathrm{z1\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z1}}$ |  |
| $v_{\mathrm{HMGB1CD\_z1}}$ | `HMGB1CD_z1` | release of the cytoplasmic HMGB1 of dying cells | $\mathrm{hmgb1c}_{\mathrm{z1\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z1}}$ |  |
| $v_{\mathrm{BUF\_z2}}$ | `BUF_z2` | bicarbonate buffer (ext) | $h_{\mathrm{vas\_z2}} + \mathrm{hco3}_{\mathrm{vas\_z2}} \rightleftharpoons \mathrm{co2}_{\mathrm{vas\_z2}}$ |  |
| $v_{\mathrm{GLCIM\_z2}}$ | `GLCIM_z2` | glucose import | $\mathrm{glc}_{\mathrm{vas\_z2}} \rightleftharpoons \mathrm{glc}_{\mathrm{z2\_cell}}$ |  |
| $v_{\mathrm{O2IM\_z2}}$ | `O2IM_z2` | oxygen import | $\mathrm{o2}_{\mathrm{vas\_z2}} \rightleftharpoons \mathrm{o2}_{\mathrm{z2\_cell}}$ |  |
| $v_{\mathrm{LACEX\_z2}}$ | `LACEX_z2` | lactate export with a proton | $\mathrm{lac}_{\mathrm{z2\_cell}} \rightleftharpoons \mathrm{lac}_{\mathrm{vas\_z2}} + h_{\mathrm{vas\_z2}}$ |  |
| $v_{\mathrm{GLGP\_z2}}$ | `GLGP_z2` | glycogenolysis | $\mathrm{glyc}_{\mathrm{z2\_cell}} \longrightarrow \mathrm{glc}_{\mathrm{z2\_cell}}$ |  |
| $v_{\mathrm{GLC2PYR\_z2}}$ | `GLC2PYR_z2` | glycolysis | $\mathrm{glc}_{\mathrm{z2\_cell}} + 2 \, \mathrm{adp}_{\mathrm{z2\_cell}} + 2 \, \mathrm{nad}_{\mathrm{z2\_cell}} \longrightarrow 2 \, \mathrm{pyr}_{\mathrm{z2\_cell}} + 2 \, \mathrm{atp}_{\mathrm{z2\_cell}} + 2 \, \mathrm{nadh}_{\mathrm{z2\_cell}}$ |  |
| $v_{\mathrm{LDH\_z2}}$ | `LDH_z2` | lactate dehydrogenase | $\mathrm{pyr}_{\mathrm{z2\_cell}} + \mathrm{nadh}_{\mathrm{z2\_cell}} \rightleftharpoons \mathrm{lac}_{\mathrm{z2\_cell}} + \mathrm{nad}_{\mathrm{z2\_cell}}$ |  |
| $v_{\mathrm{ATPU\_z2}}$ | `ATPU_z2` | ATP use | $\mathrm{atp}_{\mathrm{z2\_cell}} \longrightarrow \mathrm{adp}_{\mathrm{z2\_cell}}$ |  |
| $v_{\mathrm{TCA\_z2}}$ | `TCA_z2` | TCA cycle | $\mathrm{pyr}_{\mathrm{z2\_cell}} + 5 \, \mathrm{nad}_{\mathrm{z2\_cell}} \longrightarrow 5 \, \mathrm{nadh}_{\mathrm{z2\_cell}} + 3 \, \mathrm{co2}_{\mathrm{vas\_z2}}$ |  |
| $v_{\mathrm{OXPHOS\_z2}}$ | `OXPHOS_z2` | oxidative phosphorylation | $\mathrm{nadh}_{\mathrm{z2\_cell}} + 0.5 \, \mathrm{o2}_{\mathrm{z2\_cell}} + 3 \, \mathrm{adp}_{\mathrm{z2\_cell}} \longrightarrow \mathrm{nad}_{\mathrm{z2\_cell}} + 3 \, \mathrm{atp}_{\mathrm{z2\_cell}}$ |  |
| $v_{\mathrm{ROSP\_z2}}$ | `ROSP_z2` | ROS production | $\mathrm{nadh}_{\mathrm{z2\_cell}} + \mathrm{o2}_{\mathrm{z2\_cell}} \longrightarrow \mathrm{nad}_{\mathrm{z2\_cell}} + \mathrm{ros}_{\mathrm{z2\_cell}}$ |  |
| $v_{\mathrm{ROSDETOX\_z2}}$ | `ROSDETOX_z2` | ROS detoxification | $\mathrm{ros}_{\mathrm{z2\_cell}} + 2 \, \mathrm{gsh}_{\mathrm{z2\_cell}} \longrightarrow \mathrm{gssg}_{\mathrm{z2\_cell}}$ |  |
| $v_{\mathrm{GR\_z2}}$ | `GR_z2` | glutathione reductase | $\mathrm{gssg}_{\mathrm{z2\_cell}} + \mathrm{nadph}_{\mathrm{z2\_cell}} \longrightarrow 2 \, \mathrm{gsh}_{\mathrm{z2\_cell}} + \mathrm{nadp}_{\mathrm{z2\_cell}}$ |  |
| $v_{\mathrm{PPP\_z2}}$ | `PPP_z2` | pentose phosphate pathway | $\mathrm{glc}_{\mathrm{z2\_cell}} + 12 \, \mathrm{nadp}_{\mathrm{z2\_cell}} \longrightarrow 12 \, \mathrm{nadph}_{\mathrm{z2\_cell}} + 6 \, \mathrm{co2}_{\mathrm{vas\_z2}}$ |  |
| $v_{\mathrm{ALTD\_z2}}$ | `ALTD_z2` | ALT of dying cells | $\mathrm{alt}_{\mathrm{z2\_cell}} \longrightarrow \mathrm{alt}_{\mathrm{z2\_dead}}$ |  |
| $v_{\mathrm{ALTR\_z2}}$ | `ALTR_z2` | ALT release of necrotic cells | $\mathrm{alt}_{\mathrm{z2\_dead}} \longrightarrow \mathrm{alt}_{\mathrm{vas\_z2}}$ |  |
| $v_{\mathrm{ASTD\_z2}}$ | `ASTD_z2` | AST of dying cells | $\mathrm{ast}_{\mathrm{z2\_cell}} \longrightarrow \mathrm{ast}_{\mathrm{z2\_dead}}$ |  |
| $v_{\mathrm{ASTR\_z2}}$ | `ASTR_z2` | AST release of necrotic cells | $\mathrm{ast}_{\mathrm{z2\_dead}} \longrightarrow \mathrm{ast}_{\mathrm{vas\_z2}}$ |  |
| $v_{\mathrm{LDHD\_z2}}$ | `LDHD_z2` | LDH of dying cells | $\mathrm{ldh}_{\mathrm{z2\_cell}} \longrightarrow \mathrm{ldh}_{\mathrm{z2\_dead}}$ |  |
| $v_{\mathrm{LDHR\_z2}}$ | `LDHR_z2` | LDH release of necrotic cells | $\mathrm{ldh}_{\mathrm{z2\_dead}} \longrightarrow \mathrm{ldh}_{\mathrm{vas\_z2}}$ |  |
| $v_{\mathrm{KD\_z2}}$ | `KD_z2` | potassium of dying cells | $k_{\mathrm{z2\_cell}} \longrightarrow k_{\mathrm{z2\_dead}}$ |  |
| $v_{\mathrm{KR\_z2}}$ | `KR_z2` | potassium release of necrotic cells | $k_{\mathrm{z2\_dead}} \longrightarrow k_{\mathrm{vas\_z2}}$ |  |
| $v_{\mathrm{NTCP\_z2}}$ | `NTCP_z2` | uptake of bile acids into the cells | $\mathrm{tca}_{\mathrm{vas\_z2}} \longrightarrow \mathrm{bsc}_{\mathrm{z2\_cell}}$ |  |
| $v_{\mathrm{BSEP\_z2}}$ | `BSEP_z2` | secretion of bile salts into the bile | $\mathrm{bsc}_{\mathrm{z2\_cell}} \longrightarrow \varnothing$ | $\mathrm{atp}_{\mathrm{z2\_cell}}$ |
| $v_{\mathrm{REP\_z2}}$ | `REP_z2` | ATP use of the restoration | $\mathrm{atp}_{\mathrm{z2\_cell}} \longrightarrow \mathrm{adp}_{\mathrm{z2\_cell}}$ |  |
| $v_{\mathrm{SDH\_z2}}$ | `SDH_z2` | oxidation of the succinate of the ischemia | $\mathrm{suc}_{\mathrm{z2\_cell}} + 0.5 \, \mathrm{o2}_{\mathrm{z2\_cell}} \longrightarrow \varnothing$ |  |
| $v_{\mathrm{RET\_z2}}$ | `RET_z2` | ROS of the reverse electron transport | $\varnothing \longrightarrow \mathrm{ros}_{\mathrm{z2\_cell}}$ | $\mathrm{suc}_{\mathrm{z2\_cell}}, \mathrm{o2}_{\mathrm{z2\_cell}}$ |
| $v_{\mathrm{FAO\_z2}}$ | `FAO_z2` | beta-oxidation and ketogenesis of fatty acids | $\mathrm{fa}_{\mathrm{z2\_cell}} + 14 \, \mathrm{nad}_{\mathrm{z2\_cell}} \longrightarrow 14 \, \mathrm{nadh}_{\mathrm{z2\_cell}} + 4 \, h_{\mathrm{vas\_z2}}$ |  |
| $v_{\mathrm{DAMPR\_z2}}$ | `DAMPR_z2` | release of cytoplasmic HMGB1 into the sinusoid | $\mathrm{hmgb1c}_{\mathrm{z2\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z2}}$ |  |
| $v_{\mathrm{DAMPD\_z2}}$ | `DAMPD_z2` | release of the signal by dying cells | $\varnothing \longrightarrow \mathrm{damp}_{\mathrm{vas\_z2}}$ |  |
| $v_{\mathrm{HMGB1R\_z2}}$ | `HMGB1R_z2` | translocation of nuclear HMGB1 | $\mathrm{hmgb1}_{\mathrm{z2\_cell}} \longrightarrow \mathrm{hmgb1c}_{\mathrm{z2\_cell}}$ | $\mathrm{ros}_{\mathrm{z2\_cell}}$ |
| $v_{\mathrm{HMGB1D\_z2}}$ | `HMGB1D_z2` | release of the nuclear HMGB1 of dying cells | $\mathrm{hmgb1}_{\mathrm{z2\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z2}}$ |  |
| $v_{\mathrm{HMGB1CD\_z2}}$ | `HMGB1CD_z2` | release of the cytoplasmic HMGB1 of dying cells | $\mathrm{hmgb1c}_{\mathrm{z2\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z2}}$ |  |
| $v_{\mathrm{BUF\_z3}}$ | `BUF_z3` | bicarbonate buffer (ext) | $h_{\mathrm{vas\_z3}} + \mathrm{hco3}_{\mathrm{vas\_z3}} \rightleftharpoons \mathrm{co2}_{\mathrm{vas\_z3}}$ |  |
| $v_{\mathrm{GLCIM\_z3}}$ | `GLCIM_z3` | glucose import | $\mathrm{glc}_{\mathrm{vas\_z3}} \rightleftharpoons \mathrm{glc}_{\mathrm{z3\_cell}}$ |  |
| $v_{\mathrm{O2IM\_z3}}$ | `O2IM_z3` | oxygen import | $\mathrm{o2}_{\mathrm{vas\_z3}} \rightleftharpoons \mathrm{o2}_{\mathrm{z3\_cell}}$ |  |
| $v_{\mathrm{LACEX\_z3}}$ | `LACEX_z3` | lactate export with a proton | $\mathrm{lac}_{\mathrm{z3\_cell}} \rightleftharpoons \mathrm{lac}_{\mathrm{vas\_z3}} + h_{\mathrm{vas\_z3}}$ |  |
| $v_{\mathrm{GLGP\_z3}}$ | `GLGP_z3` | glycogenolysis | $\mathrm{glyc}_{\mathrm{z3\_cell}} \longrightarrow \mathrm{glc}_{\mathrm{z3\_cell}}$ |  |
| $v_{\mathrm{GLC2PYR\_z3}}$ | `GLC2PYR_z3` | glycolysis | $\mathrm{glc}_{\mathrm{z3\_cell}} + 2 \, \mathrm{adp}_{\mathrm{z3\_cell}} + 2 \, \mathrm{nad}_{\mathrm{z3\_cell}} \longrightarrow 2 \, \mathrm{pyr}_{\mathrm{z3\_cell}} + 2 \, \mathrm{atp}_{\mathrm{z3\_cell}} + 2 \, \mathrm{nadh}_{\mathrm{z3\_cell}}$ |  |
| $v_{\mathrm{LDH\_z3}}$ | `LDH_z3` | lactate dehydrogenase | $\mathrm{pyr}_{\mathrm{z3\_cell}} + \mathrm{nadh}_{\mathrm{z3\_cell}} \rightleftharpoons \mathrm{lac}_{\mathrm{z3\_cell}} + \mathrm{nad}_{\mathrm{z3\_cell}}$ |  |
| $v_{\mathrm{ATPU\_z3}}$ | `ATPU_z3` | ATP use | $\mathrm{atp}_{\mathrm{z3\_cell}} \longrightarrow \mathrm{adp}_{\mathrm{z3\_cell}}$ |  |
| $v_{\mathrm{TCA\_z3}}$ | `TCA_z3` | TCA cycle | $\mathrm{pyr}_{\mathrm{z3\_cell}} + 5 \, \mathrm{nad}_{\mathrm{z3\_cell}} \longrightarrow 5 \, \mathrm{nadh}_{\mathrm{z3\_cell}} + 3 \, \mathrm{co2}_{\mathrm{vas\_z3}}$ |  |
| $v_{\mathrm{OXPHOS\_z3}}$ | `OXPHOS_z3` | oxidative phosphorylation | $\mathrm{nadh}_{\mathrm{z3\_cell}} + 0.5 \, \mathrm{o2}_{\mathrm{z3\_cell}} + 3 \, \mathrm{adp}_{\mathrm{z3\_cell}} \longrightarrow \mathrm{nad}_{\mathrm{z3\_cell}} + 3 \, \mathrm{atp}_{\mathrm{z3\_cell}}$ |  |
| $v_{\mathrm{ROSP\_z3}}$ | `ROSP_z3` | ROS production | $\mathrm{nadh}_{\mathrm{z3\_cell}} + \mathrm{o2}_{\mathrm{z3\_cell}} \longrightarrow \mathrm{nad}_{\mathrm{z3\_cell}} + \mathrm{ros}_{\mathrm{z3\_cell}}$ |  |
| $v_{\mathrm{ROSDETOX\_z3}}$ | `ROSDETOX_z3` | ROS detoxification | $\mathrm{ros}_{\mathrm{z3\_cell}} + 2 \, \mathrm{gsh}_{\mathrm{z3\_cell}} \longrightarrow \mathrm{gssg}_{\mathrm{z3\_cell}}$ |  |
| $v_{\mathrm{GR\_z3}}$ | `GR_z3` | glutathione reductase | $\mathrm{gssg}_{\mathrm{z3\_cell}} + \mathrm{nadph}_{\mathrm{z3\_cell}} \longrightarrow 2 \, \mathrm{gsh}_{\mathrm{z3\_cell}} + \mathrm{nadp}_{\mathrm{z3\_cell}}$ |  |
| $v_{\mathrm{PPP\_z3}}$ | `PPP_z3` | pentose phosphate pathway | $\mathrm{glc}_{\mathrm{z3\_cell}} + 12 \, \mathrm{nadp}_{\mathrm{z3\_cell}} \longrightarrow 12 \, \mathrm{nadph}_{\mathrm{z3\_cell}} + 6 \, \mathrm{co2}_{\mathrm{vas\_z3}}$ |  |
| $v_{\mathrm{ALTD\_z3}}$ | `ALTD_z3` | ALT of dying cells | $\mathrm{alt}_{\mathrm{z3\_cell}} \longrightarrow \mathrm{alt}_{\mathrm{z3\_dead}}$ |  |
| $v_{\mathrm{ALTR\_z3}}$ | `ALTR_z3` | ALT release of necrotic cells | $\mathrm{alt}_{\mathrm{z3\_dead}} \longrightarrow \mathrm{alt}_{\mathrm{vas\_z3}}$ |  |
| $v_{\mathrm{ASTD\_z3}}$ | `ASTD_z3` | AST of dying cells | $\mathrm{ast}_{\mathrm{z3\_cell}} \longrightarrow \mathrm{ast}_{\mathrm{z3\_dead}}$ |  |
| $v_{\mathrm{ASTR\_z3}}$ | `ASTR_z3` | AST release of necrotic cells | $\mathrm{ast}_{\mathrm{z3\_dead}} \longrightarrow \mathrm{ast}_{\mathrm{vas\_z3}}$ |  |
| $v_{\mathrm{LDHD\_z3}}$ | `LDHD_z3` | LDH of dying cells | $\mathrm{ldh}_{\mathrm{z3\_cell}} \longrightarrow \mathrm{ldh}_{\mathrm{z3\_dead}}$ |  |
| $v_{\mathrm{LDHR\_z3}}$ | `LDHR_z3` | LDH release of necrotic cells | $\mathrm{ldh}_{\mathrm{z3\_dead}} \longrightarrow \mathrm{ldh}_{\mathrm{vas\_z3}}$ |  |
| $v_{\mathrm{KD\_z3}}$ | `KD_z3` | potassium of dying cells | $k_{\mathrm{z3\_cell}} \longrightarrow k_{\mathrm{z3\_dead}}$ |  |
| $v_{\mathrm{KR\_z3}}$ | `KR_z3` | potassium release of necrotic cells | $k_{\mathrm{z3\_dead}} \longrightarrow k_{\mathrm{vas\_z3}}$ |  |
| $v_{\mathrm{NTCP\_z3}}$ | `NTCP_z3` | uptake of bile acids into the cells | $\mathrm{tca}_{\mathrm{vas\_z3}} \longrightarrow \mathrm{bsc}_{\mathrm{z3\_cell}}$ |  |
| $v_{\mathrm{BSEP\_z3}}$ | `BSEP_z3` | secretion of bile salts into the bile | $\mathrm{bsc}_{\mathrm{z3\_cell}} \longrightarrow \varnothing$ | $\mathrm{atp}_{\mathrm{z3\_cell}}$ |
| $v_{\mathrm{REP\_z3}}$ | `REP_z3` | ATP use of the restoration | $\mathrm{atp}_{\mathrm{z3\_cell}} \longrightarrow \mathrm{adp}_{\mathrm{z3\_cell}}$ |  |
| $v_{\mathrm{SDH\_z3}}$ | `SDH_z3` | oxidation of the succinate of the ischemia | $\mathrm{suc}_{\mathrm{z3\_cell}} + 0.5 \, \mathrm{o2}_{\mathrm{z3\_cell}} \longrightarrow \varnothing$ |  |
| $v_{\mathrm{RET\_z3}}$ | `RET_z3` | ROS of the reverse electron transport | $\varnothing \longrightarrow \mathrm{ros}_{\mathrm{z3\_cell}}$ | $\mathrm{suc}_{\mathrm{z3\_cell}}, \mathrm{o2}_{\mathrm{z3\_cell}}$ |
| $v_{\mathrm{FAO\_z3}}$ | `FAO_z3` | beta-oxidation and ketogenesis of fatty acids | $\mathrm{fa}_{\mathrm{z3\_cell}} + 14 \, \mathrm{nad}_{\mathrm{z3\_cell}} \longrightarrow 14 \, \mathrm{nadh}_{\mathrm{z3\_cell}} + 4 \, h_{\mathrm{vas\_z3}}$ |  |
| $v_{\mathrm{DAMPR\_z3}}$ | `DAMPR_z3` | release of cytoplasmic HMGB1 into the sinusoid | $\mathrm{hmgb1c}_{\mathrm{z3\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z3}}$ |  |
| $v_{\mathrm{DAMPD\_z3}}$ | `DAMPD_z3` | release of the signal by dying cells | $\varnothing \longrightarrow \mathrm{damp}_{\mathrm{vas\_z3}}$ |  |
| $v_{\mathrm{HMGB1R\_z3}}$ | `HMGB1R_z3` | translocation of nuclear HMGB1 | $\mathrm{hmgb1}_{\mathrm{z3\_cell}} \longrightarrow \mathrm{hmgb1c}_{\mathrm{z3\_cell}}$ | $\mathrm{ros}_{\mathrm{z3\_cell}}$ |
| $v_{\mathrm{HMGB1D\_z3}}$ | `HMGB1D_z3` | release of the nuclear HMGB1 of dying cells | $\mathrm{hmgb1}_{\mathrm{z3\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z3}}$ |  |
| $v_{\mathrm{HMGB1CD\_z3}}$ | `HMGB1CD_z3` | release of the cytoplasmic HMGB1 of dying cells | $\mathrm{hmgb1c}_{\mathrm{z3\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z3}}$ |  |
| $v_{\mathrm{BUF\_z4}}$ | `BUF_z4` | bicarbonate buffer (ext) | $h_{\mathrm{vas\_z4}} + \mathrm{hco3}_{\mathrm{vas\_z4}} \rightleftharpoons \mathrm{co2}_{\mathrm{vas\_z4}}$ |  |
| $v_{\mathrm{GLCIM\_z4}}$ | `GLCIM_z4` | glucose import | $\mathrm{glc}_{\mathrm{vas\_z4}} \rightleftharpoons \mathrm{glc}_{\mathrm{z4\_cell}}$ |  |
| $v_{\mathrm{O2IM\_z4}}$ | `O2IM_z4` | oxygen import | $\mathrm{o2}_{\mathrm{vas\_z4}} \rightleftharpoons \mathrm{o2}_{\mathrm{z4\_cell}}$ |  |
| $v_{\mathrm{LACEX\_z4}}$ | `LACEX_z4` | lactate export with a proton | $\mathrm{lac}_{\mathrm{z4\_cell}} \rightleftharpoons \mathrm{lac}_{\mathrm{vas\_z4}} + h_{\mathrm{vas\_z4}}$ |  |
| $v_{\mathrm{GLGP\_z4}}$ | `GLGP_z4` | glycogenolysis | $\mathrm{glyc}_{\mathrm{z4\_cell}} \longrightarrow \mathrm{glc}_{\mathrm{z4\_cell}}$ |  |
| $v_{\mathrm{GLC2PYR\_z4}}$ | `GLC2PYR_z4` | glycolysis | $\mathrm{glc}_{\mathrm{z4\_cell}} + 2 \, \mathrm{adp}_{\mathrm{z4\_cell}} + 2 \, \mathrm{nad}_{\mathrm{z4\_cell}} \longrightarrow 2 \, \mathrm{pyr}_{\mathrm{z4\_cell}} + 2 \, \mathrm{atp}_{\mathrm{z4\_cell}} + 2 \, \mathrm{nadh}_{\mathrm{z4\_cell}}$ |  |
| $v_{\mathrm{LDH\_z4}}$ | `LDH_z4` | lactate dehydrogenase | $\mathrm{pyr}_{\mathrm{z4\_cell}} + \mathrm{nadh}_{\mathrm{z4\_cell}} \rightleftharpoons \mathrm{lac}_{\mathrm{z4\_cell}} + \mathrm{nad}_{\mathrm{z4\_cell}}$ |  |
| $v_{\mathrm{ATPU\_z4}}$ | `ATPU_z4` | ATP use | $\mathrm{atp}_{\mathrm{z4\_cell}} \longrightarrow \mathrm{adp}_{\mathrm{z4\_cell}}$ |  |
| $v_{\mathrm{TCA\_z4}}$ | `TCA_z4` | TCA cycle | $\mathrm{pyr}_{\mathrm{z4\_cell}} + 5 \, \mathrm{nad}_{\mathrm{z4\_cell}} \longrightarrow 5 \, \mathrm{nadh}_{\mathrm{z4\_cell}} + 3 \, \mathrm{co2}_{\mathrm{vas\_z4}}$ |  |
| $v_{\mathrm{OXPHOS\_z4}}$ | `OXPHOS_z4` | oxidative phosphorylation | $\mathrm{nadh}_{\mathrm{z4\_cell}} + 0.5 \, \mathrm{o2}_{\mathrm{z4\_cell}} + 3 \, \mathrm{adp}_{\mathrm{z4\_cell}} \longrightarrow \mathrm{nad}_{\mathrm{z4\_cell}} + 3 \, \mathrm{atp}_{\mathrm{z4\_cell}}$ |  |
| $v_{\mathrm{ROSP\_z4}}$ | `ROSP_z4` | ROS production | $\mathrm{nadh}_{\mathrm{z4\_cell}} + \mathrm{o2}_{\mathrm{z4\_cell}} \longrightarrow \mathrm{nad}_{\mathrm{z4\_cell}} + \mathrm{ros}_{\mathrm{z4\_cell}}$ |  |
| $v_{\mathrm{ROSDETOX\_z4}}$ | `ROSDETOX_z4` | ROS detoxification | $\mathrm{ros}_{\mathrm{z4\_cell}} + 2 \, \mathrm{gsh}_{\mathrm{z4\_cell}} \longrightarrow \mathrm{gssg}_{\mathrm{z4\_cell}}$ |  |
| $v_{\mathrm{GR\_z4}}$ | `GR_z4` | glutathione reductase | $\mathrm{gssg}_{\mathrm{z4\_cell}} + \mathrm{nadph}_{\mathrm{z4\_cell}} \longrightarrow 2 \, \mathrm{gsh}_{\mathrm{z4\_cell}} + \mathrm{nadp}_{\mathrm{z4\_cell}}$ |  |
| $v_{\mathrm{PPP\_z4}}$ | `PPP_z4` | pentose phosphate pathway | $\mathrm{glc}_{\mathrm{z4\_cell}} + 12 \, \mathrm{nadp}_{\mathrm{z4\_cell}} \longrightarrow 12 \, \mathrm{nadph}_{\mathrm{z4\_cell}} + 6 \, \mathrm{co2}_{\mathrm{vas\_z4}}$ |  |
| $v_{\mathrm{ALTD\_z4}}$ | `ALTD_z4` | ALT of dying cells | $\mathrm{alt}_{\mathrm{z4\_cell}} \longrightarrow \mathrm{alt}_{\mathrm{z4\_dead}}$ |  |
| $v_{\mathrm{ALTR\_z4}}$ | `ALTR_z4` | ALT release of necrotic cells | $\mathrm{alt}_{\mathrm{z4\_dead}} \longrightarrow \mathrm{alt}_{\mathrm{vas\_z4}}$ |  |
| $v_{\mathrm{ASTD\_z4}}$ | `ASTD_z4` | AST of dying cells | $\mathrm{ast}_{\mathrm{z4\_cell}} \longrightarrow \mathrm{ast}_{\mathrm{z4\_dead}}$ |  |
| $v_{\mathrm{ASTR\_z4}}$ | `ASTR_z4` | AST release of necrotic cells | $\mathrm{ast}_{\mathrm{z4\_dead}} \longrightarrow \mathrm{ast}_{\mathrm{vas\_z4}}$ |  |
| $v_{\mathrm{LDHD\_z4}}$ | `LDHD_z4` | LDH of dying cells | $\mathrm{ldh}_{\mathrm{z4\_cell}} \longrightarrow \mathrm{ldh}_{\mathrm{z4\_dead}}$ |  |
| $v_{\mathrm{LDHR\_z4}}$ | `LDHR_z4` | LDH release of necrotic cells | $\mathrm{ldh}_{\mathrm{z4\_dead}} \longrightarrow \mathrm{ldh}_{\mathrm{vas\_z4}}$ |  |
| $v_{\mathrm{KD\_z4}}$ | `KD_z4` | potassium of dying cells | $k_{\mathrm{z4\_cell}} \longrightarrow k_{\mathrm{z4\_dead}}$ |  |
| $v_{\mathrm{KR\_z4}}$ | `KR_z4` | potassium release of necrotic cells | $k_{\mathrm{z4\_dead}} \longrightarrow k_{\mathrm{vas\_z4}}$ |  |
| $v_{\mathrm{NTCP\_z4}}$ | `NTCP_z4` | uptake of bile acids into the cells | $\mathrm{tca}_{\mathrm{vas\_z4}} \longrightarrow \mathrm{bsc}_{\mathrm{z4\_cell}}$ |  |
| $v_{\mathrm{BSEP\_z4}}$ | `BSEP_z4` | secretion of bile salts into the bile | $\mathrm{bsc}_{\mathrm{z4\_cell}} \longrightarrow \varnothing$ | $\mathrm{atp}_{\mathrm{z4\_cell}}$ |
| $v_{\mathrm{REP\_z4}}$ | `REP_z4` | ATP use of the restoration | $\mathrm{atp}_{\mathrm{z4\_cell}} \longrightarrow \mathrm{adp}_{\mathrm{z4\_cell}}$ |  |
| $v_{\mathrm{SDH\_z4}}$ | `SDH_z4` | oxidation of the succinate of the ischemia | $\mathrm{suc}_{\mathrm{z4\_cell}} + 0.5 \, \mathrm{o2}_{\mathrm{z4\_cell}} \longrightarrow \varnothing$ |  |
| $v_{\mathrm{RET\_z4}}$ | `RET_z4` | ROS of the reverse electron transport | $\varnothing \longrightarrow \mathrm{ros}_{\mathrm{z4\_cell}}$ | $\mathrm{suc}_{\mathrm{z4\_cell}}, \mathrm{o2}_{\mathrm{z4\_cell}}$ |
| $v_{\mathrm{FAO\_z4}}$ | `FAO_z4` | beta-oxidation and ketogenesis of fatty acids | $\mathrm{fa}_{\mathrm{z4\_cell}} + 14 \, \mathrm{nad}_{\mathrm{z4\_cell}} \longrightarrow 14 \, \mathrm{nadh}_{\mathrm{z4\_cell}} + 4 \, h_{\mathrm{vas\_z4}}$ |  |
| $v_{\mathrm{DAMPR\_z4}}$ | `DAMPR_z4` | release of cytoplasmic HMGB1 into the sinusoid | $\mathrm{hmgb1c}_{\mathrm{z4\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z4}}$ |  |
| $v_{\mathrm{DAMPD\_z4}}$ | `DAMPD_z4` | release of the signal by dying cells | $\varnothing \longrightarrow \mathrm{damp}_{\mathrm{vas\_z4}}$ |  |
| $v_{\mathrm{HMGB1R\_z4}}$ | `HMGB1R_z4` | translocation of nuclear HMGB1 | $\mathrm{hmgb1}_{\mathrm{z4\_cell}} \longrightarrow \mathrm{hmgb1c}_{\mathrm{z4\_cell}}$ | $\mathrm{ros}_{\mathrm{z4\_cell}}$ |
| $v_{\mathrm{HMGB1D\_z4}}$ | `HMGB1D_z4` | release of the nuclear HMGB1 of dying cells | $\mathrm{hmgb1}_{\mathrm{z4\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z4}}$ |  |
| $v_{\mathrm{HMGB1CD\_z4}}$ | `HMGB1CD_z4` | release of the cytoplasmic HMGB1 of dying cells | $\mathrm{hmgb1c}_{\mathrm{z4\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z4}}$ |  |
| $v_{\mathrm{BUF\_z5}}$ | `BUF_z5` | bicarbonate buffer (ext) | $h_{\mathrm{vas\_z5}} + \mathrm{hco3}_{\mathrm{vas\_z5}} \rightleftharpoons \mathrm{co2}_{\mathrm{vas\_z5}}$ |  |
| $v_{\mathrm{GLCIM\_z5}}$ | `GLCIM_z5` | glucose import | $\mathrm{glc}_{\mathrm{vas\_z5}} \rightleftharpoons \mathrm{glc}_{\mathrm{z5\_cell}}$ |  |
| $v_{\mathrm{O2IM\_z5}}$ | `O2IM_z5` | oxygen import | $\mathrm{o2}_{\mathrm{vas\_z5}} \rightleftharpoons \mathrm{o2}_{\mathrm{z5\_cell}}$ |  |
| $v_{\mathrm{LACEX\_z5}}$ | `LACEX_z5` | lactate export with a proton | $\mathrm{lac}_{\mathrm{z5\_cell}} \rightleftharpoons \mathrm{lac}_{\mathrm{vas\_z5}} + h_{\mathrm{vas\_z5}}$ |  |
| $v_{\mathrm{GLGP\_z5}}$ | `GLGP_z5` | glycogenolysis | $\mathrm{glyc}_{\mathrm{z5\_cell}} \longrightarrow \mathrm{glc}_{\mathrm{z5\_cell}}$ |  |
| $v_{\mathrm{GLC2PYR\_z5}}$ | `GLC2PYR_z5` | glycolysis | $\mathrm{glc}_{\mathrm{z5\_cell}} + 2 \, \mathrm{adp}_{\mathrm{z5\_cell}} + 2 \, \mathrm{nad}_{\mathrm{z5\_cell}} \longrightarrow 2 \, \mathrm{pyr}_{\mathrm{z5\_cell}} + 2 \, \mathrm{atp}_{\mathrm{z5\_cell}} + 2 \, \mathrm{nadh}_{\mathrm{z5\_cell}}$ |  |
| $v_{\mathrm{LDH\_z5}}$ | `LDH_z5` | lactate dehydrogenase | $\mathrm{pyr}_{\mathrm{z5\_cell}} + \mathrm{nadh}_{\mathrm{z5\_cell}} \rightleftharpoons \mathrm{lac}_{\mathrm{z5\_cell}} + \mathrm{nad}_{\mathrm{z5\_cell}}$ |  |
| $v_{\mathrm{ATPU\_z5}}$ | `ATPU_z5` | ATP use | $\mathrm{atp}_{\mathrm{z5\_cell}} \longrightarrow \mathrm{adp}_{\mathrm{z5\_cell}}$ |  |
| $v_{\mathrm{TCA\_z5}}$ | `TCA_z5` | TCA cycle | $\mathrm{pyr}_{\mathrm{z5\_cell}} + 5 \, \mathrm{nad}_{\mathrm{z5\_cell}} \longrightarrow 5 \, \mathrm{nadh}_{\mathrm{z5\_cell}} + 3 \, \mathrm{co2}_{\mathrm{vas\_z5}}$ |  |
| $v_{\mathrm{OXPHOS\_z5}}$ | `OXPHOS_z5` | oxidative phosphorylation | $\mathrm{nadh}_{\mathrm{z5\_cell}} + 0.5 \, \mathrm{o2}_{\mathrm{z5\_cell}} + 3 \, \mathrm{adp}_{\mathrm{z5\_cell}} \longrightarrow \mathrm{nad}_{\mathrm{z5\_cell}} + 3 \, \mathrm{atp}_{\mathrm{z5\_cell}}$ |  |
| $v_{\mathrm{ROSP\_z5}}$ | `ROSP_z5` | ROS production | $\mathrm{nadh}_{\mathrm{z5\_cell}} + \mathrm{o2}_{\mathrm{z5\_cell}} \longrightarrow \mathrm{nad}_{\mathrm{z5\_cell}} + \mathrm{ros}_{\mathrm{z5\_cell}}$ |  |
| $v_{\mathrm{ROSDETOX\_z5}}$ | `ROSDETOX_z5` | ROS detoxification | $\mathrm{ros}_{\mathrm{z5\_cell}} + 2 \, \mathrm{gsh}_{\mathrm{z5\_cell}} \longrightarrow \mathrm{gssg}_{\mathrm{z5\_cell}}$ |  |
| $v_{\mathrm{GR\_z5}}$ | `GR_z5` | glutathione reductase | $\mathrm{gssg}_{\mathrm{z5\_cell}} + \mathrm{nadph}_{\mathrm{z5\_cell}} \longrightarrow 2 \, \mathrm{gsh}_{\mathrm{z5\_cell}} + \mathrm{nadp}_{\mathrm{z5\_cell}}$ |  |
| $v_{\mathrm{PPP\_z5}}$ | `PPP_z5` | pentose phosphate pathway | $\mathrm{glc}_{\mathrm{z5\_cell}} + 12 \, \mathrm{nadp}_{\mathrm{z5\_cell}} \longrightarrow 12 \, \mathrm{nadph}_{\mathrm{z5\_cell}} + 6 \, \mathrm{co2}_{\mathrm{vas\_z5}}$ |  |
| $v_{\mathrm{ALTD\_z5}}$ | `ALTD_z5` | ALT of dying cells | $\mathrm{alt}_{\mathrm{z5\_cell}} \longrightarrow \mathrm{alt}_{\mathrm{z5\_dead}}$ |  |
| $v_{\mathrm{ALTR\_z5}}$ | `ALTR_z5` | ALT release of necrotic cells | $\mathrm{alt}_{\mathrm{z5\_dead}} \longrightarrow \mathrm{alt}_{\mathrm{vas\_z5}}$ |  |
| $v_{\mathrm{ASTD\_z5}}$ | `ASTD_z5` | AST of dying cells | $\mathrm{ast}_{\mathrm{z5\_cell}} \longrightarrow \mathrm{ast}_{\mathrm{z5\_dead}}$ |  |
| $v_{\mathrm{ASTR\_z5}}$ | `ASTR_z5` | AST release of necrotic cells | $\mathrm{ast}_{\mathrm{z5\_dead}} \longrightarrow \mathrm{ast}_{\mathrm{vas\_z5}}$ |  |
| $v_{\mathrm{LDHD\_z5}}$ | `LDHD_z5` | LDH of dying cells | $\mathrm{ldh}_{\mathrm{z5\_cell}} \longrightarrow \mathrm{ldh}_{\mathrm{z5\_dead}}$ |  |
| $v_{\mathrm{LDHR\_z5}}$ | `LDHR_z5` | LDH release of necrotic cells | $\mathrm{ldh}_{\mathrm{z5\_dead}} \longrightarrow \mathrm{ldh}_{\mathrm{vas\_z5}}$ |  |
| $v_{\mathrm{KD\_z5}}$ | `KD_z5` | potassium of dying cells | $k_{\mathrm{z5\_cell}} \longrightarrow k_{\mathrm{z5\_dead}}$ |  |
| $v_{\mathrm{KR\_z5}}$ | `KR_z5` | potassium release of necrotic cells | $k_{\mathrm{z5\_dead}} \longrightarrow k_{\mathrm{vas\_z5}}$ |  |
| $v_{\mathrm{NTCP\_z5}}$ | `NTCP_z5` | uptake of bile acids into the cells | $\mathrm{tca}_{\mathrm{vas\_z5}} \longrightarrow \mathrm{bsc}_{\mathrm{z5\_cell}}$ |  |
| $v_{\mathrm{BSEP\_z5}}$ | `BSEP_z5` | secretion of bile salts into the bile | $\mathrm{bsc}_{\mathrm{z5\_cell}} \longrightarrow \varnothing$ | $\mathrm{atp}_{\mathrm{z5\_cell}}$ |
| $v_{\mathrm{REP\_z5}}$ | `REP_z5` | ATP use of the restoration | $\mathrm{atp}_{\mathrm{z5\_cell}} \longrightarrow \mathrm{adp}_{\mathrm{z5\_cell}}$ |  |
| $v_{\mathrm{SDH\_z5}}$ | `SDH_z5` | oxidation of the succinate of the ischemia | $\mathrm{suc}_{\mathrm{z5\_cell}} + 0.5 \, \mathrm{o2}_{\mathrm{z5\_cell}} \longrightarrow \varnothing$ |  |
| $v_{\mathrm{RET\_z5}}$ | `RET_z5` | ROS of the reverse electron transport | $\varnothing \longrightarrow \mathrm{ros}_{\mathrm{z5\_cell}}$ | $\mathrm{suc}_{\mathrm{z5\_cell}}, \mathrm{o2}_{\mathrm{z5\_cell}}$ |
| $v_{\mathrm{FAO\_z5}}$ | `FAO_z5` | beta-oxidation and ketogenesis of fatty acids | $\mathrm{fa}_{\mathrm{z5\_cell}} + 14 \, \mathrm{nad}_{\mathrm{z5\_cell}} \longrightarrow 14 \, \mathrm{nadh}_{\mathrm{z5\_cell}} + 4 \, h_{\mathrm{vas\_z5}}$ |  |
| $v_{\mathrm{DAMPR\_z5}}$ | `DAMPR_z5` | release of cytoplasmic HMGB1 into the sinusoid | $\mathrm{hmgb1c}_{\mathrm{z5\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z5}}$ |  |
| $v_{\mathrm{DAMPD\_z5}}$ | `DAMPD_z5` | release of the signal by dying cells | $\varnothing \longrightarrow \mathrm{damp}_{\mathrm{vas\_z5}}$ |  |
| $v_{\mathrm{HMGB1R\_z5}}$ | `HMGB1R_z5` | translocation of nuclear HMGB1 | $\mathrm{hmgb1}_{\mathrm{z5\_cell}} \longrightarrow \mathrm{hmgb1c}_{\mathrm{z5\_cell}}$ | $\mathrm{ros}_{\mathrm{z5\_cell}}$ |
| $v_{\mathrm{HMGB1D\_z5}}$ | `HMGB1D_z5` | release of the nuclear HMGB1 of dying cells | $\mathrm{hmgb1}_{\mathrm{z5\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z5}}$ |  |
| $v_{\mathrm{HMGB1CD\_z5}}$ | `HMGB1CD_z5` | release of the cytoplasmic HMGB1 of dying cells | $\mathrm{hmgb1c}_{\mathrm{z5\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z5}}$ |  |
| $v_{\mathrm{BUF\_z6}}$ | `BUF_z6` | bicarbonate buffer (ext) | $h_{\mathrm{vas\_z6}} + \mathrm{hco3}_{\mathrm{vas\_z6}} \rightleftharpoons \mathrm{co2}_{\mathrm{vas\_z6}}$ |  |
| $v_{\mathrm{GLCIM\_z6}}$ | `GLCIM_z6` | glucose import | $\mathrm{glc}_{\mathrm{vas\_z6}} \rightleftharpoons \mathrm{glc}_{\mathrm{z6\_cell}}$ |  |
| $v_{\mathrm{O2IM\_z6}}$ | `O2IM_z6` | oxygen import | $\mathrm{o2}_{\mathrm{vas\_z6}} \rightleftharpoons \mathrm{o2}_{\mathrm{z6\_cell}}$ |  |
| $v_{\mathrm{LACEX\_z6}}$ | `LACEX_z6` | lactate export with a proton | $\mathrm{lac}_{\mathrm{z6\_cell}} \rightleftharpoons \mathrm{lac}_{\mathrm{vas\_z6}} + h_{\mathrm{vas\_z6}}$ |  |
| $v_{\mathrm{GLGP\_z6}}$ | `GLGP_z6` | glycogenolysis | $\mathrm{glyc}_{\mathrm{z6\_cell}} \longrightarrow \mathrm{glc}_{\mathrm{z6\_cell}}$ |  |
| $v_{\mathrm{GLC2PYR\_z6}}$ | `GLC2PYR_z6` | glycolysis | $\mathrm{glc}_{\mathrm{z6\_cell}} + 2 \, \mathrm{adp}_{\mathrm{z6\_cell}} + 2 \, \mathrm{nad}_{\mathrm{z6\_cell}} \longrightarrow 2 \, \mathrm{pyr}_{\mathrm{z6\_cell}} + 2 \, \mathrm{atp}_{\mathrm{z6\_cell}} + 2 \, \mathrm{nadh}_{\mathrm{z6\_cell}}$ |  |
| $v_{\mathrm{LDH\_z6}}$ | `LDH_z6` | lactate dehydrogenase | $\mathrm{pyr}_{\mathrm{z6\_cell}} + \mathrm{nadh}_{\mathrm{z6\_cell}} \rightleftharpoons \mathrm{lac}_{\mathrm{z6\_cell}} + \mathrm{nad}_{\mathrm{z6\_cell}}$ |  |
| $v_{\mathrm{ATPU\_z6}}$ | `ATPU_z6` | ATP use | $\mathrm{atp}_{\mathrm{z6\_cell}} \longrightarrow \mathrm{adp}_{\mathrm{z6\_cell}}$ |  |
| $v_{\mathrm{TCA\_z6}}$ | `TCA_z6` | TCA cycle | $\mathrm{pyr}_{\mathrm{z6\_cell}} + 5 \, \mathrm{nad}_{\mathrm{z6\_cell}} \longrightarrow 5 \, \mathrm{nadh}_{\mathrm{z6\_cell}} + 3 \, \mathrm{co2}_{\mathrm{vas\_z6}}$ |  |
| $v_{\mathrm{OXPHOS\_z6}}$ | `OXPHOS_z6` | oxidative phosphorylation | $\mathrm{nadh}_{\mathrm{z6\_cell}} + 0.5 \, \mathrm{o2}_{\mathrm{z6\_cell}} + 3 \, \mathrm{adp}_{\mathrm{z6\_cell}} \longrightarrow \mathrm{nad}_{\mathrm{z6\_cell}} + 3 \, \mathrm{atp}_{\mathrm{z6\_cell}}$ |  |
| $v_{\mathrm{ROSP\_z6}}$ | `ROSP_z6` | ROS production | $\mathrm{nadh}_{\mathrm{z6\_cell}} + \mathrm{o2}_{\mathrm{z6\_cell}} \longrightarrow \mathrm{nad}_{\mathrm{z6\_cell}} + \mathrm{ros}_{\mathrm{z6\_cell}}$ |  |
| $v_{\mathrm{ROSDETOX\_z6}}$ | `ROSDETOX_z6` | ROS detoxification | $\mathrm{ros}_{\mathrm{z6\_cell}} + 2 \, \mathrm{gsh}_{\mathrm{z6\_cell}} \longrightarrow \mathrm{gssg}_{\mathrm{z6\_cell}}$ |  |
| $v_{\mathrm{GR\_z6}}$ | `GR_z6` | glutathione reductase | $\mathrm{gssg}_{\mathrm{z6\_cell}} + \mathrm{nadph}_{\mathrm{z6\_cell}} \longrightarrow 2 \, \mathrm{gsh}_{\mathrm{z6\_cell}} + \mathrm{nadp}_{\mathrm{z6\_cell}}$ |  |
| $v_{\mathrm{PPP\_z6}}$ | `PPP_z6` | pentose phosphate pathway | $\mathrm{glc}_{\mathrm{z6\_cell}} + 12 \, \mathrm{nadp}_{\mathrm{z6\_cell}} \longrightarrow 12 \, \mathrm{nadph}_{\mathrm{z6\_cell}} + 6 \, \mathrm{co2}_{\mathrm{vas\_z6}}$ |  |
| $v_{\mathrm{ALTD\_z6}}$ | `ALTD_z6` | ALT of dying cells | $\mathrm{alt}_{\mathrm{z6\_cell}} \longrightarrow \mathrm{alt}_{\mathrm{z6\_dead}}$ |  |
| $v_{\mathrm{ALTR\_z6}}$ | `ALTR_z6` | ALT release of necrotic cells | $\mathrm{alt}_{\mathrm{z6\_dead}} \longrightarrow \mathrm{alt}_{\mathrm{vas\_z6}}$ |  |
| $v_{\mathrm{ASTD\_z6}}$ | `ASTD_z6` | AST of dying cells | $\mathrm{ast}_{\mathrm{z6\_cell}} \longrightarrow \mathrm{ast}_{\mathrm{z6\_dead}}$ |  |
| $v_{\mathrm{ASTR\_z6}}$ | `ASTR_z6` | AST release of necrotic cells | $\mathrm{ast}_{\mathrm{z6\_dead}} \longrightarrow \mathrm{ast}_{\mathrm{vas\_z6}}$ |  |
| $v_{\mathrm{LDHD\_z6}}$ | `LDHD_z6` | LDH of dying cells | $\mathrm{ldh}_{\mathrm{z6\_cell}} \longrightarrow \mathrm{ldh}_{\mathrm{z6\_dead}}$ |  |
| $v_{\mathrm{LDHR\_z6}}$ | `LDHR_z6` | LDH release of necrotic cells | $\mathrm{ldh}_{\mathrm{z6\_dead}} \longrightarrow \mathrm{ldh}_{\mathrm{vas\_z6}}$ |  |
| $v_{\mathrm{KD\_z6}}$ | `KD_z6` | potassium of dying cells | $k_{\mathrm{z6\_cell}} \longrightarrow k_{\mathrm{z6\_dead}}$ |  |
| $v_{\mathrm{KR\_z6}}$ | `KR_z6` | potassium release of necrotic cells | $k_{\mathrm{z6\_dead}} \longrightarrow k_{\mathrm{vas\_z6}}$ |  |
| $v_{\mathrm{NTCP\_z6}}$ | `NTCP_z6` | uptake of bile acids into the cells | $\mathrm{tca}_{\mathrm{vas\_z6}} \longrightarrow \mathrm{bsc}_{\mathrm{z6\_cell}}$ |  |
| $v_{\mathrm{BSEP\_z6}}$ | `BSEP_z6` | secretion of bile salts into the bile | $\mathrm{bsc}_{\mathrm{z6\_cell}} \longrightarrow \varnothing$ | $\mathrm{atp}_{\mathrm{z6\_cell}}$ |
| $v_{\mathrm{REP\_z6}}$ | `REP_z6` | ATP use of the restoration | $\mathrm{atp}_{\mathrm{z6\_cell}} \longrightarrow \mathrm{adp}_{\mathrm{z6\_cell}}$ |  |
| $v_{\mathrm{SDH\_z6}}$ | `SDH_z6` | oxidation of the succinate of the ischemia | $\mathrm{suc}_{\mathrm{z6\_cell}} + 0.5 \, \mathrm{o2}_{\mathrm{z6\_cell}} \longrightarrow \varnothing$ |  |
| $v_{\mathrm{RET\_z6}}$ | `RET_z6` | ROS of the reverse electron transport | $\varnothing \longrightarrow \mathrm{ros}_{\mathrm{z6\_cell}}$ | $\mathrm{suc}_{\mathrm{z6\_cell}}, \mathrm{o2}_{\mathrm{z6\_cell}}$ |
| $v_{\mathrm{FAO\_z6}}$ | `FAO_z6` | beta-oxidation and ketogenesis of fatty acids | $\mathrm{fa}_{\mathrm{z6\_cell}} + 14 \, \mathrm{nad}_{\mathrm{z6\_cell}} \longrightarrow 14 \, \mathrm{nadh}_{\mathrm{z6\_cell}} + 4 \, h_{\mathrm{vas\_z6}}$ |  |
| $v_{\mathrm{DAMPR\_z6}}$ | `DAMPR_z6` | release of cytoplasmic HMGB1 into the sinusoid | $\mathrm{hmgb1c}_{\mathrm{z6\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z6}}$ |  |
| $v_{\mathrm{DAMPD\_z6}}$ | `DAMPD_z6` | release of the signal by dying cells | $\varnothing \longrightarrow \mathrm{damp}_{\mathrm{vas\_z6}}$ |  |
| $v_{\mathrm{HMGB1R\_z6}}$ | `HMGB1R_z6` | translocation of nuclear HMGB1 | $\mathrm{hmgb1}_{\mathrm{z6\_cell}} \longrightarrow \mathrm{hmgb1c}_{\mathrm{z6\_cell}}$ | $\mathrm{ros}_{\mathrm{z6\_cell}}$ |
| $v_{\mathrm{HMGB1D\_z6}}$ | `HMGB1D_z6` | release of the nuclear HMGB1 of dying cells | $\mathrm{hmgb1}_{\mathrm{z6\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z6}}$ |  |
| $v_{\mathrm{HMGB1CD\_z6}}$ | `HMGB1CD_z6` | release of the cytoplasmic HMGB1 of dying cells | $\mathrm{hmgb1c}_{\mathrm{z6\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z6}}$ |  |
| $v_{\mathrm{BUF\_z7}}$ | `BUF_z7` | bicarbonate buffer (ext) | $h_{\mathrm{vas\_z7}} + \mathrm{hco3}_{\mathrm{vas\_z7}} \rightleftharpoons \mathrm{co2}_{\mathrm{vas\_z7}}$ |  |
| $v_{\mathrm{GLCIM\_z7}}$ | `GLCIM_z7` | glucose import | $\mathrm{glc}_{\mathrm{vas\_z7}} \rightleftharpoons \mathrm{glc}_{\mathrm{z7\_cell}}$ |  |
| $v_{\mathrm{O2IM\_z7}}$ | `O2IM_z7` | oxygen import | $\mathrm{o2}_{\mathrm{vas\_z7}} \rightleftharpoons \mathrm{o2}_{\mathrm{z7\_cell}}$ |  |
| $v_{\mathrm{LACEX\_z7}}$ | `LACEX_z7` | lactate export with a proton | $\mathrm{lac}_{\mathrm{z7\_cell}} \rightleftharpoons \mathrm{lac}_{\mathrm{vas\_z7}} + h_{\mathrm{vas\_z7}}$ |  |
| $v_{\mathrm{GLGP\_z7}}$ | `GLGP_z7` | glycogenolysis | $\mathrm{glyc}_{\mathrm{z7\_cell}} \longrightarrow \mathrm{glc}_{\mathrm{z7\_cell}}$ |  |
| $v_{\mathrm{GLC2PYR\_z7}}$ | `GLC2PYR_z7` | glycolysis | $\mathrm{glc}_{\mathrm{z7\_cell}} + 2 \, \mathrm{adp}_{\mathrm{z7\_cell}} + 2 \, \mathrm{nad}_{\mathrm{z7\_cell}} \longrightarrow 2 \, \mathrm{pyr}_{\mathrm{z7\_cell}} + 2 \, \mathrm{atp}_{\mathrm{z7\_cell}} + 2 \, \mathrm{nadh}_{\mathrm{z7\_cell}}$ |  |
| $v_{\mathrm{LDH\_z7}}$ | `LDH_z7` | lactate dehydrogenase | $\mathrm{pyr}_{\mathrm{z7\_cell}} + \mathrm{nadh}_{\mathrm{z7\_cell}} \rightleftharpoons \mathrm{lac}_{\mathrm{z7\_cell}} + \mathrm{nad}_{\mathrm{z7\_cell}}$ |  |
| $v_{\mathrm{ATPU\_z7}}$ | `ATPU_z7` | ATP use | $\mathrm{atp}_{\mathrm{z7\_cell}} \longrightarrow \mathrm{adp}_{\mathrm{z7\_cell}}$ |  |
| $v_{\mathrm{TCA\_z7}}$ | `TCA_z7` | TCA cycle | $\mathrm{pyr}_{\mathrm{z7\_cell}} + 5 \, \mathrm{nad}_{\mathrm{z7\_cell}} \longrightarrow 5 \, \mathrm{nadh}_{\mathrm{z7\_cell}} + 3 \, \mathrm{co2}_{\mathrm{vas\_z7}}$ |  |
| $v_{\mathrm{OXPHOS\_z7}}$ | `OXPHOS_z7` | oxidative phosphorylation | $\mathrm{nadh}_{\mathrm{z7\_cell}} + 0.5 \, \mathrm{o2}_{\mathrm{z7\_cell}} + 3 \, \mathrm{adp}_{\mathrm{z7\_cell}} \longrightarrow \mathrm{nad}_{\mathrm{z7\_cell}} + 3 \, \mathrm{atp}_{\mathrm{z7\_cell}}$ |  |
| $v_{\mathrm{ROSP\_z7}}$ | `ROSP_z7` | ROS production | $\mathrm{nadh}_{\mathrm{z7\_cell}} + \mathrm{o2}_{\mathrm{z7\_cell}} \longrightarrow \mathrm{nad}_{\mathrm{z7\_cell}} + \mathrm{ros}_{\mathrm{z7\_cell}}$ |  |
| $v_{\mathrm{ROSDETOX\_z7}}$ | `ROSDETOX_z7` | ROS detoxification | $\mathrm{ros}_{\mathrm{z7\_cell}} + 2 \, \mathrm{gsh}_{\mathrm{z7\_cell}} \longrightarrow \mathrm{gssg}_{\mathrm{z7\_cell}}$ |  |
| $v_{\mathrm{GR\_z7}}$ | `GR_z7` | glutathione reductase | $\mathrm{gssg}_{\mathrm{z7\_cell}} + \mathrm{nadph}_{\mathrm{z7\_cell}} \longrightarrow 2 \, \mathrm{gsh}_{\mathrm{z7\_cell}} + \mathrm{nadp}_{\mathrm{z7\_cell}}$ |  |
| $v_{\mathrm{PPP\_z7}}$ | `PPP_z7` | pentose phosphate pathway | $\mathrm{glc}_{\mathrm{z7\_cell}} + 12 \, \mathrm{nadp}_{\mathrm{z7\_cell}} \longrightarrow 12 \, \mathrm{nadph}_{\mathrm{z7\_cell}} + 6 \, \mathrm{co2}_{\mathrm{vas\_z7}}$ |  |
| $v_{\mathrm{ALTD\_z7}}$ | `ALTD_z7` | ALT of dying cells | $\mathrm{alt}_{\mathrm{z7\_cell}} \longrightarrow \mathrm{alt}_{\mathrm{z7\_dead}}$ |  |
| $v_{\mathrm{ALTR\_z7}}$ | `ALTR_z7` | ALT release of necrotic cells | $\mathrm{alt}_{\mathrm{z7\_dead}} \longrightarrow \mathrm{alt}_{\mathrm{vas\_z7}}$ |  |
| $v_{\mathrm{ASTD\_z7}}$ | `ASTD_z7` | AST of dying cells | $\mathrm{ast}_{\mathrm{z7\_cell}} \longrightarrow \mathrm{ast}_{\mathrm{z7\_dead}}$ |  |
| $v_{\mathrm{ASTR\_z7}}$ | `ASTR_z7` | AST release of necrotic cells | $\mathrm{ast}_{\mathrm{z7\_dead}} \longrightarrow \mathrm{ast}_{\mathrm{vas\_z7}}$ |  |
| $v_{\mathrm{LDHD\_z7}}$ | `LDHD_z7` | LDH of dying cells | $\mathrm{ldh}_{\mathrm{z7\_cell}} \longrightarrow \mathrm{ldh}_{\mathrm{z7\_dead}}$ |  |
| $v_{\mathrm{LDHR\_z7}}$ | `LDHR_z7` | LDH release of necrotic cells | $\mathrm{ldh}_{\mathrm{z7\_dead}} \longrightarrow \mathrm{ldh}_{\mathrm{vas\_z7}}$ |  |
| $v_{\mathrm{KD\_z7}}$ | `KD_z7` | potassium of dying cells | $k_{\mathrm{z7\_cell}} \longrightarrow k_{\mathrm{z7\_dead}}$ |  |
| $v_{\mathrm{KR\_z7}}$ | `KR_z7` | potassium release of necrotic cells | $k_{\mathrm{z7\_dead}} \longrightarrow k_{\mathrm{vas\_z7}}$ |  |
| $v_{\mathrm{NTCP\_z7}}$ | `NTCP_z7` | uptake of bile acids into the cells | $\mathrm{tca}_{\mathrm{vas\_z7}} \longrightarrow \mathrm{bsc}_{\mathrm{z7\_cell}}$ |  |
| $v_{\mathrm{BSEP\_z7}}$ | `BSEP_z7` | secretion of bile salts into the bile | $\mathrm{bsc}_{\mathrm{z7\_cell}} \longrightarrow \varnothing$ | $\mathrm{atp}_{\mathrm{z7\_cell}}$ |
| $v_{\mathrm{REP\_z7}}$ | `REP_z7` | ATP use of the restoration | $\mathrm{atp}_{\mathrm{z7\_cell}} \longrightarrow \mathrm{adp}_{\mathrm{z7\_cell}}$ |  |
| $v_{\mathrm{SDH\_z7}}$ | `SDH_z7` | oxidation of the succinate of the ischemia | $\mathrm{suc}_{\mathrm{z7\_cell}} + 0.5 \, \mathrm{o2}_{\mathrm{z7\_cell}} \longrightarrow \varnothing$ |  |
| $v_{\mathrm{RET\_z7}}$ | `RET_z7` | ROS of the reverse electron transport | $\varnothing \longrightarrow \mathrm{ros}_{\mathrm{z7\_cell}}$ | $\mathrm{suc}_{\mathrm{z7\_cell}}, \mathrm{o2}_{\mathrm{z7\_cell}}$ |
| $v_{\mathrm{FAO\_z7}}$ | `FAO_z7` | beta-oxidation and ketogenesis of fatty acids | $\mathrm{fa}_{\mathrm{z7\_cell}} + 14 \, \mathrm{nad}_{\mathrm{z7\_cell}} \longrightarrow 14 \, \mathrm{nadh}_{\mathrm{z7\_cell}} + 4 \, h_{\mathrm{vas\_z7}}$ |  |
| $v_{\mathrm{DAMPR\_z7}}$ | `DAMPR_z7` | release of cytoplasmic HMGB1 into the sinusoid | $\mathrm{hmgb1c}_{\mathrm{z7\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z7}}$ |  |
| $v_{\mathrm{DAMPD\_z7}}$ | `DAMPD_z7` | release of the signal by dying cells | $\varnothing \longrightarrow \mathrm{damp}_{\mathrm{vas\_z7}}$ |  |
| $v_{\mathrm{HMGB1R\_z7}}$ | `HMGB1R_z7` | translocation of nuclear HMGB1 | $\mathrm{hmgb1}_{\mathrm{z7\_cell}} \longrightarrow \mathrm{hmgb1c}_{\mathrm{z7\_cell}}$ | $\mathrm{ros}_{\mathrm{z7\_cell}}$ |
| $v_{\mathrm{HMGB1D\_z7}}$ | `HMGB1D_z7` | release of the nuclear HMGB1 of dying cells | $\mathrm{hmgb1}_{\mathrm{z7\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z7}}$ |  |
| $v_{\mathrm{HMGB1CD\_z7}}$ | `HMGB1CD_z7` | release of the cytoplasmic HMGB1 of dying cells | $\mathrm{hmgb1c}_{\mathrm{z7\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z7}}$ |  |
| $v_{\mathrm{BUF\_z8}}$ | `BUF_z8` | bicarbonate buffer (ext) | $h_{\mathrm{vas\_z8}} + \mathrm{hco3}_{\mathrm{vas\_z8}} \rightleftharpoons \mathrm{co2}_{\mathrm{vas\_z8}}$ |  |
| $v_{\mathrm{GLCIM\_z8}}$ | `GLCIM_z8` | glucose import | $\mathrm{glc}_{\mathrm{vas\_z8}} \rightleftharpoons \mathrm{glc}_{\mathrm{z8\_cell}}$ |  |
| $v_{\mathrm{O2IM\_z8}}$ | `O2IM_z8` | oxygen import | $\mathrm{o2}_{\mathrm{vas\_z8}} \rightleftharpoons \mathrm{o2}_{\mathrm{z8\_cell}}$ |  |
| $v_{\mathrm{LACEX\_z8}}$ | `LACEX_z8` | lactate export with a proton | $\mathrm{lac}_{\mathrm{z8\_cell}} \rightleftharpoons \mathrm{lac}_{\mathrm{vas\_z8}} + h_{\mathrm{vas\_z8}}$ |  |
| $v_{\mathrm{GLGP\_z8}}$ | `GLGP_z8` | glycogenolysis | $\mathrm{glyc}_{\mathrm{z8\_cell}} \longrightarrow \mathrm{glc}_{\mathrm{z8\_cell}}$ |  |
| $v_{\mathrm{GLC2PYR\_z8}}$ | `GLC2PYR_z8` | glycolysis | $\mathrm{glc}_{\mathrm{z8\_cell}} + 2 \, \mathrm{adp}_{\mathrm{z8\_cell}} + 2 \, \mathrm{nad}_{\mathrm{z8\_cell}} \longrightarrow 2 \, \mathrm{pyr}_{\mathrm{z8\_cell}} + 2 \, \mathrm{atp}_{\mathrm{z8\_cell}} + 2 \, \mathrm{nadh}_{\mathrm{z8\_cell}}$ |  |
| $v_{\mathrm{LDH\_z8}}$ | `LDH_z8` | lactate dehydrogenase | $\mathrm{pyr}_{\mathrm{z8\_cell}} + \mathrm{nadh}_{\mathrm{z8\_cell}} \rightleftharpoons \mathrm{lac}_{\mathrm{z8\_cell}} + \mathrm{nad}_{\mathrm{z8\_cell}}$ |  |
| $v_{\mathrm{ATPU\_z8}}$ | `ATPU_z8` | ATP use | $\mathrm{atp}_{\mathrm{z8\_cell}} \longrightarrow \mathrm{adp}_{\mathrm{z8\_cell}}$ |  |
| $v_{\mathrm{TCA\_z8}}$ | `TCA_z8` | TCA cycle | $\mathrm{pyr}_{\mathrm{z8\_cell}} + 5 \, \mathrm{nad}_{\mathrm{z8\_cell}} \longrightarrow 5 \, \mathrm{nadh}_{\mathrm{z8\_cell}} + 3 \, \mathrm{co2}_{\mathrm{vas\_z8}}$ |  |
| $v_{\mathrm{OXPHOS\_z8}}$ | `OXPHOS_z8` | oxidative phosphorylation | $\mathrm{nadh}_{\mathrm{z8\_cell}} + 0.5 \, \mathrm{o2}_{\mathrm{z8\_cell}} + 3 \, \mathrm{adp}_{\mathrm{z8\_cell}} \longrightarrow \mathrm{nad}_{\mathrm{z8\_cell}} + 3 \, \mathrm{atp}_{\mathrm{z8\_cell}}$ |  |
| $v_{\mathrm{ROSP\_z8}}$ | `ROSP_z8` | ROS production | $\mathrm{nadh}_{\mathrm{z8\_cell}} + \mathrm{o2}_{\mathrm{z8\_cell}} \longrightarrow \mathrm{nad}_{\mathrm{z8\_cell}} + \mathrm{ros}_{\mathrm{z8\_cell}}$ |  |
| $v_{\mathrm{ROSDETOX\_z8}}$ | `ROSDETOX_z8` | ROS detoxification | $\mathrm{ros}_{\mathrm{z8\_cell}} + 2 \, \mathrm{gsh}_{\mathrm{z8\_cell}} \longrightarrow \mathrm{gssg}_{\mathrm{z8\_cell}}$ |  |
| $v_{\mathrm{GR\_z8}}$ | `GR_z8` | glutathione reductase | $\mathrm{gssg}_{\mathrm{z8\_cell}} + \mathrm{nadph}_{\mathrm{z8\_cell}} \longrightarrow 2 \, \mathrm{gsh}_{\mathrm{z8\_cell}} + \mathrm{nadp}_{\mathrm{z8\_cell}}$ |  |
| $v_{\mathrm{PPP\_z8}}$ | `PPP_z8` | pentose phosphate pathway | $\mathrm{glc}_{\mathrm{z8\_cell}} + 12 \, \mathrm{nadp}_{\mathrm{z8\_cell}} \longrightarrow 12 \, \mathrm{nadph}_{\mathrm{z8\_cell}} + 6 \, \mathrm{co2}_{\mathrm{vas\_z8}}$ |  |
| $v_{\mathrm{ALTD\_z8}}$ | `ALTD_z8` | ALT of dying cells | $\mathrm{alt}_{\mathrm{z8\_cell}} \longrightarrow \mathrm{alt}_{\mathrm{z8\_dead}}$ |  |
| $v_{\mathrm{ALTR\_z8}}$ | `ALTR_z8` | ALT release of necrotic cells | $\mathrm{alt}_{\mathrm{z8\_dead}} \longrightarrow \mathrm{alt}_{\mathrm{vas\_z8}}$ |  |
| $v_{\mathrm{ASTD\_z8}}$ | `ASTD_z8` | AST of dying cells | $\mathrm{ast}_{\mathrm{z8\_cell}} \longrightarrow \mathrm{ast}_{\mathrm{z8\_dead}}$ |  |
| $v_{\mathrm{ASTR\_z8}}$ | `ASTR_z8` | AST release of necrotic cells | $\mathrm{ast}_{\mathrm{z8\_dead}} \longrightarrow \mathrm{ast}_{\mathrm{vas\_z8}}$ |  |
| $v_{\mathrm{LDHD\_z8}}$ | `LDHD_z8` | LDH of dying cells | $\mathrm{ldh}_{\mathrm{z8\_cell}} \longrightarrow \mathrm{ldh}_{\mathrm{z8\_dead}}$ |  |
| $v_{\mathrm{LDHR\_z8}}$ | `LDHR_z8` | LDH release of necrotic cells | $\mathrm{ldh}_{\mathrm{z8\_dead}} \longrightarrow \mathrm{ldh}_{\mathrm{vas\_z8}}$ |  |
| $v_{\mathrm{KD\_z8}}$ | `KD_z8` | potassium of dying cells | $k_{\mathrm{z8\_cell}} \longrightarrow k_{\mathrm{z8\_dead}}$ |  |
| $v_{\mathrm{KR\_z8}}$ | `KR_z8` | potassium release of necrotic cells | $k_{\mathrm{z8\_dead}} \longrightarrow k_{\mathrm{vas\_z8}}$ |  |
| $v_{\mathrm{NTCP\_z8}}$ | `NTCP_z8` | uptake of bile acids into the cells | $\mathrm{tca}_{\mathrm{vas\_z8}} \longrightarrow \mathrm{bsc}_{\mathrm{z8\_cell}}$ |  |
| $v_{\mathrm{BSEP\_z8}}$ | `BSEP_z8` | secretion of bile salts into the bile | $\mathrm{bsc}_{\mathrm{z8\_cell}} \longrightarrow \varnothing$ | $\mathrm{atp}_{\mathrm{z8\_cell}}$ |
| $v_{\mathrm{REP\_z8}}$ | `REP_z8` | ATP use of the restoration | $\mathrm{atp}_{\mathrm{z8\_cell}} \longrightarrow \mathrm{adp}_{\mathrm{z8\_cell}}$ |  |
| $v_{\mathrm{SDH\_z8}}$ | `SDH_z8` | oxidation of the succinate of the ischemia | $\mathrm{suc}_{\mathrm{z8\_cell}} + 0.5 \, \mathrm{o2}_{\mathrm{z8\_cell}} \longrightarrow \varnothing$ |  |
| $v_{\mathrm{RET\_z8}}$ | `RET_z8` | ROS of the reverse electron transport | $\varnothing \longrightarrow \mathrm{ros}_{\mathrm{z8\_cell}}$ | $\mathrm{suc}_{\mathrm{z8\_cell}}, \mathrm{o2}_{\mathrm{z8\_cell}}$ |
| $v_{\mathrm{FAO\_z8}}$ | `FAO_z8` | beta-oxidation and ketogenesis of fatty acids | $\mathrm{fa}_{\mathrm{z8\_cell}} + 14 \, \mathrm{nad}_{\mathrm{z8\_cell}} \longrightarrow 14 \, \mathrm{nadh}_{\mathrm{z8\_cell}} + 4 \, h_{\mathrm{vas\_z8}}$ |  |
| $v_{\mathrm{DAMPR\_z8}}$ | `DAMPR_z8` | release of cytoplasmic HMGB1 into the sinusoid | $\mathrm{hmgb1c}_{\mathrm{z8\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z8}}$ |  |
| $v_{\mathrm{DAMPD\_z8}}$ | `DAMPD_z8` | release of the signal by dying cells | $\varnothing \longrightarrow \mathrm{damp}_{\mathrm{vas\_z8}}$ |  |
| $v_{\mathrm{HMGB1R\_z8}}$ | `HMGB1R_z8` | translocation of nuclear HMGB1 | $\mathrm{hmgb1}_{\mathrm{z8\_cell}} \longrightarrow \mathrm{hmgb1c}_{\mathrm{z8\_cell}}$ | $\mathrm{ros}_{\mathrm{z8\_cell}}$ |
| $v_{\mathrm{HMGB1D\_z8}}$ | `HMGB1D_z8` | release of the nuclear HMGB1 of dying cells | $\mathrm{hmgb1}_{\mathrm{z8\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z8}}$ |  |
| $v_{\mathrm{HMGB1CD\_z8}}$ | `HMGB1CD_z8` | release of the cytoplasmic HMGB1 of dying cells | $\mathrm{hmgb1c}_{\mathrm{z8\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z8}}$ |  |
| $v_{\mathrm{BUF\_z9}}$ | `BUF_z9` | bicarbonate buffer (ext) | $h_{\mathrm{vas\_z9}} + \mathrm{hco3}_{\mathrm{vas\_z9}} \rightleftharpoons \mathrm{co2}_{\mathrm{vas\_z9}}$ |  |
| $v_{\mathrm{GLCIM\_z9}}$ | `GLCIM_z9` | glucose import | $\mathrm{glc}_{\mathrm{vas\_z9}} \rightleftharpoons \mathrm{glc}_{\mathrm{z9\_cell}}$ |  |
| $v_{\mathrm{O2IM\_z9}}$ | `O2IM_z9` | oxygen import | $\mathrm{o2}_{\mathrm{vas\_z9}} \rightleftharpoons \mathrm{o2}_{\mathrm{z9\_cell}}$ |  |
| $v_{\mathrm{LACEX\_z9}}$ | `LACEX_z9` | lactate export with a proton | $\mathrm{lac}_{\mathrm{z9\_cell}} \rightleftharpoons \mathrm{lac}_{\mathrm{vas\_z9}} + h_{\mathrm{vas\_z9}}$ |  |
| $v_{\mathrm{GLGP\_z9}}$ | `GLGP_z9` | glycogenolysis | $\mathrm{glyc}_{\mathrm{z9\_cell}} \longrightarrow \mathrm{glc}_{\mathrm{z9\_cell}}$ |  |
| $v_{\mathrm{GLC2PYR\_z9}}$ | `GLC2PYR_z9` | glycolysis | $\mathrm{glc}_{\mathrm{z9\_cell}} + 2 \, \mathrm{adp}_{\mathrm{z9\_cell}} + 2 \, \mathrm{nad}_{\mathrm{z9\_cell}} \longrightarrow 2 \, \mathrm{pyr}_{\mathrm{z9\_cell}} + 2 \, \mathrm{atp}_{\mathrm{z9\_cell}} + 2 \, \mathrm{nadh}_{\mathrm{z9\_cell}}$ |  |
| $v_{\mathrm{LDH\_z9}}$ | `LDH_z9` | lactate dehydrogenase | $\mathrm{pyr}_{\mathrm{z9\_cell}} + \mathrm{nadh}_{\mathrm{z9\_cell}} \rightleftharpoons \mathrm{lac}_{\mathrm{z9\_cell}} + \mathrm{nad}_{\mathrm{z9\_cell}}$ |  |
| $v_{\mathrm{ATPU\_z9}}$ | `ATPU_z9` | ATP use | $\mathrm{atp}_{\mathrm{z9\_cell}} \longrightarrow \mathrm{adp}_{\mathrm{z9\_cell}}$ |  |
| $v_{\mathrm{TCA\_z9}}$ | `TCA_z9` | TCA cycle | $\mathrm{pyr}_{\mathrm{z9\_cell}} + 5 \, \mathrm{nad}_{\mathrm{z9\_cell}} \longrightarrow 5 \, \mathrm{nadh}_{\mathrm{z9\_cell}} + 3 \, \mathrm{co2}_{\mathrm{vas\_z9}}$ |  |
| $v_{\mathrm{OXPHOS\_z9}}$ | `OXPHOS_z9` | oxidative phosphorylation | $\mathrm{nadh}_{\mathrm{z9\_cell}} + 0.5 \, \mathrm{o2}_{\mathrm{z9\_cell}} + 3 \, \mathrm{adp}_{\mathrm{z9\_cell}} \longrightarrow \mathrm{nad}_{\mathrm{z9\_cell}} + 3 \, \mathrm{atp}_{\mathrm{z9\_cell}}$ |  |
| $v_{\mathrm{ROSP\_z9}}$ | `ROSP_z9` | ROS production | $\mathrm{nadh}_{\mathrm{z9\_cell}} + \mathrm{o2}_{\mathrm{z9\_cell}} \longrightarrow \mathrm{nad}_{\mathrm{z9\_cell}} + \mathrm{ros}_{\mathrm{z9\_cell}}$ |  |
| $v_{\mathrm{ROSDETOX\_z9}}$ | `ROSDETOX_z9` | ROS detoxification | $\mathrm{ros}_{\mathrm{z9\_cell}} + 2 \, \mathrm{gsh}_{\mathrm{z9\_cell}} \longrightarrow \mathrm{gssg}_{\mathrm{z9\_cell}}$ |  |
| $v_{\mathrm{GR\_z9}}$ | `GR_z9` | glutathione reductase | $\mathrm{gssg}_{\mathrm{z9\_cell}} + \mathrm{nadph}_{\mathrm{z9\_cell}} \longrightarrow 2 \, \mathrm{gsh}_{\mathrm{z9\_cell}} + \mathrm{nadp}_{\mathrm{z9\_cell}}$ |  |
| $v_{\mathrm{PPP\_z9}}$ | `PPP_z9` | pentose phosphate pathway | $\mathrm{glc}_{\mathrm{z9\_cell}} + 12 \, \mathrm{nadp}_{\mathrm{z9\_cell}} \longrightarrow 12 \, \mathrm{nadph}_{\mathrm{z9\_cell}} + 6 \, \mathrm{co2}_{\mathrm{vas\_z9}}$ |  |
| $v_{\mathrm{ALTD\_z9}}$ | `ALTD_z9` | ALT of dying cells | $\mathrm{alt}_{\mathrm{z9\_cell}} \longrightarrow \mathrm{alt}_{\mathrm{z9\_dead}}$ |  |
| $v_{\mathrm{ALTR\_z9}}$ | `ALTR_z9` | ALT release of necrotic cells | $\mathrm{alt}_{\mathrm{z9\_dead}} \longrightarrow \mathrm{alt}_{\mathrm{vas\_z9}}$ |  |
| $v_{\mathrm{ASTD\_z9}}$ | `ASTD_z9` | AST of dying cells | $\mathrm{ast}_{\mathrm{z9\_cell}} \longrightarrow \mathrm{ast}_{\mathrm{z9\_dead}}$ |  |
| $v_{\mathrm{ASTR\_z9}}$ | `ASTR_z9` | AST release of necrotic cells | $\mathrm{ast}_{\mathrm{z9\_dead}} \longrightarrow \mathrm{ast}_{\mathrm{vas\_z9}}$ |  |
| $v_{\mathrm{LDHD\_z9}}$ | `LDHD_z9` | LDH of dying cells | $\mathrm{ldh}_{\mathrm{z9\_cell}} \longrightarrow \mathrm{ldh}_{\mathrm{z9\_dead}}$ |  |
| $v_{\mathrm{LDHR\_z9}}$ | `LDHR_z9` | LDH release of necrotic cells | $\mathrm{ldh}_{\mathrm{z9\_dead}} \longrightarrow \mathrm{ldh}_{\mathrm{vas\_z9}}$ |  |
| $v_{\mathrm{KD\_z9}}$ | `KD_z9` | potassium of dying cells | $k_{\mathrm{z9\_cell}} \longrightarrow k_{\mathrm{z9\_dead}}$ |  |
| $v_{\mathrm{KR\_z9}}$ | `KR_z9` | potassium release of necrotic cells | $k_{\mathrm{z9\_dead}} \longrightarrow k_{\mathrm{vas\_z9}}$ |  |
| $v_{\mathrm{NTCP\_z9}}$ | `NTCP_z9` | uptake of bile acids into the cells | $\mathrm{tca}_{\mathrm{vas\_z9}} \longrightarrow \mathrm{bsc}_{\mathrm{z9\_cell}}$ |  |
| $v_{\mathrm{BSEP\_z9}}$ | `BSEP_z9` | secretion of bile salts into the bile | $\mathrm{bsc}_{\mathrm{z9\_cell}} \longrightarrow \varnothing$ | $\mathrm{atp}_{\mathrm{z9\_cell}}$ |
| $v_{\mathrm{REP\_z9}}$ | `REP_z9` | ATP use of the restoration | $\mathrm{atp}_{\mathrm{z9\_cell}} \longrightarrow \mathrm{adp}_{\mathrm{z9\_cell}}$ |  |
| $v_{\mathrm{SDH\_z9}}$ | `SDH_z9` | oxidation of the succinate of the ischemia | $\mathrm{suc}_{\mathrm{z9\_cell}} + 0.5 \, \mathrm{o2}_{\mathrm{z9\_cell}} \longrightarrow \varnothing$ |  |
| $v_{\mathrm{RET\_z9}}$ | `RET_z9` | ROS of the reverse electron transport | $\varnothing \longrightarrow \mathrm{ros}_{\mathrm{z9\_cell}}$ | $\mathrm{suc}_{\mathrm{z9\_cell}}, \mathrm{o2}_{\mathrm{z9\_cell}}$ |
| $v_{\mathrm{FAO\_z9}}$ | `FAO_z9` | beta-oxidation and ketogenesis of fatty acids | $\mathrm{fa}_{\mathrm{z9\_cell}} + 14 \, \mathrm{nad}_{\mathrm{z9\_cell}} \longrightarrow 14 \, \mathrm{nadh}_{\mathrm{z9\_cell}} + 4 \, h_{\mathrm{vas\_z9}}$ |  |
| $v_{\mathrm{DAMPR\_z9}}$ | `DAMPR_z9` | release of cytoplasmic HMGB1 into the sinusoid | $\mathrm{hmgb1c}_{\mathrm{z9\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z9}}$ |  |
| $v_{\mathrm{DAMPD\_z9}}$ | `DAMPD_z9` | release of the signal by dying cells | $\varnothing \longrightarrow \mathrm{damp}_{\mathrm{vas\_z9}}$ |  |
| $v_{\mathrm{HMGB1R\_z9}}$ | `HMGB1R_z9` | translocation of nuclear HMGB1 | $\mathrm{hmgb1}_{\mathrm{z9\_cell}} \longrightarrow \mathrm{hmgb1c}_{\mathrm{z9\_cell}}$ | $\mathrm{ros}_{\mathrm{z9\_cell}}$ |
| $v_{\mathrm{HMGB1D\_z9}}$ | `HMGB1D_z9` | release of the nuclear HMGB1 of dying cells | $\mathrm{hmgb1}_{\mathrm{z9\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z9}}$ |  |
| $v_{\mathrm{HMGB1CD\_z9}}$ | `HMGB1CD_z9` | release of the cytoplasmic HMGB1 of dying cells | $\mathrm{hmgb1c}_{\mathrm{z9\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z9}}$ |  |
| $v_{\mathrm{BUF\_z10}}$ | `BUF_z10` | bicarbonate buffer (ext) | $h_{\mathrm{vas\_z10}} + \mathrm{hco3}_{\mathrm{vas\_z10}} \rightleftharpoons \mathrm{co2}_{\mathrm{vas\_z10}}$ |  |
| $v_{\mathrm{GLCIM\_z10}}$ | `GLCIM_z10` | glucose import | $\mathrm{glc}_{\mathrm{vas\_z10}} \rightleftharpoons \mathrm{glc}_{\mathrm{z10\_cell}}$ |  |
| $v_{\mathrm{O2IM\_z10}}$ | `O2IM_z10` | oxygen import | $\mathrm{o2}_{\mathrm{vas\_z10}} \rightleftharpoons \mathrm{o2}_{\mathrm{z10\_cell}}$ |  |
| $v_{\mathrm{LACEX\_z10}}$ | `LACEX_z10` | lactate export with a proton | $\mathrm{lac}_{\mathrm{z10\_cell}} \rightleftharpoons \mathrm{lac}_{\mathrm{vas\_z10}} + h_{\mathrm{vas\_z10}}$ |  |
| $v_{\mathrm{GLGP\_z10}}$ | `GLGP_z10` | glycogenolysis | $\mathrm{glyc}_{\mathrm{z10\_cell}} \longrightarrow \mathrm{glc}_{\mathrm{z10\_cell}}$ |  |
| $v_{\mathrm{GLC2PYR\_z10}}$ | `GLC2PYR_z10` | glycolysis | $\mathrm{glc}_{\mathrm{z10\_cell}} + 2 \, \mathrm{adp}_{\mathrm{z10\_cell}} + 2 \, \mathrm{nad}_{\mathrm{z10\_cell}} \longrightarrow 2 \, \mathrm{pyr}_{\mathrm{z10\_cell}} + 2 \, \mathrm{atp}_{\mathrm{z10\_cell}} + 2 \, \mathrm{nadh}_{\mathrm{z10\_cell}}$ |  |
| $v_{\mathrm{LDH\_z10}}$ | `LDH_z10` | lactate dehydrogenase | $\mathrm{pyr}_{\mathrm{z10\_cell}} + \mathrm{nadh}_{\mathrm{z10\_cell}} \rightleftharpoons \mathrm{lac}_{\mathrm{z10\_cell}} + \mathrm{nad}_{\mathrm{z10\_cell}}$ |  |
| $v_{\mathrm{ATPU\_z10}}$ | `ATPU_z10` | ATP use | $\mathrm{atp}_{\mathrm{z10\_cell}} \longrightarrow \mathrm{adp}_{\mathrm{z10\_cell}}$ |  |
| $v_{\mathrm{TCA\_z10}}$ | `TCA_z10` | TCA cycle | $\mathrm{pyr}_{\mathrm{z10\_cell}} + 5 \, \mathrm{nad}_{\mathrm{z10\_cell}} \longrightarrow 5 \, \mathrm{nadh}_{\mathrm{z10\_cell}} + 3 \, \mathrm{co2}_{\mathrm{vas\_z10}}$ |  |
| $v_{\mathrm{OXPHOS\_z10}}$ | `OXPHOS_z10` | oxidative phosphorylation | $\mathrm{nadh}_{\mathrm{z10\_cell}} + 0.5 \, \mathrm{o2}_{\mathrm{z10\_cell}} + 3 \, \mathrm{adp}_{\mathrm{z10\_cell}} \longrightarrow \mathrm{nad}_{\mathrm{z10\_cell}} + 3 \, \mathrm{atp}_{\mathrm{z10\_cell}}$ |  |
| $v_{\mathrm{ROSP\_z10}}$ | `ROSP_z10` | ROS production | $\mathrm{nadh}_{\mathrm{z10\_cell}} + \mathrm{o2}_{\mathrm{z10\_cell}} \longrightarrow \mathrm{nad}_{\mathrm{z10\_cell}} + \mathrm{ros}_{\mathrm{z10\_cell}}$ |  |
| $v_{\mathrm{ROSDETOX\_z10}}$ | `ROSDETOX_z10` | ROS detoxification | $\mathrm{ros}_{\mathrm{z10\_cell}} + 2 \, \mathrm{gsh}_{\mathrm{z10\_cell}} \longrightarrow \mathrm{gssg}_{\mathrm{z10\_cell}}$ |  |
| $v_{\mathrm{GR\_z10}}$ | `GR_z10` | glutathione reductase | $\mathrm{gssg}_{\mathrm{z10\_cell}} + \mathrm{nadph}_{\mathrm{z10\_cell}} \longrightarrow 2 \, \mathrm{gsh}_{\mathrm{z10\_cell}} + \mathrm{nadp}_{\mathrm{z10\_cell}}$ |  |
| $v_{\mathrm{PPP\_z10}}$ | `PPP_z10` | pentose phosphate pathway | $\mathrm{glc}_{\mathrm{z10\_cell}} + 12 \, \mathrm{nadp}_{\mathrm{z10\_cell}} \longrightarrow 12 \, \mathrm{nadph}_{\mathrm{z10\_cell}} + 6 \, \mathrm{co2}_{\mathrm{vas\_z10}}$ |  |
| $v_{\mathrm{ALTD\_z10}}$ | `ALTD_z10` | ALT of dying cells | $\mathrm{alt}_{\mathrm{z10\_cell}} \longrightarrow \mathrm{alt}_{\mathrm{z10\_dead}}$ |  |
| $v_{\mathrm{ALTR\_z10}}$ | `ALTR_z10` | ALT release of necrotic cells | $\mathrm{alt}_{\mathrm{z10\_dead}} \longrightarrow \mathrm{alt}_{\mathrm{vas\_z10}}$ |  |
| $v_{\mathrm{ASTD\_z10}}$ | `ASTD_z10` | AST of dying cells | $\mathrm{ast}_{\mathrm{z10\_cell}} \longrightarrow \mathrm{ast}_{\mathrm{z10\_dead}}$ |  |
| $v_{\mathrm{ASTR\_z10}}$ | `ASTR_z10` | AST release of necrotic cells | $\mathrm{ast}_{\mathrm{z10\_dead}} \longrightarrow \mathrm{ast}_{\mathrm{vas\_z10}}$ |  |
| $v_{\mathrm{LDHD\_z10}}$ | `LDHD_z10` | LDH of dying cells | $\mathrm{ldh}_{\mathrm{z10\_cell}} \longrightarrow \mathrm{ldh}_{\mathrm{z10\_dead}}$ |  |
| $v_{\mathrm{LDHR\_z10}}$ | `LDHR_z10` | LDH release of necrotic cells | $\mathrm{ldh}_{\mathrm{z10\_dead}} \longrightarrow \mathrm{ldh}_{\mathrm{vas\_z10}}$ |  |
| $v_{\mathrm{KD\_z10}}$ | `KD_z10` | potassium of dying cells | $k_{\mathrm{z10\_cell}} \longrightarrow k_{\mathrm{z10\_dead}}$ |  |
| $v_{\mathrm{KR\_z10}}$ | `KR_z10` | potassium release of necrotic cells | $k_{\mathrm{z10\_dead}} \longrightarrow k_{\mathrm{vas\_z10}}$ |  |
| $v_{\mathrm{NTCP\_z10}}$ | `NTCP_z10` | uptake of bile acids into the cells | $\mathrm{tca}_{\mathrm{vas\_z10}} \longrightarrow \mathrm{bsc}_{\mathrm{z10\_cell}}$ |  |
| $v_{\mathrm{BSEP\_z10}}$ | `BSEP_z10` | secretion of bile salts into the bile | $\mathrm{bsc}_{\mathrm{z10\_cell}} \longrightarrow \varnothing$ | $\mathrm{atp}_{\mathrm{z10\_cell}}$ |
| $v_{\mathrm{REP\_z10}}$ | `REP_z10` | ATP use of the restoration | $\mathrm{atp}_{\mathrm{z10\_cell}} \longrightarrow \mathrm{adp}_{\mathrm{z10\_cell}}$ |  |
| $v_{\mathrm{SDH\_z10}}$ | `SDH_z10` | oxidation of the succinate of the ischemia | $\mathrm{suc}_{\mathrm{z10\_cell}} + 0.5 \, \mathrm{o2}_{\mathrm{z10\_cell}} \longrightarrow \varnothing$ |  |
| $v_{\mathrm{RET\_z10}}$ | `RET_z10` | ROS of the reverse electron transport | $\varnothing \longrightarrow \mathrm{ros}_{\mathrm{z10\_cell}}$ | $\mathrm{suc}_{\mathrm{z10\_cell}}, \mathrm{o2}_{\mathrm{z10\_cell}}$ |
| $v_{\mathrm{FAO\_z10}}$ | `FAO_z10` | beta-oxidation and ketogenesis of fatty acids | $\mathrm{fa}_{\mathrm{z10\_cell}} + 14 \, \mathrm{nad}_{\mathrm{z10\_cell}} \longrightarrow 14 \, \mathrm{nadh}_{\mathrm{z10\_cell}} + 4 \, h_{\mathrm{vas\_z10}}$ |  |
| $v_{\mathrm{DAMPR\_z10}}$ | `DAMPR_z10` | release of cytoplasmic HMGB1 into the sinusoid | $\mathrm{hmgb1c}_{\mathrm{z10\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z10}}$ |  |
| $v_{\mathrm{DAMPD\_z10}}$ | `DAMPD_z10` | release of the signal by dying cells | $\varnothing \longrightarrow \mathrm{damp}_{\mathrm{vas\_z10}}$ |  |
| $v_{\mathrm{HMGB1R\_z10}}$ | `HMGB1R_z10` | translocation of nuclear HMGB1 | $\mathrm{hmgb1}_{\mathrm{z10\_cell}} \longrightarrow \mathrm{hmgb1c}_{\mathrm{z10\_cell}}$ | $\mathrm{ros}_{\mathrm{z10\_cell}}$ |
| $v_{\mathrm{HMGB1D\_z10}}$ | `HMGB1D_z10` | release of the nuclear HMGB1 of dying cells | $\mathrm{hmgb1}_{\mathrm{z10\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z10}}$ |  |
| $v_{\mathrm{HMGB1CD\_z10}}$ | `HMGB1CD_z10` | release of the cytoplasmic HMGB1 of dying cells | $\mathrm{hmgb1c}_{\mathrm{z10\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z10}}$ |  |
| $v_{\mathrm{BUF\_z11}}$ | `BUF_z11` | bicarbonate buffer (ext) | $h_{\mathrm{vas\_z11}} + \mathrm{hco3}_{\mathrm{vas\_z11}} \rightleftharpoons \mathrm{co2}_{\mathrm{vas\_z11}}$ |  |
| $v_{\mathrm{GLCIM\_z11}}$ | `GLCIM_z11` | glucose import | $\mathrm{glc}_{\mathrm{vas\_z11}} \rightleftharpoons \mathrm{glc}_{\mathrm{z11\_cell}}$ |  |
| $v_{\mathrm{O2IM\_z11}}$ | `O2IM_z11` | oxygen import | $\mathrm{o2}_{\mathrm{vas\_z11}} \rightleftharpoons \mathrm{o2}_{\mathrm{z11\_cell}}$ |  |
| $v_{\mathrm{LACEX\_z11}}$ | `LACEX_z11` | lactate export with a proton | $\mathrm{lac}_{\mathrm{z11\_cell}} \rightleftharpoons \mathrm{lac}_{\mathrm{vas\_z11}} + h_{\mathrm{vas\_z11}}$ |  |
| $v_{\mathrm{GLGP\_z11}}$ | `GLGP_z11` | glycogenolysis | $\mathrm{glyc}_{\mathrm{z11\_cell}} \longrightarrow \mathrm{glc}_{\mathrm{z11\_cell}}$ |  |
| $v_{\mathrm{GLC2PYR\_z11}}$ | `GLC2PYR_z11` | glycolysis | $\mathrm{glc}_{\mathrm{z11\_cell}} + 2 \, \mathrm{adp}_{\mathrm{z11\_cell}} + 2 \, \mathrm{nad}_{\mathrm{z11\_cell}} \longrightarrow 2 \, \mathrm{pyr}_{\mathrm{z11\_cell}} + 2 \, \mathrm{atp}_{\mathrm{z11\_cell}} + 2 \, \mathrm{nadh}_{\mathrm{z11\_cell}}$ |  |
| $v_{\mathrm{LDH\_z11}}$ | `LDH_z11` | lactate dehydrogenase | $\mathrm{pyr}_{\mathrm{z11\_cell}} + \mathrm{nadh}_{\mathrm{z11\_cell}} \rightleftharpoons \mathrm{lac}_{\mathrm{z11\_cell}} + \mathrm{nad}_{\mathrm{z11\_cell}}$ |  |
| $v_{\mathrm{ATPU\_z11}}$ | `ATPU_z11` | ATP use | $\mathrm{atp}_{\mathrm{z11\_cell}} \longrightarrow \mathrm{adp}_{\mathrm{z11\_cell}}$ |  |
| $v_{\mathrm{TCA\_z11}}$ | `TCA_z11` | TCA cycle | $\mathrm{pyr}_{\mathrm{z11\_cell}} + 5 \, \mathrm{nad}_{\mathrm{z11\_cell}} \longrightarrow 5 \, \mathrm{nadh}_{\mathrm{z11\_cell}} + 3 \, \mathrm{co2}_{\mathrm{vas\_z11}}$ |  |
| $v_{\mathrm{OXPHOS\_z11}}$ | `OXPHOS_z11` | oxidative phosphorylation | $\mathrm{nadh}_{\mathrm{z11\_cell}} + 0.5 \, \mathrm{o2}_{\mathrm{z11\_cell}} + 3 \, \mathrm{adp}_{\mathrm{z11\_cell}} \longrightarrow \mathrm{nad}_{\mathrm{z11\_cell}} + 3 \, \mathrm{atp}_{\mathrm{z11\_cell}}$ |  |
| $v_{\mathrm{ROSP\_z11}}$ | `ROSP_z11` | ROS production | $\mathrm{nadh}_{\mathrm{z11\_cell}} + \mathrm{o2}_{\mathrm{z11\_cell}} \longrightarrow \mathrm{nad}_{\mathrm{z11\_cell}} + \mathrm{ros}_{\mathrm{z11\_cell}}$ |  |
| $v_{\mathrm{ROSDETOX\_z11}}$ | `ROSDETOX_z11` | ROS detoxification | $\mathrm{ros}_{\mathrm{z11\_cell}} + 2 \, \mathrm{gsh}_{\mathrm{z11\_cell}} \longrightarrow \mathrm{gssg}_{\mathrm{z11\_cell}}$ |  |
| $v_{\mathrm{GR\_z11}}$ | `GR_z11` | glutathione reductase | $\mathrm{gssg}_{\mathrm{z11\_cell}} + \mathrm{nadph}_{\mathrm{z11\_cell}} \longrightarrow 2 \, \mathrm{gsh}_{\mathrm{z11\_cell}} + \mathrm{nadp}_{\mathrm{z11\_cell}}$ |  |
| $v_{\mathrm{PPP\_z11}}$ | `PPP_z11` | pentose phosphate pathway | $\mathrm{glc}_{\mathrm{z11\_cell}} + 12 \, \mathrm{nadp}_{\mathrm{z11\_cell}} \longrightarrow 12 \, \mathrm{nadph}_{\mathrm{z11\_cell}} + 6 \, \mathrm{co2}_{\mathrm{vas\_z11}}$ |  |
| $v_{\mathrm{ALTD\_z11}}$ | `ALTD_z11` | ALT of dying cells | $\mathrm{alt}_{\mathrm{z11\_cell}} \longrightarrow \mathrm{alt}_{\mathrm{z11\_dead}}$ |  |
| $v_{\mathrm{ALTR\_z11}}$ | `ALTR_z11` | ALT release of necrotic cells | $\mathrm{alt}_{\mathrm{z11\_dead}} \longrightarrow \mathrm{alt}_{\mathrm{vas\_z11}}$ |  |
| $v_{\mathrm{ASTD\_z11}}$ | `ASTD_z11` | AST of dying cells | $\mathrm{ast}_{\mathrm{z11\_cell}} \longrightarrow \mathrm{ast}_{\mathrm{z11\_dead}}$ |  |
| $v_{\mathrm{ASTR\_z11}}$ | `ASTR_z11` | AST release of necrotic cells | $\mathrm{ast}_{\mathrm{z11\_dead}} \longrightarrow \mathrm{ast}_{\mathrm{vas\_z11}}$ |  |
| $v_{\mathrm{LDHD\_z11}}$ | `LDHD_z11` | LDH of dying cells | $\mathrm{ldh}_{\mathrm{z11\_cell}} \longrightarrow \mathrm{ldh}_{\mathrm{z11\_dead}}$ |  |
| $v_{\mathrm{LDHR\_z11}}$ | `LDHR_z11` | LDH release of necrotic cells | $\mathrm{ldh}_{\mathrm{z11\_dead}} \longrightarrow \mathrm{ldh}_{\mathrm{vas\_z11}}$ |  |
| $v_{\mathrm{KD\_z11}}$ | `KD_z11` | potassium of dying cells | $k_{\mathrm{z11\_cell}} \longrightarrow k_{\mathrm{z11\_dead}}$ |  |
| $v_{\mathrm{KR\_z11}}$ | `KR_z11` | potassium release of necrotic cells | $k_{\mathrm{z11\_dead}} \longrightarrow k_{\mathrm{vas\_z11}}$ |  |
| $v_{\mathrm{NTCP\_z11}}$ | `NTCP_z11` | uptake of bile acids into the cells | $\mathrm{tca}_{\mathrm{vas\_z11}} \longrightarrow \mathrm{bsc}_{\mathrm{z11\_cell}}$ |  |
| $v_{\mathrm{BSEP\_z11}}$ | `BSEP_z11` | secretion of bile salts into the bile | $\mathrm{bsc}_{\mathrm{z11\_cell}} \longrightarrow \varnothing$ | $\mathrm{atp}_{\mathrm{z11\_cell}}$ |
| $v_{\mathrm{REP\_z11}}$ | `REP_z11` | ATP use of the restoration | $\mathrm{atp}_{\mathrm{z11\_cell}} \longrightarrow \mathrm{adp}_{\mathrm{z11\_cell}}$ |  |
| $v_{\mathrm{SDH\_z11}}$ | `SDH_z11` | oxidation of the succinate of the ischemia | $\mathrm{suc}_{\mathrm{z11\_cell}} + 0.5 \, \mathrm{o2}_{\mathrm{z11\_cell}} \longrightarrow \varnothing$ |  |
| $v_{\mathrm{RET\_z11}}$ | `RET_z11` | ROS of the reverse electron transport | $\varnothing \longrightarrow \mathrm{ros}_{\mathrm{z11\_cell}}$ | $\mathrm{suc}_{\mathrm{z11\_cell}}, \mathrm{o2}_{\mathrm{z11\_cell}}$ |
| $v_{\mathrm{FAO\_z11}}$ | `FAO_z11` | beta-oxidation and ketogenesis of fatty acids | $\mathrm{fa}_{\mathrm{z11\_cell}} + 14 \, \mathrm{nad}_{\mathrm{z11\_cell}} \longrightarrow 14 \, \mathrm{nadh}_{\mathrm{z11\_cell}} + 4 \, h_{\mathrm{vas\_z11}}$ |  |
| $v_{\mathrm{DAMPR\_z11}}$ | `DAMPR_z11` | release of cytoplasmic HMGB1 into the sinusoid | $\mathrm{hmgb1c}_{\mathrm{z11\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z11}}$ |  |
| $v_{\mathrm{DAMPD\_z11}}$ | `DAMPD_z11` | release of the signal by dying cells | $\varnothing \longrightarrow \mathrm{damp}_{\mathrm{vas\_z11}}$ |  |
| $v_{\mathrm{HMGB1R\_z11}}$ | `HMGB1R_z11` | translocation of nuclear HMGB1 | $\mathrm{hmgb1}_{\mathrm{z11\_cell}} \longrightarrow \mathrm{hmgb1c}_{\mathrm{z11\_cell}}$ | $\mathrm{ros}_{\mathrm{z11\_cell}}$ |
| $v_{\mathrm{HMGB1D\_z11}}$ | `HMGB1D_z11` | release of the nuclear HMGB1 of dying cells | $\mathrm{hmgb1}_{\mathrm{z11\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z11}}$ |  |
| $v_{\mathrm{HMGB1CD\_z11}}$ | `HMGB1CD_z11` | release of the cytoplasmic HMGB1 of dying cells | $\mathrm{hmgb1c}_{\mathrm{z11\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z11}}$ |  |
| $v_{\mathrm{BUF\_z12}}$ | `BUF_z12` | bicarbonate buffer (ext) | $h_{\mathrm{vas\_z12}} + \mathrm{hco3}_{\mathrm{vas\_z12}} \rightleftharpoons \mathrm{co2}_{\mathrm{vas\_z12}}$ |  |
| $v_{\mathrm{GLCIM\_z12}}$ | `GLCIM_z12` | glucose import | $\mathrm{glc}_{\mathrm{vas\_z12}} \rightleftharpoons \mathrm{glc}_{\mathrm{z12\_cell}}$ |  |
| $v_{\mathrm{O2IM\_z12}}$ | `O2IM_z12` | oxygen import | $\mathrm{o2}_{\mathrm{vas\_z12}} \rightleftharpoons \mathrm{o2}_{\mathrm{z12\_cell}}$ |  |
| $v_{\mathrm{LACEX\_z12}}$ | `LACEX_z12` | lactate export with a proton | $\mathrm{lac}_{\mathrm{z12\_cell}} \rightleftharpoons \mathrm{lac}_{\mathrm{vas\_z12}} + h_{\mathrm{vas\_z12}}$ |  |
| $v_{\mathrm{GLGP\_z12}}$ | `GLGP_z12` | glycogenolysis | $\mathrm{glyc}_{\mathrm{z12\_cell}} \longrightarrow \mathrm{glc}_{\mathrm{z12\_cell}}$ |  |
| $v_{\mathrm{GLC2PYR\_z12}}$ | `GLC2PYR_z12` | glycolysis | $\mathrm{glc}_{\mathrm{z12\_cell}} + 2 \, \mathrm{adp}_{\mathrm{z12\_cell}} + 2 \, \mathrm{nad}_{\mathrm{z12\_cell}} \longrightarrow 2 \, \mathrm{pyr}_{\mathrm{z12\_cell}} + 2 \, \mathrm{atp}_{\mathrm{z12\_cell}} + 2 \, \mathrm{nadh}_{\mathrm{z12\_cell}}$ |  |
| $v_{\mathrm{LDH\_z12}}$ | `LDH_z12` | lactate dehydrogenase | $\mathrm{pyr}_{\mathrm{z12\_cell}} + \mathrm{nadh}_{\mathrm{z12\_cell}} \rightleftharpoons \mathrm{lac}_{\mathrm{z12\_cell}} + \mathrm{nad}_{\mathrm{z12\_cell}}$ |  |
| $v_{\mathrm{ATPU\_z12}}$ | `ATPU_z12` | ATP use | $\mathrm{atp}_{\mathrm{z12\_cell}} \longrightarrow \mathrm{adp}_{\mathrm{z12\_cell}}$ |  |
| $v_{\mathrm{TCA\_z12}}$ | `TCA_z12` | TCA cycle | $\mathrm{pyr}_{\mathrm{z12\_cell}} + 5 \, \mathrm{nad}_{\mathrm{z12\_cell}} \longrightarrow 5 \, \mathrm{nadh}_{\mathrm{z12\_cell}} + 3 \, \mathrm{co2}_{\mathrm{vas\_z12}}$ |  |
| $v_{\mathrm{OXPHOS\_z12}}$ | `OXPHOS_z12` | oxidative phosphorylation | $\mathrm{nadh}_{\mathrm{z12\_cell}} + 0.5 \, \mathrm{o2}_{\mathrm{z12\_cell}} + 3 \, \mathrm{adp}_{\mathrm{z12\_cell}} \longrightarrow \mathrm{nad}_{\mathrm{z12\_cell}} + 3 \, \mathrm{atp}_{\mathrm{z12\_cell}}$ |  |
| $v_{\mathrm{ROSP\_z12}}$ | `ROSP_z12` | ROS production | $\mathrm{nadh}_{\mathrm{z12\_cell}} + \mathrm{o2}_{\mathrm{z12\_cell}} \longrightarrow \mathrm{nad}_{\mathrm{z12\_cell}} + \mathrm{ros}_{\mathrm{z12\_cell}}$ |  |
| $v_{\mathrm{ROSDETOX\_z12}}$ | `ROSDETOX_z12` | ROS detoxification | $\mathrm{ros}_{\mathrm{z12\_cell}} + 2 \, \mathrm{gsh}_{\mathrm{z12\_cell}} \longrightarrow \mathrm{gssg}_{\mathrm{z12\_cell}}$ |  |
| $v_{\mathrm{GR\_z12}}$ | `GR_z12` | glutathione reductase | $\mathrm{gssg}_{\mathrm{z12\_cell}} + \mathrm{nadph}_{\mathrm{z12\_cell}} \longrightarrow 2 \, \mathrm{gsh}_{\mathrm{z12\_cell}} + \mathrm{nadp}_{\mathrm{z12\_cell}}$ |  |
| $v_{\mathrm{PPP\_z12}}$ | `PPP_z12` | pentose phosphate pathway | $\mathrm{glc}_{\mathrm{z12\_cell}} + 12 \, \mathrm{nadp}_{\mathrm{z12\_cell}} \longrightarrow 12 \, \mathrm{nadph}_{\mathrm{z12\_cell}} + 6 \, \mathrm{co2}_{\mathrm{vas\_z12}}$ |  |
| $v_{\mathrm{ALTD\_z12}}$ | `ALTD_z12` | ALT of dying cells | $\mathrm{alt}_{\mathrm{z12\_cell}} \longrightarrow \mathrm{alt}_{\mathrm{z12\_dead}}$ |  |
| $v_{\mathrm{ALTR\_z12}}$ | `ALTR_z12` | ALT release of necrotic cells | $\mathrm{alt}_{\mathrm{z12\_dead}} \longrightarrow \mathrm{alt}_{\mathrm{vas\_z12}}$ |  |
| $v_{\mathrm{ASTD\_z12}}$ | `ASTD_z12` | AST of dying cells | $\mathrm{ast}_{\mathrm{z12\_cell}} \longrightarrow \mathrm{ast}_{\mathrm{z12\_dead}}$ |  |
| $v_{\mathrm{ASTR\_z12}}$ | `ASTR_z12` | AST release of necrotic cells | $\mathrm{ast}_{\mathrm{z12\_dead}} \longrightarrow \mathrm{ast}_{\mathrm{vas\_z12}}$ |  |
| $v_{\mathrm{LDHD\_z12}}$ | `LDHD_z12` | LDH of dying cells | $\mathrm{ldh}_{\mathrm{z12\_cell}} \longrightarrow \mathrm{ldh}_{\mathrm{z12\_dead}}$ |  |
| $v_{\mathrm{LDHR\_z12}}$ | `LDHR_z12` | LDH release of necrotic cells | $\mathrm{ldh}_{\mathrm{z12\_dead}} \longrightarrow \mathrm{ldh}_{\mathrm{vas\_z12}}$ |  |
| $v_{\mathrm{KD\_z12}}$ | `KD_z12` | potassium of dying cells | $k_{\mathrm{z12\_cell}} \longrightarrow k_{\mathrm{z12\_dead}}$ |  |
| $v_{\mathrm{KR\_z12}}$ | `KR_z12` | potassium release of necrotic cells | $k_{\mathrm{z12\_dead}} \longrightarrow k_{\mathrm{vas\_z12}}$ |  |
| $v_{\mathrm{NTCP\_z12}}$ | `NTCP_z12` | uptake of bile acids into the cells | $\mathrm{tca}_{\mathrm{vas\_z12}} \longrightarrow \mathrm{bsc}_{\mathrm{z12\_cell}}$ |  |
| $v_{\mathrm{BSEP\_z12}}$ | `BSEP_z12` | secretion of bile salts into the bile | $\mathrm{bsc}_{\mathrm{z12\_cell}} \longrightarrow \varnothing$ | $\mathrm{atp}_{\mathrm{z12\_cell}}$ |
| $v_{\mathrm{REP\_z12}}$ | `REP_z12` | ATP use of the restoration | $\mathrm{atp}_{\mathrm{z12\_cell}} \longrightarrow \mathrm{adp}_{\mathrm{z12\_cell}}$ |  |
| $v_{\mathrm{SDH\_z12}}$ | `SDH_z12` | oxidation of the succinate of the ischemia | $\mathrm{suc}_{\mathrm{z12\_cell}} + 0.5 \, \mathrm{o2}_{\mathrm{z12\_cell}} \longrightarrow \varnothing$ |  |
| $v_{\mathrm{RET\_z12}}$ | `RET_z12` | ROS of the reverse electron transport | $\varnothing \longrightarrow \mathrm{ros}_{\mathrm{z12\_cell}}$ | $\mathrm{suc}_{\mathrm{z12\_cell}}, \mathrm{o2}_{\mathrm{z12\_cell}}$ |
| $v_{\mathrm{FAO\_z12}}$ | `FAO_z12` | beta-oxidation and ketogenesis of fatty acids | $\mathrm{fa}_{\mathrm{z12\_cell}} + 14 \, \mathrm{nad}_{\mathrm{z12\_cell}} \longrightarrow 14 \, \mathrm{nadh}_{\mathrm{z12\_cell}} + 4 \, h_{\mathrm{vas\_z12}}$ |  |
| $v_{\mathrm{DAMPR\_z12}}$ | `DAMPR_z12` | release of cytoplasmic HMGB1 into the sinusoid | $\mathrm{hmgb1c}_{\mathrm{z12\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z12}}$ |  |
| $v_{\mathrm{DAMPD\_z12}}$ | `DAMPD_z12` | release of the signal by dying cells | $\varnothing \longrightarrow \mathrm{damp}_{\mathrm{vas\_z12}}$ |  |
| $v_{\mathrm{HMGB1R\_z12}}$ | `HMGB1R_z12` | translocation of nuclear HMGB1 | $\mathrm{hmgb1}_{\mathrm{z12\_cell}} \longrightarrow \mathrm{hmgb1c}_{\mathrm{z12\_cell}}$ | $\mathrm{ros}_{\mathrm{z12\_cell}}$ |
| $v_{\mathrm{HMGB1D\_z12}}$ | `HMGB1D_z12` | release of the nuclear HMGB1 of dying cells | $\mathrm{hmgb1}_{\mathrm{z12\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z12}}$ |  |
| $v_{\mathrm{HMGB1CD\_z12}}$ | `HMGB1CD_z12` | release of the cytoplasmic HMGB1 of dying cells | $\mathrm{hmgb1c}_{\mathrm{z12\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z12}}$ |  |
| $v_{\mathrm{BUF\_z13}}$ | `BUF_z13` | bicarbonate buffer (ext) | $h_{\mathrm{vas\_z13}} + \mathrm{hco3}_{\mathrm{vas\_z13}} \rightleftharpoons \mathrm{co2}_{\mathrm{vas\_z13}}$ |  |
| $v_{\mathrm{GLCIM\_z13}}$ | `GLCIM_z13` | glucose import | $\mathrm{glc}_{\mathrm{vas\_z13}} \rightleftharpoons \mathrm{glc}_{\mathrm{z13\_cell}}$ |  |
| $v_{\mathrm{O2IM\_z13}}$ | `O2IM_z13` | oxygen import | $\mathrm{o2}_{\mathrm{vas\_z13}} \rightleftharpoons \mathrm{o2}_{\mathrm{z13\_cell}}$ |  |
| $v_{\mathrm{LACEX\_z13}}$ | `LACEX_z13` | lactate export with a proton | $\mathrm{lac}_{\mathrm{z13\_cell}} \rightleftharpoons \mathrm{lac}_{\mathrm{vas\_z13}} + h_{\mathrm{vas\_z13}}$ |  |
| $v_{\mathrm{GLGP\_z13}}$ | `GLGP_z13` | glycogenolysis | $\mathrm{glyc}_{\mathrm{z13\_cell}} \longrightarrow \mathrm{glc}_{\mathrm{z13\_cell}}$ |  |
| $v_{\mathrm{GLC2PYR\_z13}}$ | `GLC2PYR_z13` | glycolysis | $\mathrm{glc}_{\mathrm{z13\_cell}} + 2 \, \mathrm{adp}_{\mathrm{z13\_cell}} + 2 \, \mathrm{nad}_{\mathrm{z13\_cell}} \longrightarrow 2 \, \mathrm{pyr}_{\mathrm{z13\_cell}} + 2 \, \mathrm{atp}_{\mathrm{z13\_cell}} + 2 \, \mathrm{nadh}_{\mathrm{z13\_cell}}$ |  |
| $v_{\mathrm{LDH\_z13}}$ | `LDH_z13` | lactate dehydrogenase | $\mathrm{pyr}_{\mathrm{z13\_cell}} + \mathrm{nadh}_{\mathrm{z13\_cell}} \rightleftharpoons \mathrm{lac}_{\mathrm{z13\_cell}} + \mathrm{nad}_{\mathrm{z13\_cell}}$ |  |
| $v_{\mathrm{ATPU\_z13}}$ | `ATPU_z13` | ATP use | $\mathrm{atp}_{\mathrm{z13\_cell}} \longrightarrow \mathrm{adp}_{\mathrm{z13\_cell}}$ |  |
| $v_{\mathrm{TCA\_z13}}$ | `TCA_z13` | TCA cycle | $\mathrm{pyr}_{\mathrm{z13\_cell}} + 5 \, \mathrm{nad}_{\mathrm{z13\_cell}} \longrightarrow 5 \, \mathrm{nadh}_{\mathrm{z13\_cell}} + 3 \, \mathrm{co2}_{\mathrm{vas\_z13}}$ |  |
| $v_{\mathrm{OXPHOS\_z13}}$ | `OXPHOS_z13` | oxidative phosphorylation | $\mathrm{nadh}_{\mathrm{z13\_cell}} + 0.5 \, \mathrm{o2}_{\mathrm{z13\_cell}} + 3 \, \mathrm{adp}_{\mathrm{z13\_cell}} \longrightarrow \mathrm{nad}_{\mathrm{z13\_cell}} + 3 \, \mathrm{atp}_{\mathrm{z13\_cell}}$ |  |
| $v_{\mathrm{ROSP\_z13}}$ | `ROSP_z13` | ROS production | $\mathrm{nadh}_{\mathrm{z13\_cell}} + \mathrm{o2}_{\mathrm{z13\_cell}} \longrightarrow \mathrm{nad}_{\mathrm{z13\_cell}} + \mathrm{ros}_{\mathrm{z13\_cell}}$ |  |
| $v_{\mathrm{ROSDETOX\_z13}}$ | `ROSDETOX_z13` | ROS detoxification | $\mathrm{ros}_{\mathrm{z13\_cell}} + 2 \, \mathrm{gsh}_{\mathrm{z13\_cell}} \longrightarrow \mathrm{gssg}_{\mathrm{z13\_cell}}$ |  |
| $v_{\mathrm{GR\_z13}}$ | `GR_z13` | glutathione reductase | $\mathrm{gssg}_{\mathrm{z13\_cell}} + \mathrm{nadph}_{\mathrm{z13\_cell}} \longrightarrow 2 \, \mathrm{gsh}_{\mathrm{z13\_cell}} + \mathrm{nadp}_{\mathrm{z13\_cell}}$ |  |
| $v_{\mathrm{PPP\_z13}}$ | `PPP_z13` | pentose phosphate pathway | $\mathrm{glc}_{\mathrm{z13\_cell}} + 12 \, \mathrm{nadp}_{\mathrm{z13\_cell}} \longrightarrow 12 \, \mathrm{nadph}_{\mathrm{z13\_cell}} + 6 \, \mathrm{co2}_{\mathrm{vas\_z13}}$ |  |
| $v_{\mathrm{ALTD\_z13}}$ | `ALTD_z13` | ALT of dying cells | $\mathrm{alt}_{\mathrm{z13\_cell}} \longrightarrow \mathrm{alt}_{\mathrm{z13\_dead}}$ |  |
| $v_{\mathrm{ALTR\_z13}}$ | `ALTR_z13` | ALT release of necrotic cells | $\mathrm{alt}_{\mathrm{z13\_dead}} \longrightarrow \mathrm{alt}_{\mathrm{vas\_z13}}$ |  |
| $v_{\mathrm{ASTD\_z13}}$ | `ASTD_z13` | AST of dying cells | $\mathrm{ast}_{\mathrm{z13\_cell}} \longrightarrow \mathrm{ast}_{\mathrm{z13\_dead}}$ |  |
| $v_{\mathrm{ASTR\_z13}}$ | `ASTR_z13` | AST release of necrotic cells | $\mathrm{ast}_{\mathrm{z13\_dead}} \longrightarrow \mathrm{ast}_{\mathrm{vas\_z13}}$ |  |
| $v_{\mathrm{LDHD\_z13}}$ | `LDHD_z13` | LDH of dying cells | $\mathrm{ldh}_{\mathrm{z13\_cell}} \longrightarrow \mathrm{ldh}_{\mathrm{z13\_dead}}$ |  |
| $v_{\mathrm{LDHR\_z13}}$ | `LDHR_z13` | LDH release of necrotic cells | $\mathrm{ldh}_{\mathrm{z13\_dead}} \longrightarrow \mathrm{ldh}_{\mathrm{vas\_z13}}$ |  |
| $v_{\mathrm{KD\_z13}}$ | `KD_z13` | potassium of dying cells | $k_{\mathrm{z13\_cell}} \longrightarrow k_{\mathrm{z13\_dead}}$ |  |
| $v_{\mathrm{KR\_z13}}$ | `KR_z13` | potassium release of necrotic cells | $k_{\mathrm{z13\_dead}} \longrightarrow k_{\mathrm{vas\_z13}}$ |  |
| $v_{\mathrm{NTCP\_z13}}$ | `NTCP_z13` | uptake of bile acids into the cells | $\mathrm{tca}_{\mathrm{vas\_z13}} \longrightarrow \mathrm{bsc}_{\mathrm{z13\_cell}}$ |  |
| $v_{\mathrm{BSEP\_z13}}$ | `BSEP_z13` | secretion of bile salts into the bile | $\mathrm{bsc}_{\mathrm{z13\_cell}} \longrightarrow \varnothing$ | $\mathrm{atp}_{\mathrm{z13\_cell}}$ |
| $v_{\mathrm{REP\_z13}}$ | `REP_z13` | ATP use of the restoration | $\mathrm{atp}_{\mathrm{z13\_cell}} \longrightarrow \mathrm{adp}_{\mathrm{z13\_cell}}$ |  |
| $v_{\mathrm{SDH\_z13}}$ | `SDH_z13` | oxidation of the succinate of the ischemia | $\mathrm{suc}_{\mathrm{z13\_cell}} + 0.5 \, \mathrm{o2}_{\mathrm{z13\_cell}} \longrightarrow \varnothing$ |  |
| $v_{\mathrm{RET\_z13}}$ | `RET_z13` | ROS of the reverse electron transport | $\varnothing \longrightarrow \mathrm{ros}_{\mathrm{z13\_cell}}$ | $\mathrm{suc}_{\mathrm{z13\_cell}}, \mathrm{o2}_{\mathrm{z13\_cell}}$ |
| $v_{\mathrm{FAO\_z13}}$ | `FAO_z13` | beta-oxidation and ketogenesis of fatty acids | $\mathrm{fa}_{\mathrm{z13\_cell}} + 14 \, \mathrm{nad}_{\mathrm{z13\_cell}} \longrightarrow 14 \, \mathrm{nadh}_{\mathrm{z13\_cell}} + 4 \, h_{\mathrm{vas\_z13}}$ |  |
| $v_{\mathrm{DAMPR\_z13}}$ | `DAMPR_z13` | release of cytoplasmic HMGB1 into the sinusoid | $\mathrm{hmgb1c}_{\mathrm{z13\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z13}}$ |  |
| $v_{\mathrm{DAMPD\_z13}}$ | `DAMPD_z13` | release of the signal by dying cells | $\varnothing \longrightarrow \mathrm{damp}_{\mathrm{vas\_z13}}$ |  |
| $v_{\mathrm{HMGB1R\_z13}}$ | `HMGB1R_z13` | translocation of nuclear HMGB1 | $\mathrm{hmgb1}_{\mathrm{z13\_cell}} \longrightarrow \mathrm{hmgb1c}_{\mathrm{z13\_cell}}$ | $\mathrm{ros}_{\mathrm{z13\_cell}}$ |
| $v_{\mathrm{HMGB1D\_z13}}$ | `HMGB1D_z13` | release of the nuclear HMGB1 of dying cells | $\mathrm{hmgb1}_{\mathrm{z13\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z13}}$ |  |
| $v_{\mathrm{HMGB1CD\_z13}}$ | `HMGB1CD_z13` | release of the cytoplasmic HMGB1 of dying cells | $\mathrm{hmgb1c}_{\mathrm{z13\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z13}}$ |  |
| $v_{\mathrm{BUF\_z14}}$ | `BUF_z14` | bicarbonate buffer (ext) | $h_{\mathrm{vas\_z14}} + \mathrm{hco3}_{\mathrm{vas\_z14}} \rightleftharpoons \mathrm{co2}_{\mathrm{vas\_z14}}$ |  |
| $v_{\mathrm{GLCIM\_z14}}$ | `GLCIM_z14` | glucose import | $\mathrm{glc}_{\mathrm{vas\_z14}} \rightleftharpoons \mathrm{glc}_{\mathrm{z14\_cell}}$ |  |
| $v_{\mathrm{O2IM\_z14}}$ | `O2IM_z14` | oxygen import | $\mathrm{o2}_{\mathrm{vas\_z14}} \rightleftharpoons \mathrm{o2}_{\mathrm{z14\_cell}}$ |  |
| $v_{\mathrm{LACEX\_z14}}$ | `LACEX_z14` | lactate export with a proton | $\mathrm{lac}_{\mathrm{z14\_cell}} \rightleftharpoons \mathrm{lac}_{\mathrm{vas\_z14}} + h_{\mathrm{vas\_z14}}$ |  |
| $v_{\mathrm{GLGP\_z14}}$ | `GLGP_z14` | glycogenolysis | $\mathrm{glyc}_{\mathrm{z14\_cell}} \longrightarrow \mathrm{glc}_{\mathrm{z14\_cell}}$ |  |
| $v_{\mathrm{GLC2PYR\_z14}}$ | `GLC2PYR_z14` | glycolysis | $\mathrm{glc}_{\mathrm{z14\_cell}} + 2 \, \mathrm{adp}_{\mathrm{z14\_cell}} + 2 \, \mathrm{nad}_{\mathrm{z14\_cell}} \longrightarrow 2 \, \mathrm{pyr}_{\mathrm{z14\_cell}} + 2 \, \mathrm{atp}_{\mathrm{z14\_cell}} + 2 \, \mathrm{nadh}_{\mathrm{z14\_cell}}$ |  |
| $v_{\mathrm{LDH\_z14}}$ | `LDH_z14` | lactate dehydrogenase | $\mathrm{pyr}_{\mathrm{z14\_cell}} + \mathrm{nadh}_{\mathrm{z14\_cell}} \rightleftharpoons \mathrm{lac}_{\mathrm{z14\_cell}} + \mathrm{nad}_{\mathrm{z14\_cell}}$ |  |
| $v_{\mathrm{ATPU\_z14}}$ | `ATPU_z14` | ATP use | $\mathrm{atp}_{\mathrm{z14\_cell}} \longrightarrow \mathrm{adp}_{\mathrm{z14\_cell}}$ |  |
| $v_{\mathrm{TCA\_z14}}$ | `TCA_z14` | TCA cycle | $\mathrm{pyr}_{\mathrm{z14\_cell}} + 5 \, \mathrm{nad}_{\mathrm{z14\_cell}} \longrightarrow 5 \, \mathrm{nadh}_{\mathrm{z14\_cell}} + 3 \, \mathrm{co2}_{\mathrm{vas\_z14}}$ |  |
| $v_{\mathrm{OXPHOS\_z14}}$ | `OXPHOS_z14` | oxidative phosphorylation | $\mathrm{nadh}_{\mathrm{z14\_cell}} + 0.5 \, \mathrm{o2}_{\mathrm{z14\_cell}} + 3 \, \mathrm{adp}_{\mathrm{z14\_cell}} \longrightarrow \mathrm{nad}_{\mathrm{z14\_cell}} + 3 \, \mathrm{atp}_{\mathrm{z14\_cell}}$ |  |
| $v_{\mathrm{ROSP\_z14}}$ | `ROSP_z14` | ROS production | $\mathrm{nadh}_{\mathrm{z14\_cell}} + \mathrm{o2}_{\mathrm{z14\_cell}} \longrightarrow \mathrm{nad}_{\mathrm{z14\_cell}} + \mathrm{ros}_{\mathrm{z14\_cell}}$ |  |
| $v_{\mathrm{ROSDETOX\_z14}}$ | `ROSDETOX_z14` | ROS detoxification | $\mathrm{ros}_{\mathrm{z14\_cell}} + 2 \, \mathrm{gsh}_{\mathrm{z14\_cell}} \longrightarrow \mathrm{gssg}_{\mathrm{z14\_cell}}$ |  |
| $v_{\mathrm{GR\_z14}}$ | `GR_z14` | glutathione reductase | $\mathrm{gssg}_{\mathrm{z14\_cell}} + \mathrm{nadph}_{\mathrm{z14\_cell}} \longrightarrow 2 \, \mathrm{gsh}_{\mathrm{z14\_cell}} + \mathrm{nadp}_{\mathrm{z14\_cell}}$ |  |
| $v_{\mathrm{PPP\_z14}}$ | `PPP_z14` | pentose phosphate pathway | $\mathrm{glc}_{\mathrm{z14\_cell}} + 12 \, \mathrm{nadp}_{\mathrm{z14\_cell}} \longrightarrow 12 \, \mathrm{nadph}_{\mathrm{z14\_cell}} + 6 \, \mathrm{co2}_{\mathrm{vas\_z14}}$ |  |
| $v_{\mathrm{ALTD\_z14}}$ | `ALTD_z14` | ALT of dying cells | $\mathrm{alt}_{\mathrm{z14\_cell}} \longrightarrow \mathrm{alt}_{\mathrm{z14\_dead}}$ |  |
| $v_{\mathrm{ALTR\_z14}}$ | `ALTR_z14` | ALT release of necrotic cells | $\mathrm{alt}_{\mathrm{z14\_dead}} \longrightarrow \mathrm{alt}_{\mathrm{vas\_z14}}$ |  |
| $v_{\mathrm{ASTD\_z14}}$ | `ASTD_z14` | AST of dying cells | $\mathrm{ast}_{\mathrm{z14\_cell}} \longrightarrow \mathrm{ast}_{\mathrm{z14\_dead}}$ |  |
| $v_{\mathrm{ASTR\_z14}}$ | `ASTR_z14` | AST release of necrotic cells | $\mathrm{ast}_{\mathrm{z14\_dead}} \longrightarrow \mathrm{ast}_{\mathrm{vas\_z14}}$ |  |
| $v_{\mathrm{LDHD\_z14}}$ | `LDHD_z14` | LDH of dying cells | $\mathrm{ldh}_{\mathrm{z14\_cell}} \longrightarrow \mathrm{ldh}_{\mathrm{z14\_dead}}$ |  |
| $v_{\mathrm{LDHR\_z14}}$ | `LDHR_z14` | LDH release of necrotic cells | $\mathrm{ldh}_{\mathrm{z14\_dead}} \longrightarrow \mathrm{ldh}_{\mathrm{vas\_z14}}$ |  |
| $v_{\mathrm{KD\_z14}}$ | `KD_z14` | potassium of dying cells | $k_{\mathrm{z14\_cell}} \longrightarrow k_{\mathrm{z14\_dead}}$ |  |
| $v_{\mathrm{KR\_z14}}$ | `KR_z14` | potassium release of necrotic cells | $k_{\mathrm{z14\_dead}} \longrightarrow k_{\mathrm{vas\_z14}}$ |  |
| $v_{\mathrm{NTCP\_z14}}$ | `NTCP_z14` | uptake of bile acids into the cells | $\mathrm{tca}_{\mathrm{vas\_z14}} \longrightarrow \mathrm{bsc}_{\mathrm{z14\_cell}}$ |  |
| $v_{\mathrm{BSEP\_z14}}$ | `BSEP_z14` | secretion of bile salts into the bile | $\mathrm{bsc}_{\mathrm{z14\_cell}} \longrightarrow \varnothing$ | $\mathrm{atp}_{\mathrm{z14\_cell}}$ |
| $v_{\mathrm{REP\_z14}}$ | `REP_z14` | ATP use of the restoration | $\mathrm{atp}_{\mathrm{z14\_cell}} \longrightarrow \mathrm{adp}_{\mathrm{z14\_cell}}$ |  |
| $v_{\mathrm{SDH\_z14}}$ | `SDH_z14` | oxidation of the succinate of the ischemia | $\mathrm{suc}_{\mathrm{z14\_cell}} + 0.5 \, \mathrm{o2}_{\mathrm{z14\_cell}} \longrightarrow \varnothing$ |  |
| $v_{\mathrm{RET\_z14}}$ | `RET_z14` | ROS of the reverse electron transport | $\varnothing \longrightarrow \mathrm{ros}_{\mathrm{z14\_cell}}$ | $\mathrm{suc}_{\mathrm{z14\_cell}}, \mathrm{o2}_{\mathrm{z14\_cell}}$ |
| $v_{\mathrm{FAO\_z14}}$ | `FAO_z14` | beta-oxidation and ketogenesis of fatty acids | $\mathrm{fa}_{\mathrm{z14\_cell}} + 14 \, \mathrm{nad}_{\mathrm{z14\_cell}} \longrightarrow 14 \, \mathrm{nadh}_{\mathrm{z14\_cell}} + 4 \, h_{\mathrm{vas\_z14}}$ |  |
| $v_{\mathrm{DAMPR\_z14}}$ | `DAMPR_z14` | release of cytoplasmic HMGB1 into the sinusoid | $\mathrm{hmgb1c}_{\mathrm{z14\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z14}}$ |  |
| $v_{\mathrm{DAMPD\_z14}}$ | `DAMPD_z14` | release of the signal by dying cells | $\varnothing \longrightarrow \mathrm{damp}_{\mathrm{vas\_z14}}$ |  |
| $v_{\mathrm{HMGB1R\_z14}}$ | `HMGB1R_z14` | translocation of nuclear HMGB1 | $\mathrm{hmgb1}_{\mathrm{z14\_cell}} \longrightarrow \mathrm{hmgb1c}_{\mathrm{z14\_cell}}$ | $\mathrm{ros}_{\mathrm{z14\_cell}}$ |
| $v_{\mathrm{HMGB1D\_z14}}$ | `HMGB1D_z14` | release of the nuclear HMGB1 of dying cells | $\mathrm{hmgb1}_{\mathrm{z14\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z14}}$ |  |
| $v_{\mathrm{HMGB1CD\_z14}}$ | `HMGB1CD_z14` | release of the cytoplasmic HMGB1 of dying cells | $\mathrm{hmgb1c}_{\mathrm{z14\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z14}}$ |  |
| $v_{\mathrm{BUF\_z15}}$ | `BUF_z15` | bicarbonate buffer (ext) | $h_{\mathrm{vas\_z15}} + \mathrm{hco3}_{\mathrm{vas\_z15}} \rightleftharpoons \mathrm{co2}_{\mathrm{vas\_z15}}$ |  |
| $v_{\mathrm{GLCIM\_z15}}$ | `GLCIM_z15` | glucose import | $\mathrm{glc}_{\mathrm{vas\_z15}} \rightleftharpoons \mathrm{glc}_{\mathrm{z15\_cell}}$ |  |
| $v_{\mathrm{O2IM\_z15}}$ | `O2IM_z15` | oxygen import | $\mathrm{o2}_{\mathrm{vas\_z15}} \rightleftharpoons \mathrm{o2}_{\mathrm{z15\_cell}}$ |  |
| $v_{\mathrm{LACEX\_z15}}$ | `LACEX_z15` | lactate export with a proton | $\mathrm{lac}_{\mathrm{z15\_cell}} \rightleftharpoons \mathrm{lac}_{\mathrm{vas\_z15}} + h_{\mathrm{vas\_z15}}$ |  |
| $v_{\mathrm{GLGP\_z15}}$ | `GLGP_z15` | glycogenolysis | $\mathrm{glyc}_{\mathrm{z15\_cell}} \longrightarrow \mathrm{glc}_{\mathrm{z15\_cell}}$ |  |
| $v_{\mathrm{GLC2PYR\_z15}}$ | `GLC2PYR_z15` | glycolysis | $\mathrm{glc}_{\mathrm{z15\_cell}} + 2 \, \mathrm{adp}_{\mathrm{z15\_cell}} + 2 \, \mathrm{nad}_{\mathrm{z15\_cell}} \longrightarrow 2 \, \mathrm{pyr}_{\mathrm{z15\_cell}} + 2 \, \mathrm{atp}_{\mathrm{z15\_cell}} + 2 \, \mathrm{nadh}_{\mathrm{z15\_cell}}$ |  |
| $v_{\mathrm{LDH\_z15}}$ | `LDH_z15` | lactate dehydrogenase | $\mathrm{pyr}_{\mathrm{z15\_cell}} + \mathrm{nadh}_{\mathrm{z15\_cell}} \rightleftharpoons \mathrm{lac}_{\mathrm{z15\_cell}} + \mathrm{nad}_{\mathrm{z15\_cell}}$ |  |
| $v_{\mathrm{ATPU\_z15}}$ | `ATPU_z15` | ATP use | $\mathrm{atp}_{\mathrm{z15\_cell}} \longrightarrow \mathrm{adp}_{\mathrm{z15\_cell}}$ |  |
| $v_{\mathrm{TCA\_z15}}$ | `TCA_z15` | TCA cycle | $\mathrm{pyr}_{\mathrm{z15\_cell}} + 5 \, \mathrm{nad}_{\mathrm{z15\_cell}} \longrightarrow 5 \, \mathrm{nadh}_{\mathrm{z15\_cell}} + 3 \, \mathrm{co2}_{\mathrm{vas\_z15}}$ |  |
| $v_{\mathrm{OXPHOS\_z15}}$ | `OXPHOS_z15` | oxidative phosphorylation | $\mathrm{nadh}_{\mathrm{z15\_cell}} + 0.5 \, \mathrm{o2}_{\mathrm{z15\_cell}} + 3 \, \mathrm{adp}_{\mathrm{z15\_cell}} \longrightarrow \mathrm{nad}_{\mathrm{z15\_cell}} + 3 \, \mathrm{atp}_{\mathrm{z15\_cell}}$ |  |
| $v_{\mathrm{ROSP\_z15}}$ | `ROSP_z15` | ROS production | $\mathrm{nadh}_{\mathrm{z15\_cell}} + \mathrm{o2}_{\mathrm{z15\_cell}} \longrightarrow \mathrm{nad}_{\mathrm{z15\_cell}} + \mathrm{ros}_{\mathrm{z15\_cell}}$ |  |
| $v_{\mathrm{ROSDETOX\_z15}}$ | `ROSDETOX_z15` | ROS detoxification | $\mathrm{ros}_{\mathrm{z15\_cell}} + 2 \, \mathrm{gsh}_{\mathrm{z15\_cell}} \longrightarrow \mathrm{gssg}_{\mathrm{z15\_cell}}$ |  |
| $v_{\mathrm{GR\_z15}}$ | `GR_z15` | glutathione reductase | $\mathrm{gssg}_{\mathrm{z15\_cell}} + \mathrm{nadph}_{\mathrm{z15\_cell}} \longrightarrow 2 \, \mathrm{gsh}_{\mathrm{z15\_cell}} + \mathrm{nadp}_{\mathrm{z15\_cell}}$ |  |
| $v_{\mathrm{PPP\_z15}}$ | `PPP_z15` | pentose phosphate pathway | $\mathrm{glc}_{\mathrm{z15\_cell}} + 12 \, \mathrm{nadp}_{\mathrm{z15\_cell}} \longrightarrow 12 \, \mathrm{nadph}_{\mathrm{z15\_cell}} + 6 \, \mathrm{co2}_{\mathrm{vas\_z15}}$ |  |
| $v_{\mathrm{ALTD\_z15}}$ | `ALTD_z15` | ALT of dying cells | $\mathrm{alt}_{\mathrm{z15\_cell}} \longrightarrow \mathrm{alt}_{\mathrm{z15\_dead}}$ |  |
| $v_{\mathrm{ALTR\_z15}}$ | `ALTR_z15` | ALT release of necrotic cells | $\mathrm{alt}_{\mathrm{z15\_dead}} \longrightarrow \mathrm{alt}_{\mathrm{vas\_z15}}$ |  |
| $v_{\mathrm{ASTD\_z15}}$ | `ASTD_z15` | AST of dying cells | $\mathrm{ast}_{\mathrm{z15\_cell}} \longrightarrow \mathrm{ast}_{\mathrm{z15\_dead}}$ |  |
| $v_{\mathrm{ASTR\_z15}}$ | `ASTR_z15` | AST release of necrotic cells | $\mathrm{ast}_{\mathrm{z15\_dead}} \longrightarrow \mathrm{ast}_{\mathrm{vas\_z15}}$ |  |
| $v_{\mathrm{LDHD\_z15}}$ | `LDHD_z15` | LDH of dying cells | $\mathrm{ldh}_{\mathrm{z15\_cell}} \longrightarrow \mathrm{ldh}_{\mathrm{z15\_dead}}$ |  |
| $v_{\mathrm{LDHR\_z15}}$ | `LDHR_z15` | LDH release of necrotic cells | $\mathrm{ldh}_{\mathrm{z15\_dead}} \longrightarrow \mathrm{ldh}_{\mathrm{vas\_z15}}$ |  |
| $v_{\mathrm{KD\_z15}}$ | `KD_z15` | potassium of dying cells | $k_{\mathrm{z15\_cell}} \longrightarrow k_{\mathrm{z15\_dead}}$ |  |
| $v_{\mathrm{KR\_z15}}$ | `KR_z15` | potassium release of necrotic cells | $k_{\mathrm{z15\_dead}} \longrightarrow k_{\mathrm{vas\_z15}}$ |  |
| $v_{\mathrm{NTCP\_z15}}$ | `NTCP_z15` | uptake of bile acids into the cells | $\mathrm{tca}_{\mathrm{vas\_z15}} \longrightarrow \mathrm{bsc}_{\mathrm{z15\_cell}}$ |  |
| $v_{\mathrm{BSEP\_z15}}$ | `BSEP_z15` | secretion of bile salts into the bile | $\mathrm{bsc}_{\mathrm{z15\_cell}} \longrightarrow \varnothing$ | $\mathrm{atp}_{\mathrm{z15\_cell}}$ |
| $v_{\mathrm{REP\_z15}}$ | `REP_z15` | ATP use of the restoration | $\mathrm{atp}_{\mathrm{z15\_cell}} \longrightarrow \mathrm{adp}_{\mathrm{z15\_cell}}$ |  |
| $v_{\mathrm{SDH\_z15}}$ | `SDH_z15` | oxidation of the succinate of the ischemia | $\mathrm{suc}_{\mathrm{z15\_cell}} + 0.5 \, \mathrm{o2}_{\mathrm{z15\_cell}} \longrightarrow \varnothing$ |  |
| $v_{\mathrm{RET\_z15}}$ | `RET_z15` | ROS of the reverse electron transport | $\varnothing \longrightarrow \mathrm{ros}_{\mathrm{z15\_cell}}$ | $\mathrm{suc}_{\mathrm{z15\_cell}}, \mathrm{o2}_{\mathrm{z15\_cell}}$ |
| $v_{\mathrm{FAO\_z15}}$ | `FAO_z15` | beta-oxidation and ketogenesis of fatty acids | $\mathrm{fa}_{\mathrm{z15\_cell}} + 14 \, \mathrm{nad}_{\mathrm{z15\_cell}} \longrightarrow 14 \, \mathrm{nadh}_{\mathrm{z15\_cell}} + 4 \, h_{\mathrm{vas\_z15}}$ |  |
| $v_{\mathrm{DAMPR\_z15}}$ | `DAMPR_z15` | release of cytoplasmic HMGB1 into the sinusoid | $\mathrm{hmgb1c}_{\mathrm{z15\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z15}}$ |  |
| $v_{\mathrm{DAMPD\_z15}}$ | `DAMPD_z15` | release of the signal by dying cells | $\varnothing \longrightarrow \mathrm{damp}_{\mathrm{vas\_z15}}$ |  |
| $v_{\mathrm{HMGB1R\_z15}}$ | `HMGB1R_z15` | translocation of nuclear HMGB1 | $\mathrm{hmgb1}_{\mathrm{z15\_cell}} \longrightarrow \mathrm{hmgb1c}_{\mathrm{z15\_cell}}$ | $\mathrm{ros}_{\mathrm{z15\_cell}}$ |
| $v_{\mathrm{HMGB1D\_z15}}$ | `HMGB1D_z15` | release of the nuclear HMGB1 of dying cells | $\mathrm{hmgb1}_{\mathrm{z15\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z15}}$ |  |
| $v_{\mathrm{HMGB1CD\_z15}}$ | `HMGB1CD_z15` | release of the cytoplasmic HMGB1 of dying cells | $\mathrm{hmgb1c}_{\mathrm{z15\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z15}}$ |  |
| $v_{\mathrm{BUF\_z16}}$ | `BUF_z16` | bicarbonate buffer (ext) | $h_{\mathrm{vas\_z16}} + \mathrm{hco3}_{\mathrm{vas\_z16}} \rightleftharpoons \mathrm{co2}_{\mathrm{vas\_z16}}$ |  |
| $v_{\mathrm{GLCIM\_z16}}$ | `GLCIM_z16` | glucose import | $\mathrm{glc}_{\mathrm{vas\_z16}} \rightleftharpoons \mathrm{glc}_{\mathrm{z16\_cell}}$ |  |
| $v_{\mathrm{O2IM\_z16}}$ | `O2IM_z16` | oxygen import | $\mathrm{o2}_{\mathrm{vas\_z16}} \rightleftharpoons \mathrm{o2}_{\mathrm{z16\_cell}}$ |  |
| $v_{\mathrm{LACEX\_z16}}$ | `LACEX_z16` | lactate export with a proton | $\mathrm{lac}_{\mathrm{z16\_cell}} \rightleftharpoons \mathrm{lac}_{\mathrm{vas\_z16}} + h_{\mathrm{vas\_z16}}$ |  |
| $v_{\mathrm{GLGP\_z16}}$ | `GLGP_z16` | glycogenolysis | $\mathrm{glyc}_{\mathrm{z16\_cell}} \longrightarrow \mathrm{glc}_{\mathrm{z16\_cell}}$ |  |
| $v_{\mathrm{GLC2PYR\_z16}}$ | `GLC2PYR_z16` | glycolysis | $\mathrm{glc}_{\mathrm{z16\_cell}} + 2 \, \mathrm{adp}_{\mathrm{z16\_cell}} + 2 \, \mathrm{nad}_{\mathrm{z16\_cell}} \longrightarrow 2 \, \mathrm{pyr}_{\mathrm{z16\_cell}} + 2 \, \mathrm{atp}_{\mathrm{z16\_cell}} + 2 \, \mathrm{nadh}_{\mathrm{z16\_cell}}$ |  |
| $v_{\mathrm{LDH\_z16}}$ | `LDH_z16` | lactate dehydrogenase | $\mathrm{pyr}_{\mathrm{z16\_cell}} + \mathrm{nadh}_{\mathrm{z16\_cell}} \rightleftharpoons \mathrm{lac}_{\mathrm{z16\_cell}} + \mathrm{nad}_{\mathrm{z16\_cell}}$ |  |
| $v_{\mathrm{ATPU\_z16}}$ | `ATPU_z16` | ATP use | $\mathrm{atp}_{\mathrm{z16\_cell}} \longrightarrow \mathrm{adp}_{\mathrm{z16\_cell}}$ |  |
| $v_{\mathrm{TCA\_z16}}$ | `TCA_z16` | TCA cycle | $\mathrm{pyr}_{\mathrm{z16\_cell}} + 5 \, \mathrm{nad}_{\mathrm{z16\_cell}} \longrightarrow 5 \, \mathrm{nadh}_{\mathrm{z16\_cell}} + 3 \, \mathrm{co2}_{\mathrm{vas\_z16}}$ |  |
| $v_{\mathrm{OXPHOS\_z16}}$ | `OXPHOS_z16` | oxidative phosphorylation | $\mathrm{nadh}_{\mathrm{z16\_cell}} + 0.5 \, \mathrm{o2}_{\mathrm{z16\_cell}} + 3 \, \mathrm{adp}_{\mathrm{z16\_cell}} \longrightarrow \mathrm{nad}_{\mathrm{z16\_cell}} + 3 \, \mathrm{atp}_{\mathrm{z16\_cell}}$ |  |
| $v_{\mathrm{ROSP\_z16}}$ | `ROSP_z16` | ROS production | $\mathrm{nadh}_{\mathrm{z16\_cell}} + \mathrm{o2}_{\mathrm{z16\_cell}} \longrightarrow \mathrm{nad}_{\mathrm{z16\_cell}} + \mathrm{ros}_{\mathrm{z16\_cell}}$ |  |
| $v_{\mathrm{ROSDETOX\_z16}}$ | `ROSDETOX_z16` | ROS detoxification | $\mathrm{ros}_{\mathrm{z16\_cell}} + 2 \, \mathrm{gsh}_{\mathrm{z16\_cell}} \longrightarrow \mathrm{gssg}_{\mathrm{z16\_cell}}$ |  |
| $v_{\mathrm{GR\_z16}}$ | `GR_z16` | glutathione reductase | $\mathrm{gssg}_{\mathrm{z16\_cell}} + \mathrm{nadph}_{\mathrm{z16\_cell}} \longrightarrow 2 \, \mathrm{gsh}_{\mathrm{z16\_cell}} + \mathrm{nadp}_{\mathrm{z16\_cell}}$ |  |
| $v_{\mathrm{PPP\_z16}}$ | `PPP_z16` | pentose phosphate pathway | $\mathrm{glc}_{\mathrm{z16\_cell}} + 12 \, \mathrm{nadp}_{\mathrm{z16\_cell}} \longrightarrow 12 \, \mathrm{nadph}_{\mathrm{z16\_cell}} + 6 \, \mathrm{co2}_{\mathrm{vas\_z16}}$ |  |
| $v_{\mathrm{ALTD\_z16}}$ | `ALTD_z16` | ALT of dying cells | $\mathrm{alt}_{\mathrm{z16\_cell}} \longrightarrow \mathrm{alt}_{\mathrm{z16\_dead}}$ |  |
| $v_{\mathrm{ALTR\_z16}}$ | `ALTR_z16` | ALT release of necrotic cells | $\mathrm{alt}_{\mathrm{z16\_dead}} \longrightarrow \mathrm{alt}_{\mathrm{vas\_z16}}$ |  |
| $v_{\mathrm{ASTD\_z16}}$ | `ASTD_z16` | AST of dying cells | $\mathrm{ast}_{\mathrm{z16\_cell}} \longrightarrow \mathrm{ast}_{\mathrm{z16\_dead}}$ |  |
| $v_{\mathrm{ASTR\_z16}}$ | `ASTR_z16` | AST release of necrotic cells | $\mathrm{ast}_{\mathrm{z16\_dead}} \longrightarrow \mathrm{ast}_{\mathrm{vas\_z16}}$ |  |
| $v_{\mathrm{LDHD\_z16}}$ | `LDHD_z16` | LDH of dying cells | $\mathrm{ldh}_{\mathrm{z16\_cell}} \longrightarrow \mathrm{ldh}_{\mathrm{z16\_dead}}$ |  |
| $v_{\mathrm{LDHR\_z16}}$ | `LDHR_z16` | LDH release of necrotic cells | $\mathrm{ldh}_{\mathrm{z16\_dead}} \longrightarrow \mathrm{ldh}_{\mathrm{vas\_z16}}$ |  |
| $v_{\mathrm{KD\_z16}}$ | `KD_z16` | potassium of dying cells | $k_{\mathrm{z16\_cell}} \longrightarrow k_{\mathrm{z16\_dead}}$ |  |
| $v_{\mathrm{KR\_z16}}$ | `KR_z16` | potassium release of necrotic cells | $k_{\mathrm{z16\_dead}} \longrightarrow k_{\mathrm{vas\_z16}}$ |  |
| $v_{\mathrm{NTCP\_z16}}$ | `NTCP_z16` | uptake of bile acids into the cells | $\mathrm{tca}_{\mathrm{vas\_z16}} \longrightarrow \mathrm{bsc}_{\mathrm{z16\_cell}}$ |  |
| $v_{\mathrm{BSEP\_z16}}$ | `BSEP_z16` | secretion of bile salts into the bile | $\mathrm{bsc}_{\mathrm{z16\_cell}} \longrightarrow \varnothing$ | $\mathrm{atp}_{\mathrm{z16\_cell}}$ |
| $v_{\mathrm{REP\_z16}}$ | `REP_z16` | ATP use of the restoration | $\mathrm{atp}_{\mathrm{z16\_cell}} \longrightarrow \mathrm{adp}_{\mathrm{z16\_cell}}$ |  |
| $v_{\mathrm{SDH\_z16}}$ | `SDH_z16` | oxidation of the succinate of the ischemia | $\mathrm{suc}_{\mathrm{z16\_cell}} + 0.5 \, \mathrm{o2}_{\mathrm{z16\_cell}} \longrightarrow \varnothing$ |  |
| $v_{\mathrm{RET\_z16}}$ | `RET_z16` | ROS of the reverse electron transport | $\varnothing \longrightarrow \mathrm{ros}_{\mathrm{z16\_cell}}$ | $\mathrm{suc}_{\mathrm{z16\_cell}}, \mathrm{o2}_{\mathrm{z16\_cell}}$ |
| $v_{\mathrm{FAO\_z16}}$ | `FAO_z16` | beta-oxidation and ketogenesis of fatty acids | $\mathrm{fa}_{\mathrm{z16\_cell}} + 14 \, \mathrm{nad}_{\mathrm{z16\_cell}} \longrightarrow 14 \, \mathrm{nadh}_{\mathrm{z16\_cell}} + 4 \, h_{\mathrm{vas\_z16}}$ |  |
| $v_{\mathrm{DAMPR\_z16}}$ | `DAMPR_z16` | release of cytoplasmic HMGB1 into the sinusoid | $\mathrm{hmgb1c}_{\mathrm{z16\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z16}}$ |  |
| $v_{\mathrm{DAMPD\_z16}}$ | `DAMPD_z16` | release of the signal by dying cells | $\varnothing \longrightarrow \mathrm{damp}_{\mathrm{vas\_z16}}$ |  |
| $v_{\mathrm{HMGB1R\_z16}}$ | `HMGB1R_z16` | translocation of nuclear HMGB1 | $\mathrm{hmgb1}_{\mathrm{z16\_cell}} \longrightarrow \mathrm{hmgb1c}_{\mathrm{z16\_cell}}$ | $\mathrm{ros}_{\mathrm{z16\_cell}}$ |
| $v_{\mathrm{HMGB1D\_z16}}$ | `HMGB1D_z16` | release of the nuclear HMGB1 of dying cells | $\mathrm{hmgb1}_{\mathrm{z16\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z16}}$ |  |
| $v_{\mathrm{HMGB1CD\_z16}}$ | `HMGB1CD_z16` | release of the cytoplasmic HMGB1 of dying cells | $\mathrm{hmgb1c}_{\mathrm{z16\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z16}}$ |  |
| $v_{\mathrm{BUF\_z17}}$ | `BUF_z17` | bicarbonate buffer (ext) | $h_{\mathrm{vas\_z17}} + \mathrm{hco3}_{\mathrm{vas\_z17}} \rightleftharpoons \mathrm{co2}_{\mathrm{vas\_z17}}$ |  |
| $v_{\mathrm{GLCIM\_z17}}$ | `GLCIM_z17` | glucose import | $\mathrm{glc}_{\mathrm{vas\_z17}} \rightleftharpoons \mathrm{glc}_{\mathrm{z17\_cell}}$ |  |
| $v_{\mathrm{O2IM\_z17}}$ | `O2IM_z17` | oxygen import | $\mathrm{o2}_{\mathrm{vas\_z17}} \rightleftharpoons \mathrm{o2}_{\mathrm{z17\_cell}}$ |  |
| $v_{\mathrm{LACEX\_z17}}$ | `LACEX_z17` | lactate export with a proton | $\mathrm{lac}_{\mathrm{z17\_cell}} \rightleftharpoons \mathrm{lac}_{\mathrm{vas\_z17}} + h_{\mathrm{vas\_z17}}$ |  |
| $v_{\mathrm{GLGP\_z17}}$ | `GLGP_z17` | glycogenolysis | $\mathrm{glyc}_{\mathrm{z17\_cell}} \longrightarrow \mathrm{glc}_{\mathrm{z17\_cell}}$ |  |
| $v_{\mathrm{GLC2PYR\_z17}}$ | `GLC2PYR_z17` | glycolysis | $\mathrm{glc}_{\mathrm{z17\_cell}} + 2 \, \mathrm{adp}_{\mathrm{z17\_cell}} + 2 \, \mathrm{nad}_{\mathrm{z17\_cell}} \longrightarrow 2 \, \mathrm{pyr}_{\mathrm{z17\_cell}} + 2 \, \mathrm{atp}_{\mathrm{z17\_cell}} + 2 \, \mathrm{nadh}_{\mathrm{z17\_cell}}$ |  |
| $v_{\mathrm{LDH\_z17}}$ | `LDH_z17` | lactate dehydrogenase | $\mathrm{pyr}_{\mathrm{z17\_cell}} + \mathrm{nadh}_{\mathrm{z17\_cell}} \rightleftharpoons \mathrm{lac}_{\mathrm{z17\_cell}} + \mathrm{nad}_{\mathrm{z17\_cell}}$ |  |
| $v_{\mathrm{ATPU\_z17}}$ | `ATPU_z17` | ATP use | $\mathrm{atp}_{\mathrm{z17\_cell}} \longrightarrow \mathrm{adp}_{\mathrm{z17\_cell}}$ |  |
| $v_{\mathrm{TCA\_z17}}$ | `TCA_z17` | TCA cycle | $\mathrm{pyr}_{\mathrm{z17\_cell}} + 5 \, \mathrm{nad}_{\mathrm{z17\_cell}} \longrightarrow 5 \, \mathrm{nadh}_{\mathrm{z17\_cell}} + 3 \, \mathrm{co2}_{\mathrm{vas\_z17}}$ |  |
| $v_{\mathrm{OXPHOS\_z17}}$ | `OXPHOS_z17` | oxidative phosphorylation | $\mathrm{nadh}_{\mathrm{z17\_cell}} + 0.5 \, \mathrm{o2}_{\mathrm{z17\_cell}} + 3 \, \mathrm{adp}_{\mathrm{z17\_cell}} \longrightarrow \mathrm{nad}_{\mathrm{z17\_cell}} + 3 \, \mathrm{atp}_{\mathrm{z17\_cell}}$ |  |
| $v_{\mathrm{ROSP\_z17}}$ | `ROSP_z17` | ROS production | $\mathrm{nadh}_{\mathrm{z17\_cell}} + \mathrm{o2}_{\mathrm{z17\_cell}} \longrightarrow \mathrm{nad}_{\mathrm{z17\_cell}} + \mathrm{ros}_{\mathrm{z17\_cell}}$ |  |
| $v_{\mathrm{ROSDETOX\_z17}}$ | `ROSDETOX_z17` | ROS detoxification | $\mathrm{ros}_{\mathrm{z17\_cell}} + 2 \, \mathrm{gsh}_{\mathrm{z17\_cell}} \longrightarrow \mathrm{gssg}_{\mathrm{z17\_cell}}$ |  |
| $v_{\mathrm{GR\_z17}}$ | `GR_z17` | glutathione reductase | $\mathrm{gssg}_{\mathrm{z17\_cell}} + \mathrm{nadph}_{\mathrm{z17\_cell}} \longrightarrow 2 \, \mathrm{gsh}_{\mathrm{z17\_cell}} + \mathrm{nadp}_{\mathrm{z17\_cell}}$ |  |
| $v_{\mathrm{PPP\_z17}}$ | `PPP_z17` | pentose phosphate pathway | $\mathrm{glc}_{\mathrm{z17\_cell}} + 12 \, \mathrm{nadp}_{\mathrm{z17\_cell}} \longrightarrow 12 \, \mathrm{nadph}_{\mathrm{z17\_cell}} + 6 \, \mathrm{co2}_{\mathrm{vas\_z17}}$ |  |
| $v_{\mathrm{ALTD\_z17}}$ | `ALTD_z17` | ALT of dying cells | $\mathrm{alt}_{\mathrm{z17\_cell}} \longrightarrow \mathrm{alt}_{\mathrm{z17\_dead}}$ |  |
| $v_{\mathrm{ALTR\_z17}}$ | `ALTR_z17` | ALT release of necrotic cells | $\mathrm{alt}_{\mathrm{z17\_dead}} \longrightarrow \mathrm{alt}_{\mathrm{vas\_z17}}$ |  |
| $v_{\mathrm{ASTD\_z17}}$ | `ASTD_z17` | AST of dying cells | $\mathrm{ast}_{\mathrm{z17\_cell}} \longrightarrow \mathrm{ast}_{\mathrm{z17\_dead}}$ |  |
| $v_{\mathrm{ASTR\_z17}}$ | `ASTR_z17` | AST release of necrotic cells | $\mathrm{ast}_{\mathrm{z17\_dead}} \longrightarrow \mathrm{ast}_{\mathrm{vas\_z17}}$ |  |
| $v_{\mathrm{LDHD\_z17}}$ | `LDHD_z17` | LDH of dying cells | $\mathrm{ldh}_{\mathrm{z17\_cell}} \longrightarrow \mathrm{ldh}_{\mathrm{z17\_dead}}$ |  |
| $v_{\mathrm{LDHR\_z17}}$ | `LDHR_z17` | LDH release of necrotic cells | $\mathrm{ldh}_{\mathrm{z17\_dead}} \longrightarrow \mathrm{ldh}_{\mathrm{vas\_z17}}$ |  |
| $v_{\mathrm{KD\_z17}}$ | `KD_z17` | potassium of dying cells | $k_{\mathrm{z17\_cell}} \longrightarrow k_{\mathrm{z17\_dead}}$ |  |
| $v_{\mathrm{KR\_z17}}$ | `KR_z17` | potassium release of necrotic cells | $k_{\mathrm{z17\_dead}} \longrightarrow k_{\mathrm{vas\_z17}}$ |  |
| $v_{\mathrm{NTCP\_z17}}$ | `NTCP_z17` | uptake of bile acids into the cells | $\mathrm{tca}_{\mathrm{vas\_z17}} \longrightarrow \mathrm{bsc}_{\mathrm{z17\_cell}}$ |  |
| $v_{\mathrm{BSEP\_z17}}$ | `BSEP_z17` | secretion of bile salts into the bile | $\mathrm{bsc}_{\mathrm{z17\_cell}} \longrightarrow \varnothing$ | $\mathrm{atp}_{\mathrm{z17\_cell}}$ |
| $v_{\mathrm{REP\_z17}}$ | `REP_z17` | ATP use of the restoration | $\mathrm{atp}_{\mathrm{z17\_cell}} \longrightarrow \mathrm{adp}_{\mathrm{z17\_cell}}$ |  |
| $v_{\mathrm{SDH\_z17}}$ | `SDH_z17` | oxidation of the succinate of the ischemia | $\mathrm{suc}_{\mathrm{z17\_cell}} + 0.5 \, \mathrm{o2}_{\mathrm{z17\_cell}} \longrightarrow \varnothing$ |  |
| $v_{\mathrm{RET\_z17}}$ | `RET_z17` | ROS of the reverse electron transport | $\varnothing \longrightarrow \mathrm{ros}_{\mathrm{z17\_cell}}$ | $\mathrm{suc}_{\mathrm{z17\_cell}}, \mathrm{o2}_{\mathrm{z17\_cell}}$ |
| $v_{\mathrm{FAO\_z17}}$ | `FAO_z17` | beta-oxidation and ketogenesis of fatty acids | $\mathrm{fa}_{\mathrm{z17\_cell}} + 14 \, \mathrm{nad}_{\mathrm{z17\_cell}} \longrightarrow 14 \, \mathrm{nadh}_{\mathrm{z17\_cell}} + 4 \, h_{\mathrm{vas\_z17}}$ |  |
| $v_{\mathrm{DAMPR\_z17}}$ | `DAMPR_z17` | release of cytoplasmic HMGB1 into the sinusoid | $\mathrm{hmgb1c}_{\mathrm{z17\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z17}}$ |  |
| $v_{\mathrm{DAMPD\_z17}}$ | `DAMPD_z17` | release of the signal by dying cells | $\varnothing \longrightarrow \mathrm{damp}_{\mathrm{vas\_z17}}$ |  |
| $v_{\mathrm{HMGB1R\_z17}}$ | `HMGB1R_z17` | translocation of nuclear HMGB1 | $\mathrm{hmgb1}_{\mathrm{z17\_cell}} \longrightarrow \mathrm{hmgb1c}_{\mathrm{z17\_cell}}$ | $\mathrm{ros}_{\mathrm{z17\_cell}}$ |
| $v_{\mathrm{HMGB1D\_z17}}$ | `HMGB1D_z17` | release of the nuclear HMGB1 of dying cells | $\mathrm{hmgb1}_{\mathrm{z17\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z17}}$ |  |
| $v_{\mathrm{HMGB1CD\_z17}}$ | `HMGB1CD_z17` | release of the cytoplasmic HMGB1 of dying cells | $\mathrm{hmgb1c}_{\mathrm{z17\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z17}}$ |  |
| $v_{\mathrm{BUF\_z18}}$ | `BUF_z18` | bicarbonate buffer (ext) | $h_{\mathrm{vas\_z18}} + \mathrm{hco3}_{\mathrm{vas\_z18}} \rightleftharpoons \mathrm{co2}_{\mathrm{vas\_z18}}$ |  |
| $v_{\mathrm{GLCIM\_z18}}$ | `GLCIM_z18` | glucose import | $\mathrm{glc}_{\mathrm{vas\_z18}} \rightleftharpoons \mathrm{glc}_{\mathrm{z18\_cell}}$ |  |
| $v_{\mathrm{O2IM\_z18}}$ | `O2IM_z18` | oxygen import | $\mathrm{o2}_{\mathrm{vas\_z18}} \rightleftharpoons \mathrm{o2}_{\mathrm{z18\_cell}}$ |  |
| $v_{\mathrm{LACEX\_z18}}$ | `LACEX_z18` | lactate export with a proton | $\mathrm{lac}_{\mathrm{z18\_cell}} \rightleftharpoons \mathrm{lac}_{\mathrm{vas\_z18}} + h_{\mathrm{vas\_z18}}$ |  |
| $v_{\mathrm{GLGP\_z18}}$ | `GLGP_z18` | glycogenolysis | $\mathrm{glyc}_{\mathrm{z18\_cell}} \longrightarrow \mathrm{glc}_{\mathrm{z18\_cell}}$ |  |
| $v_{\mathrm{GLC2PYR\_z18}}$ | `GLC2PYR_z18` | glycolysis | $\mathrm{glc}_{\mathrm{z18\_cell}} + 2 \, \mathrm{adp}_{\mathrm{z18\_cell}} + 2 \, \mathrm{nad}_{\mathrm{z18\_cell}} \longrightarrow 2 \, \mathrm{pyr}_{\mathrm{z18\_cell}} + 2 \, \mathrm{atp}_{\mathrm{z18\_cell}} + 2 \, \mathrm{nadh}_{\mathrm{z18\_cell}}$ |  |
| $v_{\mathrm{LDH\_z18}}$ | `LDH_z18` | lactate dehydrogenase | $\mathrm{pyr}_{\mathrm{z18\_cell}} + \mathrm{nadh}_{\mathrm{z18\_cell}} \rightleftharpoons \mathrm{lac}_{\mathrm{z18\_cell}} + \mathrm{nad}_{\mathrm{z18\_cell}}$ |  |
| $v_{\mathrm{ATPU\_z18}}$ | `ATPU_z18` | ATP use | $\mathrm{atp}_{\mathrm{z18\_cell}} \longrightarrow \mathrm{adp}_{\mathrm{z18\_cell}}$ |  |
| $v_{\mathrm{TCA\_z18}}$ | `TCA_z18` | TCA cycle | $\mathrm{pyr}_{\mathrm{z18\_cell}} + 5 \, \mathrm{nad}_{\mathrm{z18\_cell}} \longrightarrow 5 \, \mathrm{nadh}_{\mathrm{z18\_cell}} + 3 \, \mathrm{co2}_{\mathrm{vas\_z18}}$ |  |
| $v_{\mathrm{OXPHOS\_z18}}$ | `OXPHOS_z18` | oxidative phosphorylation | $\mathrm{nadh}_{\mathrm{z18\_cell}} + 0.5 \, \mathrm{o2}_{\mathrm{z18\_cell}} + 3 \, \mathrm{adp}_{\mathrm{z18\_cell}} \longrightarrow \mathrm{nad}_{\mathrm{z18\_cell}} + 3 \, \mathrm{atp}_{\mathrm{z18\_cell}}$ |  |
| $v_{\mathrm{ROSP\_z18}}$ | `ROSP_z18` | ROS production | $\mathrm{nadh}_{\mathrm{z18\_cell}} + \mathrm{o2}_{\mathrm{z18\_cell}} \longrightarrow \mathrm{nad}_{\mathrm{z18\_cell}} + \mathrm{ros}_{\mathrm{z18\_cell}}$ |  |
| $v_{\mathrm{ROSDETOX\_z18}}$ | `ROSDETOX_z18` | ROS detoxification | $\mathrm{ros}_{\mathrm{z18\_cell}} + 2 \, \mathrm{gsh}_{\mathrm{z18\_cell}} \longrightarrow \mathrm{gssg}_{\mathrm{z18\_cell}}$ |  |
| $v_{\mathrm{GR\_z18}}$ | `GR_z18` | glutathione reductase | $\mathrm{gssg}_{\mathrm{z18\_cell}} + \mathrm{nadph}_{\mathrm{z18\_cell}} \longrightarrow 2 \, \mathrm{gsh}_{\mathrm{z18\_cell}} + \mathrm{nadp}_{\mathrm{z18\_cell}}$ |  |
| $v_{\mathrm{PPP\_z18}}$ | `PPP_z18` | pentose phosphate pathway | $\mathrm{glc}_{\mathrm{z18\_cell}} + 12 \, \mathrm{nadp}_{\mathrm{z18\_cell}} \longrightarrow 12 \, \mathrm{nadph}_{\mathrm{z18\_cell}} + 6 \, \mathrm{co2}_{\mathrm{vas\_z18}}$ |  |
| $v_{\mathrm{ALTD\_z18}}$ | `ALTD_z18` | ALT of dying cells | $\mathrm{alt}_{\mathrm{z18\_cell}} \longrightarrow \mathrm{alt}_{\mathrm{z18\_dead}}$ |  |
| $v_{\mathrm{ALTR\_z18}}$ | `ALTR_z18` | ALT release of necrotic cells | $\mathrm{alt}_{\mathrm{z18\_dead}} \longrightarrow \mathrm{alt}_{\mathrm{vas\_z18}}$ |  |
| $v_{\mathrm{ASTD\_z18}}$ | `ASTD_z18` | AST of dying cells | $\mathrm{ast}_{\mathrm{z18\_cell}} \longrightarrow \mathrm{ast}_{\mathrm{z18\_dead}}$ |  |
| $v_{\mathrm{ASTR\_z18}}$ | `ASTR_z18` | AST release of necrotic cells | $\mathrm{ast}_{\mathrm{z18\_dead}} \longrightarrow \mathrm{ast}_{\mathrm{vas\_z18}}$ |  |
| $v_{\mathrm{LDHD\_z18}}$ | `LDHD_z18` | LDH of dying cells | $\mathrm{ldh}_{\mathrm{z18\_cell}} \longrightarrow \mathrm{ldh}_{\mathrm{z18\_dead}}$ |  |
| $v_{\mathrm{LDHR\_z18}}$ | `LDHR_z18` | LDH release of necrotic cells | $\mathrm{ldh}_{\mathrm{z18\_dead}} \longrightarrow \mathrm{ldh}_{\mathrm{vas\_z18}}$ |  |
| $v_{\mathrm{KD\_z18}}$ | `KD_z18` | potassium of dying cells | $k_{\mathrm{z18\_cell}} \longrightarrow k_{\mathrm{z18\_dead}}$ |  |
| $v_{\mathrm{KR\_z18}}$ | `KR_z18` | potassium release of necrotic cells | $k_{\mathrm{z18\_dead}} \longrightarrow k_{\mathrm{vas\_z18}}$ |  |
| $v_{\mathrm{NTCP\_z18}}$ | `NTCP_z18` | uptake of bile acids into the cells | $\mathrm{tca}_{\mathrm{vas\_z18}} \longrightarrow \mathrm{bsc}_{\mathrm{z18\_cell}}$ |  |
| $v_{\mathrm{BSEP\_z18}}$ | `BSEP_z18` | secretion of bile salts into the bile | $\mathrm{bsc}_{\mathrm{z18\_cell}} \longrightarrow \varnothing$ | $\mathrm{atp}_{\mathrm{z18\_cell}}$ |
| $v_{\mathrm{REP\_z18}}$ | `REP_z18` | ATP use of the restoration | $\mathrm{atp}_{\mathrm{z18\_cell}} \longrightarrow \mathrm{adp}_{\mathrm{z18\_cell}}$ |  |
| $v_{\mathrm{SDH\_z18}}$ | `SDH_z18` | oxidation of the succinate of the ischemia | $\mathrm{suc}_{\mathrm{z18\_cell}} + 0.5 \, \mathrm{o2}_{\mathrm{z18\_cell}} \longrightarrow \varnothing$ |  |
| $v_{\mathrm{RET\_z18}}$ | `RET_z18` | ROS of the reverse electron transport | $\varnothing \longrightarrow \mathrm{ros}_{\mathrm{z18\_cell}}$ | $\mathrm{suc}_{\mathrm{z18\_cell}}, \mathrm{o2}_{\mathrm{z18\_cell}}$ |
| $v_{\mathrm{FAO\_z18}}$ | `FAO_z18` | beta-oxidation and ketogenesis of fatty acids | $\mathrm{fa}_{\mathrm{z18\_cell}} + 14 \, \mathrm{nad}_{\mathrm{z18\_cell}} \longrightarrow 14 \, \mathrm{nadh}_{\mathrm{z18\_cell}} + 4 \, h_{\mathrm{vas\_z18}}$ |  |
| $v_{\mathrm{DAMPR\_z18}}$ | `DAMPR_z18` | release of cytoplasmic HMGB1 into the sinusoid | $\mathrm{hmgb1c}_{\mathrm{z18\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z18}}$ |  |
| $v_{\mathrm{DAMPD\_z18}}$ | `DAMPD_z18` | release of the signal by dying cells | $\varnothing \longrightarrow \mathrm{damp}_{\mathrm{vas\_z18}}$ |  |
| $v_{\mathrm{HMGB1R\_z18}}$ | `HMGB1R_z18` | translocation of nuclear HMGB1 | $\mathrm{hmgb1}_{\mathrm{z18\_cell}} \longrightarrow \mathrm{hmgb1c}_{\mathrm{z18\_cell}}$ | $\mathrm{ros}_{\mathrm{z18\_cell}}$ |
| $v_{\mathrm{HMGB1D\_z18}}$ | `HMGB1D_z18` | release of the nuclear HMGB1 of dying cells | $\mathrm{hmgb1}_{\mathrm{z18\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z18}}$ |  |
| $v_{\mathrm{HMGB1CD\_z18}}$ | `HMGB1CD_z18` | release of the cytoplasmic HMGB1 of dying cells | $\mathrm{hmgb1c}_{\mathrm{z18\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z18}}$ |  |
| $v_{\mathrm{BUF\_z19}}$ | `BUF_z19` | bicarbonate buffer (ext) | $h_{\mathrm{vas\_z19}} + \mathrm{hco3}_{\mathrm{vas\_z19}} \rightleftharpoons \mathrm{co2}_{\mathrm{vas\_z19}}$ |  |
| $v_{\mathrm{GLCIM\_z19}}$ | `GLCIM_z19` | glucose import | $\mathrm{glc}_{\mathrm{vas\_z19}} \rightleftharpoons \mathrm{glc}_{\mathrm{z19\_cell}}$ |  |
| $v_{\mathrm{O2IM\_z19}}$ | `O2IM_z19` | oxygen import | $\mathrm{o2}_{\mathrm{vas\_z19}} \rightleftharpoons \mathrm{o2}_{\mathrm{z19\_cell}}$ |  |
| $v_{\mathrm{LACEX\_z19}}$ | `LACEX_z19` | lactate export with a proton | $\mathrm{lac}_{\mathrm{z19\_cell}} \rightleftharpoons \mathrm{lac}_{\mathrm{vas\_z19}} + h_{\mathrm{vas\_z19}}$ |  |
| $v_{\mathrm{GLGP\_z19}}$ | `GLGP_z19` | glycogenolysis | $\mathrm{glyc}_{\mathrm{z19\_cell}} \longrightarrow \mathrm{glc}_{\mathrm{z19\_cell}}$ |  |
| $v_{\mathrm{GLC2PYR\_z19}}$ | `GLC2PYR_z19` | glycolysis | $\mathrm{glc}_{\mathrm{z19\_cell}} + 2 \, \mathrm{adp}_{\mathrm{z19\_cell}} + 2 \, \mathrm{nad}_{\mathrm{z19\_cell}} \longrightarrow 2 \, \mathrm{pyr}_{\mathrm{z19\_cell}} + 2 \, \mathrm{atp}_{\mathrm{z19\_cell}} + 2 \, \mathrm{nadh}_{\mathrm{z19\_cell}}$ |  |
| $v_{\mathrm{LDH\_z19}}$ | `LDH_z19` | lactate dehydrogenase | $\mathrm{pyr}_{\mathrm{z19\_cell}} + \mathrm{nadh}_{\mathrm{z19\_cell}} \rightleftharpoons \mathrm{lac}_{\mathrm{z19\_cell}} + \mathrm{nad}_{\mathrm{z19\_cell}}$ |  |
| $v_{\mathrm{ATPU\_z19}}$ | `ATPU_z19` | ATP use | $\mathrm{atp}_{\mathrm{z19\_cell}} \longrightarrow \mathrm{adp}_{\mathrm{z19\_cell}}$ |  |
| $v_{\mathrm{TCA\_z19}}$ | `TCA_z19` | TCA cycle | $\mathrm{pyr}_{\mathrm{z19\_cell}} + 5 \, \mathrm{nad}_{\mathrm{z19\_cell}} \longrightarrow 5 \, \mathrm{nadh}_{\mathrm{z19\_cell}} + 3 \, \mathrm{co2}_{\mathrm{vas\_z19}}$ |  |
| $v_{\mathrm{OXPHOS\_z19}}$ | `OXPHOS_z19` | oxidative phosphorylation | $\mathrm{nadh}_{\mathrm{z19\_cell}} + 0.5 \, \mathrm{o2}_{\mathrm{z19\_cell}} + 3 \, \mathrm{adp}_{\mathrm{z19\_cell}} \longrightarrow \mathrm{nad}_{\mathrm{z19\_cell}} + 3 \, \mathrm{atp}_{\mathrm{z19\_cell}}$ |  |
| $v_{\mathrm{ROSP\_z19}}$ | `ROSP_z19` | ROS production | $\mathrm{nadh}_{\mathrm{z19\_cell}} + \mathrm{o2}_{\mathrm{z19\_cell}} \longrightarrow \mathrm{nad}_{\mathrm{z19\_cell}} + \mathrm{ros}_{\mathrm{z19\_cell}}$ |  |
| $v_{\mathrm{ROSDETOX\_z19}}$ | `ROSDETOX_z19` | ROS detoxification | $\mathrm{ros}_{\mathrm{z19\_cell}} + 2 \, \mathrm{gsh}_{\mathrm{z19\_cell}} \longrightarrow \mathrm{gssg}_{\mathrm{z19\_cell}}$ |  |
| $v_{\mathrm{GR\_z19}}$ | `GR_z19` | glutathione reductase | $\mathrm{gssg}_{\mathrm{z19\_cell}} + \mathrm{nadph}_{\mathrm{z19\_cell}} \longrightarrow 2 \, \mathrm{gsh}_{\mathrm{z19\_cell}} + \mathrm{nadp}_{\mathrm{z19\_cell}}$ |  |
| $v_{\mathrm{PPP\_z19}}$ | `PPP_z19` | pentose phosphate pathway | $\mathrm{glc}_{\mathrm{z19\_cell}} + 12 \, \mathrm{nadp}_{\mathrm{z19\_cell}} \longrightarrow 12 \, \mathrm{nadph}_{\mathrm{z19\_cell}} + 6 \, \mathrm{co2}_{\mathrm{vas\_z19}}$ |  |
| $v_{\mathrm{ALTD\_z19}}$ | `ALTD_z19` | ALT of dying cells | $\mathrm{alt}_{\mathrm{z19\_cell}} \longrightarrow \mathrm{alt}_{\mathrm{z19\_dead}}$ |  |
| $v_{\mathrm{ALTR\_z19}}$ | `ALTR_z19` | ALT release of necrotic cells | $\mathrm{alt}_{\mathrm{z19\_dead}} \longrightarrow \mathrm{alt}_{\mathrm{vas\_z19}}$ |  |
| $v_{\mathrm{ASTD\_z19}}$ | `ASTD_z19` | AST of dying cells | $\mathrm{ast}_{\mathrm{z19\_cell}} \longrightarrow \mathrm{ast}_{\mathrm{z19\_dead}}$ |  |
| $v_{\mathrm{ASTR\_z19}}$ | `ASTR_z19` | AST release of necrotic cells | $\mathrm{ast}_{\mathrm{z19\_dead}} \longrightarrow \mathrm{ast}_{\mathrm{vas\_z19}}$ |  |
| $v_{\mathrm{LDHD\_z19}}$ | `LDHD_z19` | LDH of dying cells | $\mathrm{ldh}_{\mathrm{z19\_cell}} \longrightarrow \mathrm{ldh}_{\mathrm{z19\_dead}}$ |  |
| $v_{\mathrm{LDHR\_z19}}$ | `LDHR_z19` | LDH release of necrotic cells | $\mathrm{ldh}_{\mathrm{z19\_dead}} \longrightarrow \mathrm{ldh}_{\mathrm{vas\_z19}}$ |  |
| $v_{\mathrm{KD\_z19}}$ | `KD_z19` | potassium of dying cells | $k_{\mathrm{z19\_cell}} \longrightarrow k_{\mathrm{z19\_dead}}$ |  |
| $v_{\mathrm{KR\_z19}}$ | `KR_z19` | potassium release of necrotic cells | $k_{\mathrm{z19\_dead}} \longrightarrow k_{\mathrm{vas\_z19}}$ |  |
| $v_{\mathrm{NTCP\_z19}}$ | `NTCP_z19` | uptake of bile acids into the cells | $\mathrm{tca}_{\mathrm{vas\_z19}} \longrightarrow \mathrm{bsc}_{\mathrm{z19\_cell}}$ |  |
| $v_{\mathrm{BSEP\_z19}}$ | `BSEP_z19` | secretion of bile salts into the bile | $\mathrm{bsc}_{\mathrm{z19\_cell}} \longrightarrow \varnothing$ | $\mathrm{atp}_{\mathrm{z19\_cell}}$ |
| $v_{\mathrm{REP\_z19}}$ | `REP_z19` | ATP use of the restoration | $\mathrm{atp}_{\mathrm{z19\_cell}} \longrightarrow \mathrm{adp}_{\mathrm{z19\_cell}}$ |  |
| $v_{\mathrm{SDH\_z19}}$ | `SDH_z19` | oxidation of the succinate of the ischemia | $\mathrm{suc}_{\mathrm{z19\_cell}} + 0.5 \, \mathrm{o2}_{\mathrm{z19\_cell}} \longrightarrow \varnothing$ |  |
| $v_{\mathrm{RET\_z19}}$ | `RET_z19` | ROS of the reverse electron transport | $\varnothing \longrightarrow \mathrm{ros}_{\mathrm{z19\_cell}}$ | $\mathrm{suc}_{\mathrm{z19\_cell}}, \mathrm{o2}_{\mathrm{z19\_cell}}$ |
| $v_{\mathrm{FAO\_z19}}$ | `FAO_z19` | beta-oxidation and ketogenesis of fatty acids | $\mathrm{fa}_{\mathrm{z19\_cell}} + 14 \, \mathrm{nad}_{\mathrm{z19\_cell}} \longrightarrow 14 \, \mathrm{nadh}_{\mathrm{z19\_cell}} + 4 \, h_{\mathrm{vas\_z19}}$ |  |
| $v_{\mathrm{DAMPR\_z19}}$ | `DAMPR_z19` | release of cytoplasmic HMGB1 into the sinusoid | $\mathrm{hmgb1c}_{\mathrm{z19\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z19}}$ |  |
| $v_{\mathrm{DAMPD\_z19}}$ | `DAMPD_z19` | release of the signal by dying cells | $\varnothing \longrightarrow \mathrm{damp}_{\mathrm{vas\_z19}}$ |  |
| $v_{\mathrm{HMGB1R\_z19}}$ | `HMGB1R_z19` | translocation of nuclear HMGB1 | $\mathrm{hmgb1}_{\mathrm{z19\_cell}} \longrightarrow \mathrm{hmgb1c}_{\mathrm{z19\_cell}}$ | $\mathrm{ros}_{\mathrm{z19\_cell}}$ |
| $v_{\mathrm{HMGB1D\_z19}}$ | `HMGB1D_z19` | release of the nuclear HMGB1 of dying cells | $\mathrm{hmgb1}_{\mathrm{z19\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z19}}$ |  |
| $v_{\mathrm{HMGB1CD\_z19}}$ | `HMGB1CD_z19` | release of the cytoplasmic HMGB1 of dying cells | $\mathrm{hmgb1c}_{\mathrm{z19\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z19}}$ |  |
| $v_{\mathrm{BUF\_z20}}$ | `BUF_z20` | bicarbonate buffer (ext) | $h_{\mathrm{vas\_z20}} + \mathrm{hco3}_{\mathrm{vas\_z20}} \rightleftharpoons \mathrm{co2}_{\mathrm{vas\_z20}}$ |  |
| $v_{\mathrm{GLCIM\_z20}}$ | `GLCIM_z20` | glucose import | $\mathrm{glc}_{\mathrm{vas\_z20}} \rightleftharpoons \mathrm{glc}_{\mathrm{z20\_cell}}$ |  |
| $v_{\mathrm{O2IM\_z20}}$ | `O2IM_z20` | oxygen import | $\mathrm{o2}_{\mathrm{vas\_z20}} \rightleftharpoons \mathrm{o2}_{\mathrm{z20\_cell}}$ |  |
| $v_{\mathrm{LACEX\_z20}}$ | `LACEX_z20` | lactate export with a proton | $\mathrm{lac}_{\mathrm{z20\_cell}} \rightleftharpoons \mathrm{lac}_{\mathrm{vas\_z20}} + h_{\mathrm{vas\_z20}}$ |  |
| $v_{\mathrm{GLGP\_z20}}$ | `GLGP_z20` | glycogenolysis | $\mathrm{glyc}_{\mathrm{z20\_cell}} \longrightarrow \mathrm{glc}_{\mathrm{z20\_cell}}$ |  |
| $v_{\mathrm{GLC2PYR\_z20}}$ | `GLC2PYR_z20` | glycolysis | $\mathrm{glc}_{\mathrm{z20\_cell}} + 2 \, \mathrm{adp}_{\mathrm{z20\_cell}} + 2 \, \mathrm{nad}_{\mathrm{z20\_cell}} \longrightarrow 2 \, \mathrm{pyr}_{\mathrm{z20\_cell}} + 2 \, \mathrm{atp}_{\mathrm{z20\_cell}} + 2 \, \mathrm{nadh}_{\mathrm{z20\_cell}}$ |  |
| $v_{\mathrm{LDH\_z20}}$ | `LDH_z20` | lactate dehydrogenase | $\mathrm{pyr}_{\mathrm{z20\_cell}} + \mathrm{nadh}_{\mathrm{z20\_cell}} \rightleftharpoons \mathrm{lac}_{\mathrm{z20\_cell}} + \mathrm{nad}_{\mathrm{z20\_cell}}$ |  |
| $v_{\mathrm{ATPU\_z20}}$ | `ATPU_z20` | ATP use | $\mathrm{atp}_{\mathrm{z20\_cell}} \longrightarrow \mathrm{adp}_{\mathrm{z20\_cell}}$ |  |
| $v_{\mathrm{TCA\_z20}}$ | `TCA_z20` | TCA cycle | $\mathrm{pyr}_{\mathrm{z20\_cell}} + 5 \, \mathrm{nad}_{\mathrm{z20\_cell}} \longrightarrow 5 \, \mathrm{nadh}_{\mathrm{z20\_cell}} + 3 \, \mathrm{co2}_{\mathrm{vas\_z20}}$ |  |
| $v_{\mathrm{OXPHOS\_z20}}$ | `OXPHOS_z20` | oxidative phosphorylation | $\mathrm{nadh}_{\mathrm{z20\_cell}} + 0.5 \, \mathrm{o2}_{\mathrm{z20\_cell}} + 3 \, \mathrm{adp}_{\mathrm{z20\_cell}} \longrightarrow \mathrm{nad}_{\mathrm{z20\_cell}} + 3 \, \mathrm{atp}_{\mathrm{z20\_cell}}$ |  |
| $v_{\mathrm{ROSP\_z20}}$ | `ROSP_z20` | ROS production | $\mathrm{nadh}_{\mathrm{z20\_cell}} + \mathrm{o2}_{\mathrm{z20\_cell}} \longrightarrow \mathrm{nad}_{\mathrm{z20\_cell}} + \mathrm{ros}_{\mathrm{z20\_cell}}$ |  |
| $v_{\mathrm{ROSDETOX\_z20}}$ | `ROSDETOX_z20` | ROS detoxification | $\mathrm{ros}_{\mathrm{z20\_cell}} + 2 \, \mathrm{gsh}_{\mathrm{z20\_cell}} \longrightarrow \mathrm{gssg}_{\mathrm{z20\_cell}}$ |  |
| $v_{\mathrm{GR\_z20}}$ | `GR_z20` | glutathione reductase | $\mathrm{gssg}_{\mathrm{z20\_cell}} + \mathrm{nadph}_{\mathrm{z20\_cell}} \longrightarrow 2 \, \mathrm{gsh}_{\mathrm{z20\_cell}} + \mathrm{nadp}_{\mathrm{z20\_cell}}$ |  |
| $v_{\mathrm{PPP\_z20}}$ | `PPP_z20` | pentose phosphate pathway | $\mathrm{glc}_{\mathrm{z20\_cell}} + 12 \, \mathrm{nadp}_{\mathrm{z20\_cell}} \longrightarrow 12 \, \mathrm{nadph}_{\mathrm{z20\_cell}} + 6 \, \mathrm{co2}_{\mathrm{vas\_z20}}$ |  |
| $v_{\mathrm{ALTD\_z20}}$ | `ALTD_z20` | ALT of dying cells | $\mathrm{alt}_{\mathrm{z20\_cell}} \longrightarrow \mathrm{alt}_{\mathrm{z20\_dead}}$ |  |
| $v_{\mathrm{ALTR\_z20}}$ | `ALTR_z20` | ALT release of necrotic cells | $\mathrm{alt}_{\mathrm{z20\_dead}} \longrightarrow \mathrm{alt}_{\mathrm{vas\_z20}}$ |  |
| $v_{\mathrm{ASTD\_z20}}$ | `ASTD_z20` | AST of dying cells | $\mathrm{ast}_{\mathrm{z20\_cell}} \longrightarrow \mathrm{ast}_{\mathrm{z20\_dead}}$ |  |
| $v_{\mathrm{ASTR\_z20}}$ | `ASTR_z20` | AST release of necrotic cells | $\mathrm{ast}_{\mathrm{z20\_dead}} \longrightarrow \mathrm{ast}_{\mathrm{vas\_z20}}$ |  |
| $v_{\mathrm{LDHD\_z20}}$ | `LDHD_z20` | LDH of dying cells | $\mathrm{ldh}_{\mathrm{z20\_cell}} \longrightarrow \mathrm{ldh}_{\mathrm{z20\_dead}}$ |  |
| $v_{\mathrm{LDHR\_z20}}$ | `LDHR_z20` | LDH release of necrotic cells | $\mathrm{ldh}_{\mathrm{z20\_dead}} \longrightarrow \mathrm{ldh}_{\mathrm{vas\_z20}}$ |  |
| $v_{\mathrm{KD\_z20}}$ | `KD_z20` | potassium of dying cells | $k_{\mathrm{z20\_cell}} \longrightarrow k_{\mathrm{z20\_dead}}$ |  |
| $v_{\mathrm{KR\_z20}}$ | `KR_z20` | potassium release of necrotic cells | $k_{\mathrm{z20\_dead}} \longrightarrow k_{\mathrm{vas\_z20}}$ |  |
| $v_{\mathrm{NTCP\_z20}}$ | `NTCP_z20` | uptake of bile acids into the cells | $\mathrm{tca}_{\mathrm{vas\_z20}} \longrightarrow \mathrm{bsc}_{\mathrm{z20\_cell}}$ |  |
| $v_{\mathrm{BSEP\_z20}}$ | `BSEP_z20` | secretion of bile salts into the bile | $\mathrm{bsc}_{\mathrm{z20\_cell}} \longrightarrow \varnothing$ | $\mathrm{atp}_{\mathrm{z20\_cell}}$ |
| $v_{\mathrm{REP\_z20}}$ | `REP_z20` | ATP use of the restoration | $\mathrm{atp}_{\mathrm{z20\_cell}} \longrightarrow \mathrm{adp}_{\mathrm{z20\_cell}}$ |  |
| $v_{\mathrm{SDH\_z20}}$ | `SDH_z20` | oxidation of the succinate of the ischemia | $\mathrm{suc}_{\mathrm{z20\_cell}} + 0.5 \, \mathrm{o2}_{\mathrm{z20\_cell}} \longrightarrow \varnothing$ |  |
| $v_{\mathrm{RET\_z20}}$ | `RET_z20` | ROS of the reverse electron transport | $\varnothing \longrightarrow \mathrm{ros}_{\mathrm{z20\_cell}}$ | $\mathrm{suc}_{\mathrm{z20\_cell}}, \mathrm{o2}_{\mathrm{z20\_cell}}$ |
| $v_{\mathrm{FAO\_z20}}$ | `FAO_z20` | beta-oxidation and ketogenesis of fatty acids | $\mathrm{fa}_{\mathrm{z20\_cell}} + 14 \, \mathrm{nad}_{\mathrm{z20\_cell}} \longrightarrow 14 \, \mathrm{nadh}_{\mathrm{z20\_cell}} + 4 \, h_{\mathrm{vas\_z20}}$ |  |
| $v_{\mathrm{DAMPR\_z20}}$ | `DAMPR_z20` | release of cytoplasmic HMGB1 into the sinusoid | $\mathrm{hmgb1c}_{\mathrm{z20\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z20}}$ |  |
| $v_{\mathrm{DAMPD\_z20}}$ | `DAMPD_z20` | release of the signal by dying cells | $\varnothing \longrightarrow \mathrm{damp}_{\mathrm{vas\_z20}}$ |  |
| $v_{\mathrm{HMGB1R\_z20}}$ | `HMGB1R_z20` | translocation of nuclear HMGB1 | $\mathrm{hmgb1}_{\mathrm{z20\_cell}} \longrightarrow \mathrm{hmgb1c}_{\mathrm{z20\_cell}}$ | $\mathrm{ros}_{\mathrm{z20\_cell}}$ |
| $v_{\mathrm{HMGB1D\_z20}}$ | `HMGB1D_z20` | release of the nuclear HMGB1 of dying cells | $\mathrm{hmgb1}_{\mathrm{z20\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z20}}$ |  |
| $v_{\mathrm{HMGB1CD\_z20}}$ | `HMGB1CD_z20` | release of the cytoplasmic HMGB1 of dying cells | $\mathrm{hmgb1c}_{\mathrm{z20\_cell}} \longrightarrow \mathrm{damp}_{\mathrm{vas\_z20}}$ |  |

The rates of the reactions are:

$$
\begin{aligned}
v_{\mathrm{BUF\_res}} &= V_{\mathrm{res}} \cdot k_{\mathrm{co2}} \cdot \mathopen{}\left(\frac{h_{\mathrm{res}} \cdot \mathrm{hco3}_{\mathrm{res}}}{\mathrm{Ka}_{\mathrm{hco3}}} - \mathrm{co2}_{\mathrm{res}}\right) \\[1ex]
v_{\mathrm{BUF\_in}} &= V_{\mathrm{in}} \cdot k_{\mathrm{co2}} \cdot \mathopen{}\left(\frac{h_{\mathrm{in}} \cdot \mathrm{hco3}_{\mathrm{in}}}{\mathrm{Ka}_{\mathrm{hco3}}} - \mathrm{co2}_{\mathrm{in}}\right) \\[1ex]
v_{\mathrm{BUF\_out}} &= V_{\mathrm{out}} \cdot k_{\mathrm{co2}} \cdot \mathopen{}\left(\frac{h_{\mathrm{out}} \cdot \mathrm{hco3}_{\mathrm{out}}}{\mathrm{Ka}_{\mathrm{hco3}}} - \mathrm{co2}_{\mathrm{out}}\right) \\[1ex]
v_{\mathrm{OXY\_in}} &= k_{\mathrm{oxy}} \cdot V_{\mathrm{in}} \cdot \mathopen{}\left(\alpha_{\mathrm{o2}} \cdot \mathrm{pO2}_{\mathrm{target}} - \mathrm{o2}_{\mathrm{in}}\right) \\[1ex]
v_{\mathrm{OXY\_co2\_in}} &= k_{\mathrm{oxy\_co2}} \cdot V_{\mathrm{in}} \cdot \mathopen{}\left(\mathrm{co2}_{\mathrm{in}} - \alpha_{\mathrm{co2}} \cdot \mathrm{pCO2}_{\mathrm{gas}}\right) \\[1ex]
v_{\mathrm{FLOW\_glc\_vas\_z1\_vas\_z2}} &= Q_{\mathrm{li}} \cdot \mathrm{glc}_{\mathrm{vas\_z1}} \\[1ex]
v_{\mathrm{FLOW\_glc\_vas\_z2\_vas\_z3}} &= Q_{\mathrm{li}} \cdot \mathrm{glc}_{\mathrm{vas\_z2}} \\[1ex]
v_{\mathrm{FLOW\_glc\_vas\_z3\_vas\_z4}} &= Q_{\mathrm{li}} \cdot \mathrm{glc}_{\mathrm{vas\_z3}} \\[1ex]
v_{\mathrm{FLOW\_glc\_vas\_z4\_vas\_z5}} &= Q_{\mathrm{li}} \cdot \mathrm{glc}_{\mathrm{vas\_z4}} \\[1ex]
v_{\mathrm{FLOW\_glc\_vas\_z5\_vas\_z6}} &= Q_{\mathrm{li}} \cdot \mathrm{glc}_{\mathrm{vas\_z5}} \\[1ex]
v_{\mathrm{FLOW\_glc\_vas\_z6\_vas\_z7}} &= Q_{\mathrm{li}} \cdot \mathrm{glc}_{\mathrm{vas\_z6}} \\[1ex]
v_{\mathrm{FLOW\_glc\_vas\_z7\_vas\_z8}} &= Q_{\mathrm{li}} \cdot \mathrm{glc}_{\mathrm{vas\_z7}} \\[1ex]
v_{\mathrm{FLOW\_glc\_vas\_z8\_vas\_z9}} &= Q_{\mathrm{li}} \cdot \mathrm{glc}_{\mathrm{vas\_z8}} \\[1ex]
v_{\mathrm{FLOW\_glc\_vas\_z9\_vas\_z10}} &= Q_{\mathrm{li}} \cdot \mathrm{glc}_{\mathrm{vas\_z9}} \\[1ex]
v_{\mathrm{FLOW\_glc\_vas\_z10\_vas\_z11}} &= Q_{\mathrm{li}} \cdot \mathrm{glc}_{\mathrm{vas\_z10}} \\[1ex]
v_{\mathrm{FLOW\_glc\_vas\_z11\_vas\_z12}} &= Q_{\mathrm{li}} \cdot \mathrm{glc}_{\mathrm{vas\_z11}} \\[1ex]
v_{\mathrm{FLOW\_glc\_vas\_z12\_vas\_z13}} &= Q_{\mathrm{li}} \cdot \mathrm{glc}_{\mathrm{vas\_z12}} \\[1ex]
v_{\mathrm{FLOW\_glc\_vas\_z13\_vas\_z14}} &= Q_{\mathrm{li}} \cdot \mathrm{glc}_{\mathrm{vas\_z13}} \\[1ex]
v_{\mathrm{FLOW\_glc\_vas\_z14\_vas\_z15}} &= Q_{\mathrm{li}} \cdot \mathrm{glc}_{\mathrm{vas\_z14}} \\[1ex]
v_{\mathrm{FLOW\_glc\_vas\_z15\_vas\_z16}} &= Q_{\mathrm{li}} \cdot \mathrm{glc}_{\mathrm{vas\_z15}} \\[1ex]
v_{\mathrm{FLOW\_glc\_vas\_z16\_vas\_z17}} &= Q_{\mathrm{li}} \cdot \mathrm{glc}_{\mathrm{vas\_z16}} \\[1ex]
v_{\mathrm{FLOW\_glc\_vas\_z17\_vas\_z18}} &= Q_{\mathrm{li}} \cdot \mathrm{glc}_{\mathrm{vas\_z17}} \\[1ex]
v_{\mathrm{FLOW\_glc\_vas\_z18\_vas\_z19}} &= Q_{\mathrm{li}} \cdot \mathrm{glc}_{\mathrm{vas\_z18}} \\[1ex]
v_{\mathrm{FLOW\_glc\_vas\_z19\_vas\_z20}} &= Q_{\mathrm{li}} \cdot \mathrm{glc}_{\mathrm{vas\_z19}} \\[1ex]
v_{\mathrm{FLOW\_o2\_vas\_z1\_vas\_z2}} &= Q_{\mathrm{li}} \cdot \mathrm{o2}_{\mathrm{vas\_z1}} \\[1ex]
v_{\mathrm{FLOW\_o2\_vas\_z2\_vas\_z3}} &= Q_{\mathrm{li}} \cdot \mathrm{o2}_{\mathrm{vas\_z2}} \\[1ex]
v_{\mathrm{FLOW\_o2\_vas\_z3\_vas\_z4}} &= Q_{\mathrm{li}} \cdot \mathrm{o2}_{\mathrm{vas\_z3}} \\[1ex]
v_{\mathrm{FLOW\_o2\_vas\_z4\_vas\_z5}} &= Q_{\mathrm{li}} \cdot \mathrm{o2}_{\mathrm{vas\_z4}} \\[1ex]
v_{\mathrm{FLOW\_o2\_vas\_z5\_vas\_z6}} &= Q_{\mathrm{li}} \cdot \mathrm{o2}_{\mathrm{vas\_z5}} \\[1ex]
v_{\mathrm{FLOW\_o2\_vas\_z6\_vas\_z7}} &= Q_{\mathrm{li}} \cdot \mathrm{o2}_{\mathrm{vas\_z6}} \\[1ex]
v_{\mathrm{FLOW\_o2\_vas\_z7\_vas\_z8}} &= Q_{\mathrm{li}} \cdot \mathrm{o2}_{\mathrm{vas\_z7}} \\[1ex]
v_{\mathrm{FLOW\_o2\_vas\_z8\_vas\_z9}} &= Q_{\mathrm{li}} \cdot \mathrm{o2}_{\mathrm{vas\_z8}} \\[1ex]
v_{\mathrm{FLOW\_o2\_vas\_z9\_vas\_z10}} &= Q_{\mathrm{li}} \cdot \mathrm{o2}_{\mathrm{vas\_z9}} \\[1ex]
v_{\mathrm{FLOW\_o2\_vas\_z10\_vas\_z11}} &= Q_{\mathrm{li}} \cdot \mathrm{o2}_{\mathrm{vas\_z10}} \\[1ex]
v_{\mathrm{FLOW\_o2\_vas\_z11\_vas\_z12}} &= Q_{\mathrm{li}} \cdot \mathrm{o2}_{\mathrm{vas\_z11}} \\[1ex]
v_{\mathrm{FLOW\_o2\_vas\_z12\_vas\_z13}} &= Q_{\mathrm{li}} \cdot \mathrm{o2}_{\mathrm{vas\_z12}} \\[1ex]
v_{\mathrm{FLOW\_o2\_vas\_z13\_vas\_z14}} &= Q_{\mathrm{li}} \cdot \mathrm{o2}_{\mathrm{vas\_z13}} \\[1ex]
v_{\mathrm{FLOW\_o2\_vas\_z14\_vas\_z15}} &= Q_{\mathrm{li}} \cdot \mathrm{o2}_{\mathrm{vas\_z14}} \\[1ex]
v_{\mathrm{FLOW\_o2\_vas\_z15\_vas\_z16}} &= Q_{\mathrm{li}} \cdot \mathrm{o2}_{\mathrm{vas\_z15}} \\[1ex]
v_{\mathrm{FLOW\_o2\_vas\_z16\_vas\_z17}} &= Q_{\mathrm{li}} \cdot \mathrm{o2}_{\mathrm{vas\_z16}} \\[1ex]
v_{\mathrm{FLOW\_o2\_vas\_z17\_vas\_z18}} &= Q_{\mathrm{li}} \cdot \mathrm{o2}_{\mathrm{vas\_z17}} \\[1ex]
v_{\mathrm{FLOW\_o2\_vas\_z18\_vas\_z19}} &= Q_{\mathrm{li}} \cdot \mathrm{o2}_{\mathrm{vas\_z18}} \\[1ex]
v_{\mathrm{FLOW\_o2\_vas\_z19\_vas\_z20}} &= Q_{\mathrm{li}} \cdot \mathrm{o2}_{\mathrm{vas\_z19}} \\[1ex]
v_{\mathrm{FLOW\_lac\_vas\_z1\_vas\_z2}} &= Q_{\mathrm{li}} \cdot \mathrm{lac}_{\mathrm{vas\_z1}} \\[1ex]
v_{\mathrm{FLOW\_lac\_vas\_z2\_vas\_z3}} &= Q_{\mathrm{li}} \cdot \mathrm{lac}_{\mathrm{vas\_z2}} \\[1ex]
v_{\mathrm{FLOW\_lac\_vas\_z3\_vas\_z4}} &= Q_{\mathrm{li}} \cdot \mathrm{lac}_{\mathrm{vas\_z3}} \\[1ex]
v_{\mathrm{FLOW\_lac\_vas\_z4\_vas\_z5}} &= Q_{\mathrm{li}} \cdot \mathrm{lac}_{\mathrm{vas\_z4}} \\[1ex]
v_{\mathrm{FLOW\_lac\_vas\_z5\_vas\_z6}} &= Q_{\mathrm{li}} \cdot \mathrm{lac}_{\mathrm{vas\_z5}} \\[1ex]
v_{\mathrm{FLOW\_lac\_vas\_z6\_vas\_z7}} &= Q_{\mathrm{li}} \cdot \mathrm{lac}_{\mathrm{vas\_z6}} \\[1ex]
v_{\mathrm{FLOW\_lac\_vas\_z7\_vas\_z8}} &= Q_{\mathrm{li}} \cdot \mathrm{lac}_{\mathrm{vas\_z7}} \\[1ex]
v_{\mathrm{FLOW\_lac\_vas\_z8\_vas\_z9}} &= Q_{\mathrm{li}} \cdot \mathrm{lac}_{\mathrm{vas\_z8}} \\[1ex]
v_{\mathrm{FLOW\_lac\_vas\_z9\_vas\_z10}} &= Q_{\mathrm{li}} \cdot \mathrm{lac}_{\mathrm{vas\_z9}} \\[1ex]
v_{\mathrm{FLOW\_lac\_vas\_z10\_vas\_z11}} &= Q_{\mathrm{li}} \cdot \mathrm{lac}_{\mathrm{vas\_z10}} \\[1ex]
v_{\mathrm{FLOW\_lac\_vas\_z11\_vas\_z12}} &= Q_{\mathrm{li}} \cdot \mathrm{lac}_{\mathrm{vas\_z11}} \\[1ex]
v_{\mathrm{FLOW\_lac\_vas\_z12\_vas\_z13}} &= Q_{\mathrm{li}} \cdot \mathrm{lac}_{\mathrm{vas\_z12}} \\[1ex]
v_{\mathrm{FLOW\_lac\_vas\_z13\_vas\_z14}} &= Q_{\mathrm{li}} \cdot \mathrm{lac}_{\mathrm{vas\_z13}} \\[1ex]
v_{\mathrm{FLOW\_lac\_vas\_z14\_vas\_z15}} &= Q_{\mathrm{li}} \cdot \mathrm{lac}_{\mathrm{vas\_z14}} \\[1ex]
v_{\mathrm{FLOW\_lac\_vas\_z15\_vas\_z16}} &= Q_{\mathrm{li}} \cdot \mathrm{lac}_{\mathrm{vas\_z15}} \\[1ex]
v_{\mathrm{FLOW\_lac\_vas\_z16\_vas\_z17}} &= Q_{\mathrm{li}} \cdot \mathrm{lac}_{\mathrm{vas\_z16}} \\[1ex]
v_{\mathrm{FLOW\_lac\_vas\_z17\_vas\_z18}} &= Q_{\mathrm{li}} \cdot \mathrm{lac}_{\mathrm{vas\_z17}} \\[1ex]
v_{\mathrm{FLOW\_lac\_vas\_z18\_vas\_z19}} &= Q_{\mathrm{li}} \cdot \mathrm{lac}_{\mathrm{vas\_z18}} \\[1ex]
v_{\mathrm{FLOW\_lac\_vas\_z19\_vas\_z20}} &= Q_{\mathrm{li}} \cdot \mathrm{lac}_{\mathrm{vas\_z19}} \\[1ex]
v_{\mathrm{FLOW\_co2\_vas\_z1\_vas\_z2}} &= Q_{\mathrm{li}} \cdot \mathrm{co2}_{\mathrm{vas\_z1}} \\[1ex]
v_{\mathrm{FLOW\_co2\_vas\_z2\_vas\_z3}} &= Q_{\mathrm{li}} \cdot \mathrm{co2}_{\mathrm{vas\_z2}} \\[1ex]
v_{\mathrm{FLOW\_co2\_vas\_z3\_vas\_z4}} &= Q_{\mathrm{li}} \cdot \mathrm{co2}_{\mathrm{vas\_z3}} \\[1ex]
v_{\mathrm{FLOW\_co2\_vas\_z4\_vas\_z5}} &= Q_{\mathrm{li}} \cdot \mathrm{co2}_{\mathrm{vas\_z4}} \\[1ex]
v_{\mathrm{FLOW\_co2\_vas\_z5\_vas\_z6}} &= Q_{\mathrm{li}} \cdot \mathrm{co2}_{\mathrm{vas\_z5}} \\[1ex]
v_{\mathrm{FLOW\_co2\_vas\_z6\_vas\_z7}} &= Q_{\mathrm{li}} \cdot \mathrm{co2}_{\mathrm{vas\_z6}} \\[1ex]
v_{\mathrm{FLOW\_co2\_vas\_z7\_vas\_z8}} &= Q_{\mathrm{li}} \cdot \mathrm{co2}_{\mathrm{vas\_z7}} \\[1ex]
v_{\mathrm{FLOW\_co2\_vas\_z8\_vas\_z9}} &= Q_{\mathrm{li}} \cdot \mathrm{co2}_{\mathrm{vas\_z8}} \\[1ex]
v_{\mathrm{FLOW\_co2\_vas\_z9\_vas\_z10}} &= Q_{\mathrm{li}} \cdot \mathrm{co2}_{\mathrm{vas\_z9}} \\[1ex]
v_{\mathrm{FLOW\_co2\_vas\_z10\_vas\_z11}} &= Q_{\mathrm{li}} \cdot \mathrm{co2}_{\mathrm{vas\_z10}} \\[1ex]
v_{\mathrm{FLOW\_co2\_vas\_z11\_vas\_z12}} &= Q_{\mathrm{li}} \cdot \mathrm{co2}_{\mathrm{vas\_z11}} \\[1ex]
v_{\mathrm{FLOW\_co2\_vas\_z12\_vas\_z13}} &= Q_{\mathrm{li}} \cdot \mathrm{co2}_{\mathrm{vas\_z12}} \\[1ex]
v_{\mathrm{FLOW\_co2\_vas\_z13\_vas\_z14}} &= Q_{\mathrm{li}} \cdot \mathrm{co2}_{\mathrm{vas\_z13}} \\[1ex]
v_{\mathrm{FLOW\_co2\_vas\_z14\_vas\_z15}} &= Q_{\mathrm{li}} \cdot \mathrm{co2}_{\mathrm{vas\_z14}} \\[1ex]
v_{\mathrm{FLOW\_co2\_vas\_z15\_vas\_z16}} &= Q_{\mathrm{li}} \cdot \mathrm{co2}_{\mathrm{vas\_z15}} \\[1ex]
v_{\mathrm{FLOW\_co2\_vas\_z16\_vas\_z17}} &= Q_{\mathrm{li}} \cdot \mathrm{co2}_{\mathrm{vas\_z16}} \\[1ex]
v_{\mathrm{FLOW\_co2\_vas\_z17\_vas\_z18}} &= Q_{\mathrm{li}} \cdot \mathrm{co2}_{\mathrm{vas\_z17}} \\[1ex]
v_{\mathrm{FLOW\_co2\_vas\_z18\_vas\_z19}} &= Q_{\mathrm{li}} \cdot \mathrm{co2}_{\mathrm{vas\_z18}} \\[1ex]
v_{\mathrm{FLOW\_co2\_vas\_z19\_vas\_z20}} &= Q_{\mathrm{li}} \cdot \mathrm{co2}_{\mathrm{vas\_z19}} \\[1ex]
v_{\mathrm{FLOW\_hco3\_vas\_z1\_vas\_z2}} &= Q_{\mathrm{li}} \cdot \mathrm{hco3}_{\mathrm{vas\_z1}} \\[1ex]
v_{\mathrm{FLOW\_hco3\_vas\_z2\_vas\_z3}} &= Q_{\mathrm{li}} \cdot \mathrm{hco3}_{\mathrm{vas\_z2}} \\[1ex]
v_{\mathrm{FLOW\_hco3\_vas\_z3\_vas\_z4}} &= Q_{\mathrm{li}} \cdot \mathrm{hco3}_{\mathrm{vas\_z3}} \\[1ex]
v_{\mathrm{FLOW\_hco3\_vas\_z4\_vas\_z5}} &= Q_{\mathrm{li}} \cdot \mathrm{hco3}_{\mathrm{vas\_z4}} \\[1ex]
v_{\mathrm{FLOW\_hco3\_vas\_z5\_vas\_z6}} &= Q_{\mathrm{li}} \cdot \mathrm{hco3}_{\mathrm{vas\_z5}} \\[1ex]
v_{\mathrm{FLOW\_hco3\_vas\_z6\_vas\_z7}} &= Q_{\mathrm{li}} \cdot \mathrm{hco3}_{\mathrm{vas\_z6}} \\[1ex]
v_{\mathrm{FLOW\_hco3\_vas\_z7\_vas\_z8}} &= Q_{\mathrm{li}} \cdot \mathrm{hco3}_{\mathrm{vas\_z7}} \\[1ex]
v_{\mathrm{FLOW\_hco3\_vas\_z8\_vas\_z9}} &= Q_{\mathrm{li}} \cdot \mathrm{hco3}_{\mathrm{vas\_z8}} \\[1ex]
v_{\mathrm{FLOW\_hco3\_vas\_z9\_vas\_z10}} &= Q_{\mathrm{li}} \cdot \mathrm{hco3}_{\mathrm{vas\_z9}} \\[1ex]
v_{\mathrm{FLOW\_hco3\_vas\_z10\_vas\_z11}} &= Q_{\mathrm{li}} \cdot \mathrm{hco3}_{\mathrm{vas\_z10}} \\[1ex]
v_{\mathrm{FLOW\_hco3\_vas\_z11\_vas\_z12}} &= Q_{\mathrm{li}} \cdot \mathrm{hco3}_{\mathrm{vas\_z11}} \\[1ex]
v_{\mathrm{FLOW\_hco3\_vas\_z12\_vas\_z13}} &= Q_{\mathrm{li}} \cdot \mathrm{hco3}_{\mathrm{vas\_z12}} \\[1ex]
v_{\mathrm{FLOW\_hco3\_vas\_z13\_vas\_z14}} &= Q_{\mathrm{li}} \cdot \mathrm{hco3}_{\mathrm{vas\_z13}} \\[1ex]
v_{\mathrm{FLOW\_hco3\_vas\_z14\_vas\_z15}} &= Q_{\mathrm{li}} \cdot \mathrm{hco3}_{\mathrm{vas\_z14}} \\[1ex]
v_{\mathrm{FLOW\_hco3\_vas\_z15\_vas\_z16}} &= Q_{\mathrm{li}} \cdot \mathrm{hco3}_{\mathrm{vas\_z15}} \\[1ex]
v_{\mathrm{FLOW\_hco3\_vas\_z16\_vas\_z17}} &= Q_{\mathrm{li}} \cdot \mathrm{hco3}_{\mathrm{vas\_z16}} \\[1ex]
v_{\mathrm{FLOW\_hco3\_vas\_z17\_vas\_z18}} &= Q_{\mathrm{li}} \cdot \mathrm{hco3}_{\mathrm{vas\_z17}} \\[1ex]
v_{\mathrm{FLOW\_hco3\_vas\_z18\_vas\_z19}} &= Q_{\mathrm{li}} \cdot \mathrm{hco3}_{\mathrm{vas\_z18}} \\[1ex]
v_{\mathrm{FLOW\_hco3\_vas\_z19\_vas\_z20}} &= Q_{\mathrm{li}} \cdot \mathrm{hco3}_{\mathrm{vas\_z19}} \\[1ex]
v_{\mathrm{FLOW\_h\_vas\_z1\_vas\_z2}} &= Q_{\mathrm{li}} \cdot h_{\mathrm{vas\_z1}} \\[1ex]
v_{\mathrm{FLOW\_h\_vas\_z2\_vas\_z3}} &= Q_{\mathrm{li}} \cdot h_{\mathrm{vas\_z2}} \\[1ex]
v_{\mathrm{FLOW\_h\_vas\_z3\_vas\_z4}} &= Q_{\mathrm{li}} \cdot h_{\mathrm{vas\_z3}} \\[1ex]
v_{\mathrm{FLOW\_h\_vas\_z4\_vas\_z5}} &= Q_{\mathrm{li}} \cdot h_{\mathrm{vas\_z4}} \\[1ex]
v_{\mathrm{FLOW\_h\_vas\_z5\_vas\_z6}} &= Q_{\mathrm{li}} \cdot h_{\mathrm{vas\_z5}} \\[1ex]
v_{\mathrm{FLOW\_h\_vas\_z6\_vas\_z7}} &= Q_{\mathrm{li}} \cdot h_{\mathrm{vas\_z6}} \\[1ex]
v_{\mathrm{FLOW\_h\_vas\_z7\_vas\_z8}} &= Q_{\mathrm{li}} \cdot h_{\mathrm{vas\_z7}} \\[1ex]
v_{\mathrm{FLOW\_h\_vas\_z8\_vas\_z9}} &= Q_{\mathrm{li}} \cdot h_{\mathrm{vas\_z8}} \\[1ex]
v_{\mathrm{FLOW\_h\_vas\_z9\_vas\_z10}} &= Q_{\mathrm{li}} \cdot h_{\mathrm{vas\_z9}} \\[1ex]
v_{\mathrm{FLOW\_h\_vas\_z10\_vas\_z11}} &= Q_{\mathrm{li}} \cdot h_{\mathrm{vas\_z10}} \\[1ex]
v_{\mathrm{FLOW\_h\_vas\_z11\_vas\_z12}} &= Q_{\mathrm{li}} \cdot h_{\mathrm{vas\_z11}} \\[1ex]
v_{\mathrm{FLOW\_h\_vas\_z12\_vas\_z13}} &= Q_{\mathrm{li}} \cdot h_{\mathrm{vas\_z12}} \\[1ex]
v_{\mathrm{FLOW\_h\_vas\_z13\_vas\_z14}} &= Q_{\mathrm{li}} \cdot h_{\mathrm{vas\_z13}} \\[1ex]
v_{\mathrm{FLOW\_h\_vas\_z14\_vas\_z15}} &= Q_{\mathrm{li}} \cdot h_{\mathrm{vas\_z14}} \\[1ex]
v_{\mathrm{FLOW\_h\_vas\_z15\_vas\_z16}} &= Q_{\mathrm{li}} \cdot h_{\mathrm{vas\_z15}} \\[1ex]
v_{\mathrm{FLOW\_h\_vas\_z16\_vas\_z17}} &= Q_{\mathrm{li}} \cdot h_{\mathrm{vas\_z16}} \\[1ex]
v_{\mathrm{FLOW\_h\_vas\_z17\_vas\_z18}} &= Q_{\mathrm{li}} \cdot h_{\mathrm{vas\_z17}} \\[1ex]
v_{\mathrm{FLOW\_h\_vas\_z18\_vas\_z19}} &= Q_{\mathrm{li}} \cdot h_{\mathrm{vas\_z18}} \\[1ex]
v_{\mathrm{FLOW\_h\_vas\_z19\_vas\_z20}} &= Q_{\mathrm{li}} \cdot h_{\mathrm{vas\_z19}} \\[1ex]
v_{\mathrm{FLOW\_k\_vas\_z1\_vas\_z2}} &= Q_{\mathrm{li}} \cdot k_{\mathrm{vas\_z1}} \\[1ex]
v_{\mathrm{FLOW\_k\_vas\_z2\_vas\_z3}} &= Q_{\mathrm{li}} \cdot k_{\mathrm{vas\_z2}} \\[1ex]
v_{\mathrm{FLOW\_k\_vas\_z3\_vas\_z4}} &= Q_{\mathrm{li}} \cdot k_{\mathrm{vas\_z3}} \\[1ex]
v_{\mathrm{FLOW\_k\_vas\_z4\_vas\_z5}} &= Q_{\mathrm{li}} \cdot k_{\mathrm{vas\_z4}} \\[1ex]
v_{\mathrm{FLOW\_k\_vas\_z5\_vas\_z6}} &= Q_{\mathrm{li}} \cdot k_{\mathrm{vas\_z5}} \\[1ex]
v_{\mathrm{FLOW\_k\_vas\_z6\_vas\_z7}} &= Q_{\mathrm{li}} \cdot k_{\mathrm{vas\_z6}} \\[1ex]
v_{\mathrm{FLOW\_k\_vas\_z7\_vas\_z8}} &= Q_{\mathrm{li}} \cdot k_{\mathrm{vas\_z7}} \\[1ex]
v_{\mathrm{FLOW\_k\_vas\_z8\_vas\_z9}} &= Q_{\mathrm{li}} \cdot k_{\mathrm{vas\_z8}} \\[1ex]
v_{\mathrm{FLOW\_k\_vas\_z9\_vas\_z10}} &= Q_{\mathrm{li}} \cdot k_{\mathrm{vas\_z9}} \\[1ex]
v_{\mathrm{FLOW\_k\_vas\_z10\_vas\_z11}} &= Q_{\mathrm{li}} \cdot k_{\mathrm{vas\_z10}} \\[1ex]
v_{\mathrm{FLOW\_k\_vas\_z11\_vas\_z12}} &= Q_{\mathrm{li}} \cdot k_{\mathrm{vas\_z11}} \\[1ex]
v_{\mathrm{FLOW\_k\_vas\_z12\_vas\_z13}} &= Q_{\mathrm{li}} \cdot k_{\mathrm{vas\_z12}} \\[1ex]
v_{\mathrm{FLOW\_k\_vas\_z13\_vas\_z14}} &= Q_{\mathrm{li}} \cdot k_{\mathrm{vas\_z13}} \\[1ex]
v_{\mathrm{FLOW\_k\_vas\_z14\_vas\_z15}} &= Q_{\mathrm{li}} \cdot k_{\mathrm{vas\_z14}} \\[1ex]
v_{\mathrm{FLOW\_k\_vas\_z15\_vas\_z16}} &= Q_{\mathrm{li}} \cdot k_{\mathrm{vas\_z15}} \\[1ex]
v_{\mathrm{FLOW\_k\_vas\_z16\_vas\_z17}} &= Q_{\mathrm{li}} \cdot k_{\mathrm{vas\_z16}} \\[1ex]
v_{\mathrm{FLOW\_k\_vas\_z17\_vas\_z18}} &= Q_{\mathrm{li}} \cdot k_{\mathrm{vas\_z17}} \\[1ex]
v_{\mathrm{FLOW\_k\_vas\_z18\_vas\_z19}} &= Q_{\mathrm{li}} \cdot k_{\mathrm{vas\_z18}} \\[1ex]
v_{\mathrm{FLOW\_k\_vas\_z19\_vas\_z20}} &= Q_{\mathrm{li}} \cdot k_{\mathrm{vas\_z19}} \\[1ex]
v_{\mathrm{FLOW\_alt\_vas\_z1\_vas\_z2}} &= Q_{\mathrm{li}} \cdot \mathrm{alt}_{\mathrm{vas\_z1}} \\[1ex]
v_{\mathrm{FLOW\_alt\_vas\_z2\_vas\_z3}} &= Q_{\mathrm{li}} \cdot \mathrm{alt}_{\mathrm{vas\_z2}} \\[1ex]
v_{\mathrm{FLOW\_alt\_vas\_z3\_vas\_z4}} &= Q_{\mathrm{li}} \cdot \mathrm{alt}_{\mathrm{vas\_z3}} \\[1ex]
v_{\mathrm{FLOW\_alt\_vas\_z4\_vas\_z5}} &= Q_{\mathrm{li}} \cdot \mathrm{alt}_{\mathrm{vas\_z4}} \\[1ex]
v_{\mathrm{FLOW\_alt\_vas\_z5\_vas\_z6}} &= Q_{\mathrm{li}} \cdot \mathrm{alt}_{\mathrm{vas\_z5}} \\[1ex]
v_{\mathrm{FLOW\_alt\_vas\_z6\_vas\_z7}} &= Q_{\mathrm{li}} \cdot \mathrm{alt}_{\mathrm{vas\_z6}} \\[1ex]
v_{\mathrm{FLOW\_alt\_vas\_z7\_vas\_z8}} &= Q_{\mathrm{li}} \cdot \mathrm{alt}_{\mathrm{vas\_z7}} \\[1ex]
v_{\mathrm{FLOW\_alt\_vas\_z8\_vas\_z9}} &= Q_{\mathrm{li}} \cdot \mathrm{alt}_{\mathrm{vas\_z8}} \\[1ex]
v_{\mathrm{FLOW\_alt\_vas\_z9\_vas\_z10}} &= Q_{\mathrm{li}} \cdot \mathrm{alt}_{\mathrm{vas\_z9}} \\[1ex]
v_{\mathrm{FLOW\_alt\_vas\_z10\_vas\_z11}} &= Q_{\mathrm{li}} \cdot \mathrm{alt}_{\mathrm{vas\_z10}} \\[1ex]
v_{\mathrm{FLOW\_alt\_vas\_z11\_vas\_z12}} &= Q_{\mathrm{li}} \cdot \mathrm{alt}_{\mathrm{vas\_z11}} \\[1ex]
v_{\mathrm{FLOW\_alt\_vas\_z12\_vas\_z13}} &= Q_{\mathrm{li}} \cdot \mathrm{alt}_{\mathrm{vas\_z12}} \\[1ex]
v_{\mathrm{FLOW\_alt\_vas\_z13\_vas\_z14}} &= Q_{\mathrm{li}} \cdot \mathrm{alt}_{\mathrm{vas\_z13}} \\[1ex]
v_{\mathrm{FLOW\_alt\_vas\_z14\_vas\_z15}} &= Q_{\mathrm{li}} \cdot \mathrm{alt}_{\mathrm{vas\_z14}} \\[1ex]
v_{\mathrm{FLOW\_alt\_vas\_z15\_vas\_z16}} &= Q_{\mathrm{li}} \cdot \mathrm{alt}_{\mathrm{vas\_z15}} \\[1ex]
v_{\mathrm{FLOW\_alt\_vas\_z16\_vas\_z17}} &= Q_{\mathrm{li}} \cdot \mathrm{alt}_{\mathrm{vas\_z16}} \\[1ex]
v_{\mathrm{FLOW\_alt\_vas\_z17\_vas\_z18}} &= Q_{\mathrm{li}} \cdot \mathrm{alt}_{\mathrm{vas\_z17}} \\[1ex]
v_{\mathrm{FLOW\_alt\_vas\_z18\_vas\_z19}} &= Q_{\mathrm{li}} \cdot \mathrm{alt}_{\mathrm{vas\_z18}} \\[1ex]
v_{\mathrm{FLOW\_alt\_vas\_z19\_vas\_z20}} &= Q_{\mathrm{li}} \cdot \mathrm{alt}_{\mathrm{vas\_z19}} \\[1ex]
v_{\mathrm{FLOW\_ast\_vas\_z1\_vas\_z2}} &= Q_{\mathrm{li}} \cdot \mathrm{ast}_{\mathrm{vas\_z1}} \\[1ex]
v_{\mathrm{FLOW\_ast\_vas\_z2\_vas\_z3}} &= Q_{\mathrm{li}} \cdot \mathrm{ast}_{\mathrm{vas\_z2}} \\[1ex]
v_{\mathrm{FLOW\_ast\_vas\_z3\_vas\_z4}} &= Q_{\mathrm{li}} \cdot \mathrm{ast}_{\mathrm{vas\_z3}} \\[1ex]
v_{\mathrm{FLOW\_ast\_vas\_z4\_vas\_z5}} &= Q_{\mathrm{li}} \cdot \mathrm{ast}_{\mathrm{vas\_z4}} \\[1ex]
v_{\mathrm{FLOW\_ast\_vas\_z5\_vas\_z6}} &= Q_{\mathrm{li}} \cdot \mathrm{ast}_{\mathrm{vas\_z5}} \\[1ex]
v_{\mathrm{FLOW\_ast\_vas\_z6\_vas\_z7}} &= Q_{\mathrm{li}} \cdot \mathrm{ast}_{\mathrm{vas\_z6}} \\[1ex]
v_{\mathrm{FLOW\_ast\_vas\_z7\_vas\_z8}} &= Q_{\mathrm{li}} \cdot \mathrm{ast}_{\mathrm{vas\_z7}} \\[1ex]
v_{\mathrm{FLOW\_ast\_vas\_z8\_vas\_z9}} &= Q_{\mathrm{li}} \cdot \mathrm{ast}_{\mathrm{vas\_z8}} \\[1ex]
v_{\mathrm{FLOW\_ast\_vas\_z9\_vas\_z10}} &= Q_{\mathrm{li}} \cdot \mathrm{ast}_{\mathrm{vas\_z9}} \\[1ex]
v_{\mathrm{FLOW\_ast\_vas\_z10\_vas\_z11}} &= Q_{\mathrm{li}} \cdot \mathrm{ast}_{\mathrm{vas\_z10}} \\[1ex]
v_{\mathrm{FLOW\_ast\_vas\_z11\_vas\_z12}} &= Q_{\mathrm{li}} \cdot \mathrm{ast}_{\mathrm{vas\_z11}} \\[1ex]
v_{\mathrm{FLOW\_ast\_vas\_z12\_vas\_z13}} &= Q_{\mathrm{li}} \cdot \mathrm{ast}_{\mathrm{vas\_z12}} \\[1ex]
v_{\mathrm{FLOW\_ast\_vas\_z13\_vas\_z14}} &= Q_{\mathrm{li}} \cdot \mathrm{ast}_{\mathrm{vas\_z13}} \\[1ex]
v_{\mathrm{FLOW\_ast\_vas\_z14\_vas\_z15}} &= Q_{\mathrm{li}} \cdot \mathrm{ast}_{\mathrm{vas\_z14}} \\[1ex]
v_{\mathrm{FLOW\_ast\_vas\_z15\_vas\_z16}} &= Q_{\mathrm{li}} \cdot \mathrm{ast}_{\mathrm{vas\_z15}} \\[1ex]
v_{\mathrm{FLOW\_ast\_vas\_z16\_vas\_z17}} &= Q_{\mathrm{li}} \cdot \mathrm{ast}_{\mathrm{vas\_z16}} \\[1ex]
v_{\mathrm{FLOW\_ast\_vas\_z17\_vas\_z18}} &= Q_{\mathrm{li}} \cdot \mathrm{ast}_{\mathrm{vas\_z17}} \\[1ex]
v_{\mathrm{FLOW\_ast\_vas\_z18\_vas\_z19}} &= Q_{\mathrm{li}} \cdot \mathrm{ast}_{\mathrm{vas\_z18}} \\[1ex]
v_{\mathrm{FLOW\_ast\_vas\_z19\_vas\_z20}} &= Q_{\mathrm{li}} \cdot \mathrm{ast}_{\mathrm{vas\_z19}} \\[1ex]
v_{\mathrm{FLOW\_ldh\_vas\_z1\_vas\_z2}} &= Q_{\mathrm{li}} \cdot \mathrm{ldh}_{\mathrm{vas\_z1}} \\[1ex]
v_{\mathrm{FLOW\_ldh\_vas\_z2\_vas\_z3}} &= Q_{\mathrm{li}} \cdot \mathrm{ldh}_{\mathrm{vas\_z2}} \\[1ex]
v_{\mathrm{FLOW\_ldh\_vas\_z3\_vas\_z4}} &= Q_{\mathrm{li}} \cdot \mathrm{ldh}_{\mathrm{vas\_z3}} \\[1ex]
v_{\mathrm{FLOW\_ldh\_vas\_z4\_vas\_z5}} &= Q_{\mathrm{li}} \cdot \mathrm{ldh}_{\mathrm{vas\_z4}} \\[1ex]
v_{\mathrm{FLOW\_ldh\_vas\_z5\_vas\_z6}} &= Q_{\mathrm{li}} \cdot \mathrm{ldh}_{\mathrm{vas\_z5}} \\[1ex]
v_{\mathrm{FLOW\_ldh\_vas\_z6\_vas\_z7}} &= Q_{\mathrm{li}} \cdot \mathrm{ldh}_{\mathrm{vas\_z6}} \\[1ex]
v_{\mathrm{FLOW\_ldh\_vas\_z7\_vas\_z8}} &= Q_{\mathrm{li}} \cdot \mathrm{ldh}_{\mathrm{vas\_z7}} \\[1ex]
v_{\mathrm{FLOW\_ldh\_vas\_z8\_vas\_z9}} &= Q_{\mathrm{li}} \cdot \mathrm{ldh}_{\mathrm{vas\_z8}} \\[1ex]
v_{\mathrm{FLOW\_ldh\_vas\_z9\_vas\_z10}} &= Q_{\mathrm{li}} \cdot \mathrm{ldh}_{\mathrm{vas\_z9}} \\[1ex]
v_{\mathrm{FLOW\_ldh\_vas\_z10\_vas\_z11}} &= Q_{\mathrm{li}} \cdot \mathrm{ldh}_{\mathrm{vas\_z10}} \\[1ex]
v_{\mathrm{FLOW\_ldh\_vas\_z11\_vas\_z12}} &= Q_{\mathrm{li}} \cdot \mathrm{ldh}_{\mathrm{vas\_z11}} \\[1ex]
v_{\mathrm{FLOW\_ldh\_vas\_z12\_vas\_z13}} &= Q_{\mathrm{li}} \cdot \mathrm{ldh}_{\mathrm{vas\_z12}} \\[1ex]
v_{\mathrm{FLOW\_ldh\_vas\_z13\_vas\_z14}} &= Q_{\mathrm{li}} \cdot \mathrm{ldh}_{\mathrm{vas\_z13}} \\[1ex]
v_{\mathrm{FLOW\_ldh\_vas\_z14\_vas\_z15}} &= Q_{\mathrm{li}} \cdot \mathrm{ldh}_{\mathrm{vas\_z14}} \\[1ex]
v_{\mathrm{FLOW\_ldh\_vas\_z15\_vas\_z16}} &= Q_{\mathrm{li}} \cdot \mathrm{ldh}_{\mathrm{vas\_z15}} \\[1ex]
v_{\mathrm{FLOW\_ldh\_vas\_z16\_vas\_z17}} &= Q_{\mathrm{li}} \cdot \mathrm{ldh}_{\mathrm{vas\_z16}} \\[1ex]
v_{\mathrm{FLOW\_ldh\_vas\_z17\_vas\_z18}} &= Q_{\mathrm{li}} \cdot \mathrm{ldh}_{\mathrm{vas\_z17}} \\[1ex]
v_{\mathrm{FLOW\_ldh\_vas\_z18\_vas\_z19}} &= Q_{\mathrm{li}} \cdot \mathrm{ldh}_{\mathrm{vas\_z18}} \\[1ex]
v_{\mathrm{FLOW\_ldh\_vas\_z19\_vas\_z20}} &= Q_{\mathrm{li}} \cdot \mathrm{ldh}_{\mathrm{vas\_z19}} \\[1ex]
v_{\mathrm{FLOW\_damp\_vas\_z1\_vas\_z2}} &= Q_{\mathrm{li}} \cdot \mathrm{damp}_{\mathrm{vas\_z1}} \\[1ex]
v_{\mathrm{FLOW\_damp\_vas\_z2\_vas\_z3}} &= Q_{\mathrm{li}} \cdot \mathrm{damp}_{\mathrm{vas\_z2}} \\[1ex]
v_{\mathrm{FLOW\_damp\_vas\_z3\_vas\_z4}} &= Q_{\mathrm{li}} \cdot \mathrm{damp}_{\mathrm{vas\_z3}} \\[1ex]
v_{\mathrm{FLOW\_damp\_vas\_z4\_vas\_z5}} &= Q_{\mathrm{li}} \cdot \mathrm{damp}_{\mathrm{vas\_z4}} \\[1ex]
v_{\mathrm{FLOW\_damp\_vas\_z5\_vas\_z6}} &= Q_{\mathrm{li}} \cdot \mathrm{damp}_{\mathrm{vas\_z5}} \\[1ex]
v_{\mathrm{FLOW\_damp\_vas\_z6\_vas\_z7}} &= Q_{\mathrm{li}} \cdot \mathrm{damp}_{\mathrm{vas\_z6}} \\[1ex]
v_{\mathrm{FLOW\_damp\_vas\_z7\_vas\_z8}} &= Q_{\mathrm{li}} \cdot \mathrm{damp}_{\mathrm{vas\_z7}} \\[1ex]
v_{\mathrm{FLOW\_damp\_vas\_z8\_vas\_z9}} &= Q_{\mathrm{li}} \cdot \mathrm{damp}_{\mathrm{vas\_z8}} \\[1ex]
v_{\mathrm{FLOW\_damp\_vas\_z9\_vas\_z10}} &= Q_{\mathrm{li}} \cdot \mathrm{damp}_{\mathrm{vas\_z9}} \\[1ex]
v_{\mathrm{FLOW\_damp\_vas\_z10\_vas\_z11}} &= Q_{\mathrm{li}} \cdot \mathrm{damp}_{\mathrm{vas\_z10}} \\[1ex]
v_{\mathrm{FLOW\_damp\_vas\_z11\_vas\_z12}} &= Q_{\mathrm{li}} \cdot \mathrm{damp}_{\mathrm{vas\_z11}} \\[1ex]
v_{\mathrm{FLOW\_damp\_vas\_z12\_vas\_z13}} &= Q_{\mathrm{li}} \cdot \mathrm{damp}_{\mathrm{vas\_z12}} \\[1ex]
v_{\mathrm{FLOW\_damp\_vas\_z13\_vas\_z14}} &= Q_{\mathrm{li}} \cdot \mathrm{damp}_{\mathrm{vas\_z13}} \\[1ex]
v_{\mathrm{FLOW\_damp\_vas\_z14\_vas\_z15}} &= Q_{\mathrm{li}} \cdot \mathrm{damp}_{\mathrm{vas\_z14}} \\[1ex]
v_{\mathrm{FLOW\_damp\_vas\_z15\_vas\_z16}} &= Q_{\mathrm{li}} \cdot \mathrm{damp}_{\mathrm{vas\_z15}} \\[1ex]
v_{\mathrm{FLOW\_damp\_vas\_z16\_vas\_z17}} &= Q_{\mathrm{li}} \cdot \mathrm{damp}_{\mathrm{vas\_z16}} \\[1ex]
v_{\mathrm{FLOW\_damp\_vas\_z17\_vas\_z18}} &= Q_{\mathrm{li}} \cdot \mathrm{damp}_{\mathrm{vas\_z17}} \\[1ex]
v_{\mathrm{FLOW\_damp\_vas\_z18\_vas\_z19}} &= Q_{\mathrm{li}} \cdot \mathrm{damp}_{\mathrm{vas\_z18}} \\[1ex]
v_{\mathrm{FLOW\_damp\_vas\_z19\_vas\_z20}} &= Q_{\mathrm{li}} \cdot \mathrm{damp}_{\mathrm{vas\_z19}} \\[1ex]
v_{\mathrm{FLOW\_hbo2\_vas\_z1\_vas\_z2}} &= Q_{\mathrm{li}} \cdot \mathrm{hbo2}_{\mathrm{vas\_z1}} \\[1ex]
v_{\mathrm{FLOW\_hbo2\_vas\_z2\_vas\_z3}} &= Q_{\mathrm{li}} \cdot \mathrm{hbo2}_{\mathrm{vas\_z2}} \\[1ex]
v_{\mathrm{FLOW\_hbo2\_vas\_z3\_vas\_z4}} &= Q_{\mathrm{li}} \cdot \mathrm{hbo2}_{\mathrm{vas\_z3}} \\[1ex]
v_{\mathrm{FLOW\_hbo2\_vas\_z4\_vas\_z5}} &= Q_{\mathrm{li}} \cdot \mathrm{hbo2}_{\mathrm{vas\_z4}} \\[1ex]
v_{\mathrm{FLOW\_hbo2\_vas\_z5\_vas\_z6}} &= Q_{\mathrm{li}} \cdot \mathrm{hbo2}_{\mathrm{vas\_z5}} \\[1ex]
v_{\mathrm{FLOW\_hbo2\_vas\_z6\_vas\_z7}} &= Q_{\mathrm{li}} \cdot \mathrm{hbo2}_{\mathrm{vas\_z6}} \\[1ex]
v_{\mathrm{FLOW\_hbo2\_vas\_z7\_vas\_z8}} &= Q_{\mathrm{li}} \cdot \mathrm{hbo2}_{\mathrm{vas\_z7}} \\[1ex]
v_{\mathrm{FLOW\_hbo2\_vas\_z8\_vas\_z9}} &= Q_{\mathrm{li}} \cdot \mathrm{hbo2}_{\mathrm{vas\_z8}} \\[1ex]
v_{\mathrm{FLOW\_hbo2\_vas\_z9\_vas\_z10}} &= Q_{\mathrm{li}} \cdot \mathrm{hbo2}_{\mathrm{vas\_z9}} \\[1ex]
v_{\mathrm{FLOW\_hbo2\_vas\_z10\_vas\_z11}} &= Q_{\mathrm{li}} \cdot \mathrm{hbo2}_{\mathrm{vas\_z10}} \\[1ex]
v_{\mathrm{FLOW\_hbo2\_vas\_z11\_vas\_z12}} &= Q_{\mathrm{li}} \cdot \mathrm{hbo2}_{\mathrm{vas\_z11}} \\[1ex]
v_{\mathrm{FLOW\_hbo2\_vas\_z12\_vas\_z13}} &= Q_{\mathrm{li}} \cdot \mathrm{hbo2}_{\mathrm{vas\_z12}} \\[1ex]
v_{\mathrm{FLOW\_hbo2\_vas\_z13\_vas\_z14}} &= Q_{\mathrm{li}} \cdot \mathrm{hbo2}_{\mathrm{vas\_z13}} \\[1ex]
v_{\mathrm{FLOW\_hbo2\_vas\_z14\_vas\_z15}} &= Q_{\mathrm{li}} \cdot \mathrm{hbo2}_{\mathrm{vas\_z14}} \\[1ex]
v_{\mathrm{FLOW\_hbo2\_vas\_z15\_vas\_z16}} &= Q_{\mathrm{li}} \cdot \mathrm{hbo2}_{\mathrm{vas\_z15}} \\[1ex]
v_{\mathrm{FLOW\_hbo2\_vas\_z16\_vas\_z17}} &= Q_{\mathrm{li}} \cdot \mathrm{hbo2}_{\mathrm{vas\_z16}} \\[1ex]
v_{\mathrm{FLOW\_hbo2\_vas\_z17\_vas\_z18}} &= Q_{\mathrm{li}} \cdot \mathrm{hbo2}_{\mathrm{vas\_z17}} \\[1ex]
v_{\mathrm{FLOW\_hbo2\_vas\_z18\_vas\_z19}} &= Q_{\mathrm{li}} \cdot \mathrm{hbo2}_{\mathrm{vas\_z18}} \\[1ex]
v_{\mathrm{FLOW\_hbo2\_vas\_z19\_vas\_z20}} &= Q_{\mathrm{li}} \cdot \mathrm{hbo2}_{\mathrm{vas\_z19}} \\[1ex]
v_{\mathrm{FLOW\_tca\_vas\_z1\_vas\_z2}} &= Q_{\mathrm{li}} \cdot \mathrm{tca}_{\mathrm{vas\_z1}} \\[1ex]
v_{\mathrm{FLOW\_tca\_vas\_z2\_vas\_z3}} &= Q_{\mathrm{li}} \cdot \mathrm{tca}_{\mathrm{vas\_z2}} \\[1ex]
v_{\mathrm{FLOW\_tca\_vas\_z3\_vas\_z4}} &= Q_{\mathrm{li}} \cdot \mathrm{tca}_{\mathrm{vas\_z3}} \\[1ex]
v_{\mathrm{FLOW\_tca\_vas\_z4\_vas\_z5}} &= Q_{\mathrm{li}} \cdot \mathrm{tca}_{\mathrm{vas\_z4}} \\[1ex]
v_{\mathrm{FLOW\_tca\_vas\_z5\_vas\_z6}} &= Q_{\mathrm{li}} \cdot \mathrm{tca}_{\mathrm{vas\_z5}} \\[1ex]
v_{\mathrm{FLOW\_tca\_vas\_z6\_vas\_z7}} &= Q_{\mathrm{li}} \cdot \mathrm{tca}_{\mathrm{vas\_z6}} \\[1ex]
v_{\mathrm{FLOW\_tca\_vas\_z7\_vas\_z8}} &= Q_{\mathrm{li}} \cdot \mathrm{tca}_{\mathrm{vas\_z7}} \\[1ex]
v_{\mathrm{FLOW\_tca\_vas\_z8\_vas\_z9}} &= Q_{\mathrm{li}} \cdot \mathrm{tca}_{\mathrm{vas\_z8}} \\[1ex]
v_{\mathrm{FLOW\_tca\_vas\_z9\_vas\_z10}} &= Q_{\mathrm{li}} \cdot \mathrm{tca}_{\mathrm{vas\_z9}} \\[1ex]
v_{\mathrm{FLOW\_tca\_vas\_z10\_vas\_z11}} &= Q_{\mathrm{li}} \cdot \mathrm{tca}_{\mathrm{vas\_z10}} \\[1ex]
v_{\mathrm{FLOW\_tca\_vas\_z11\_vas\_z12}} &= Q_{\mathrm{li}} \cdot \mathrm{tca}_{\mathrm{vas\_z11}} \\[1ex]
v_{\mathrm{FLOW\_tca\_vas\_z12\_vas\_z13}} &= Q_{\mathrm{li}} \cdot \mathrm{tca}_{\mathrm{vas\_z12}} \\[1ex]
v_{\mathrm{FLOW\_tca\_vas\_z13\_vas\_z14}} &= Q_{\mathrm{li}} \cdot \mathrm{tca}_{\mathrm{vas\_z13}} \\[1ex]
v_{\mathrm{FLOW\_tca\_vas\_z14\_vas\_z15}} &= Q_{\mathrm{li}} \cdot \mathrm{tca}_{\mathrm{vas\_z14}} \\[1ex]
v_{\mathrm{FLOW\_tca\_vas\_z15\_vas\_z16}} &= Q_{\mathrm{li}} \cdot \mathrm{tca}_{\mathrm{vas\_z15}} \\[1ex]
v_{\mathrm{FLOW\_tca\_vas\_z16\_vas\_z17}} &= Q_{\mathrm{li}} \cdot \mathrm{tca}_{\mathrm{vas\_z16}} \\[1ex]
v_{\mathrm{FLOW\_tca\_vas\_z17\_vas\_z18}} &= Q_{\mathrm{li}} \cdot \mathrm{tca}_{\mathrm{vas\_z17}} \\[1ex]
v_{\mathrm{FLOW\_tca\_vas\_z18\_vas\_z19}} &= Q_{\mathrm{li}} \cdot \mathrm{tca}_{\mathrm{vas\_z18}} \\[1ex]
v_{\mathrm{FLOW\_tca\_vas\_z19\_vas\_z20}} &= Q_{\mathrm{li}} \cdot \mathrm{tca}_{\mathrm{vas\_z19}} \\[1ex]
v_{\mathrm{FLOW\_glc\_res\_in}} &= Q_{\mathrm{pump}} \cdot \mathrm{glc}_{\mathrm{res}} \\[1ex]
v_{\mathrm{FLOW\_o2\_res\_in}} &= Q_{\mathrm{pump}} \cdot \mathrm{o2}_{\mathrm{res}} \\[1ex]
v_{\mathrm{FLOW\_lac\_res\_in}} &= Q_{\mathrm{pump}} \cdot \mathrm{lac}_{\mathrm{res}} \\[1ex]
v_{\mathrm{FLOW\_co2\_res\_in}} &= Q_{\mathrm{pump}} \cdot \mathrm{co2}_{\mathrm{res}} \\[1ex]
v_{\mathrm{FLOW\_hco3\_res\_in}} &= Q_{\mathrm{pump}} \cdot \mathrm{hco3}_{\mathrm{res}} \\[1ex]
v_{\mathrm{FLOW\_h\_res\_in}} &= Q_{\mathrm{pump}} \cdot h_{\mathrm{res}} \\[1ex]
v_{\mathrm{FLOW\_k\_res\_in}} &= Q_{\mathrm{pump}} \cdot k_{\mathrm{res}} \\[1ex]
v_{\mathrm{FLOW\_alt\_res\_in}} &= Q_{\mathrm{pump}} \cdot \mathrm{alt}_{\mathrm{res}} \\[1ex]
v_{\mathrm{FLOW\_ast\_res\_in}} &= Q_{\mathrm{pump}} \cdot \mathrm{ast}_{\mathrm{res}} \\[1ex]
v_{\mathrm{FLOW\_ldh\_res\_in}} &= Q_{\mathrm{pump}} \cdot \mathrm{ldh}_{\mathrm{res}} \\[1ex]
v_{\mathrm{FLOW\_damp\_res\_in}} &= Q_{\mathrm{pump}} \cdot \mathrm{damp}_{\mathrm{res}} \\[1ex]
v_{\mathrm{FLOW\_hbo2\_res\_in}} &= Q_{\mathrm{pump}} \cdot \mathrm{hbo2}_{\mathrm{res}} \\[1ex]
v_{\mathrm{FLOW\_tca\_res\_in}} &= Q_{\mathrm{pump}} \cdot \mathrm{tca}_{\mathrm{res}} \\[1ex]
v_{\mathrm{FLOW\_glc\_in\_vas\_z1}} &= Q_{\mathrm{pump}} \cdot \mathrm{glc}_{\mathrm{in}} \\[1ex]
v_{\mathrm{FLOW\_o2\_in\_vas\_z1}} &= Q_{\mathrm{pump}} \cdot \mathrm{o2}_{\mathrm{in}} \\[1ex]
v_{\mathrm{FLOW\_lac\_in\_vas\_z1}} &= Q_{\mathrm{pump}} \cdot \mathrm{lac}_{\mathrm{in}} \\[1ex]
v_{\mathrm{FLOW\_co2\_in\_vas\_z1}} &= Q_{\mathrm{pump}} \cdot \mathrm{co2}_{\mathrm{in}} \\[1ex]
v_{\mathrm{FLOW\_hco3\_in\_vas\_z1}} &= Q_{\mathrm{pump}} \cdot \mathrm{hco3}_{\mathrm{in}} \\[1ex]
v_{\mathrm{FLOW\_h\_in\_vas\_z1}} &= Q_{\mathrm{pump}} \cdot h_{\mathrm{in}} \\[1ex]
v_{\mathrm{FLOW\_k\_in\_vas\_z1}} &= Q_{\mathrm{pump}} \cdot k_{\mathrm{in}} \\[1ex]
v_{\mathrm{FLOW\_alt\_in\_vas\_z1}} &= Q_{\mathrm{pump}} \cdot \mathrm{alt}_{\mathrm{in}} \\[1ex]
v_{\mathrm{FLOW\_ast\_in\_vas\_z1}} &= Q_{\mathrm{pump}} \cdot \mathrm{ast}_{\mathrm{in}} \\[1ex]
v_{\mathrm{FLOW\_ldh\_in\_vas\_z1}} &= Q_{\mathrm{pump}} \cdot \mathrm{ldh}_{\mathrm{in}} \\[1ex]
v_{\mathrm{FLOW\_damp\_in\_vas\_z1}} &= Q_{\mathrm{pump}} \cdot \mathrm{damp}_{\mathrm{in}} \\[1ex]
v_{\mathrm{FLOW\_hbo2\_in\_vas\_z1}} &= Q_{\mathrm{pump}} \cdot \mathrm{hbo2}_{\mathrm{in}} \\[1ex]
v_{\mathrm{FLOW\_tca\_in\_vas\_z1}} &= Q_{\mathrm{pump}} \cdot \mathrm{tca}_{\mathrm{in}} \\[1ex]
v_{\mathrm{FLOW\_glc\_vas\_z20\_out}} &= Q_{\mathrm{pump}} \cdot \mathrm{glc}_{\mathrm{vas\_z20}} \\[1ex]
v_{\mathrm{FLOW\_o2\_vas\_z20\_out}} &= Q_{\mathrm{pump}} \cdot \mathrm{o2}_{\mathrm{vas\_z20}} \\[1ex]
v_{\mathrm{FLOW\_lac\_vas\_z20\_out}} &= Q_{\mathrm{pump}} \cdot \mathrm{lac}_{\mathrm{vas\_z20}} \\[1ex]
v_{\mathrm{FLOW\_co2\_vas\_z20\_out}} &= Q_{\mathrm{pump}} \cdot \mathrm{co2}_{\mathrm{vas\_z20}} \\[1ex]
v_{\mathrm{FLOW\_hco3\_vas\_z20\_out}} &= Q_{\mathrm{pump}} \cdot \mathrm{hco3}_{\mathrm{vas\_z20}} \\[1ex]
v_{\mathrm{FLOW\_h\_vas\_z20\_out}} &= Q_{\mathrm{pump}} \cdot h_{\mathrm{vas\_z20}} \\[1ex]
v_{\mathrm{FLOW\_k\_vas\_z20\_out}} &= Q_{\mathrm{pump}} \cdot k_{\mathrm{vas\_z20}} \\[1ex]
v_{\mathrm{FLOW\_alt\_vas\_z20\_out}} &= Q_{\mathrm{pump}} \cdot \mathrm{alt}_{\mathrm{vas\_z20}} \\[1ex]
v_{\mathrm{FLOW\_ast\_vas\_z20\_out}} &= Q_{\mathrm{pump}} \cdot \mathrm{ast}_{\mathrm{vas\_z20}} \\[1ex]
v_{\mathrm{FLOW\_ldh\_vas\_z20\_out}} &= Q_{\mathrm{pump}} \cdot \mathrm{ldh}_{\mathrm{vas\_z20}} \\[1ex]
v_{\mathrm{FLOW\_damp\_vas\_z20\_out}} &= Q_{\mathrm{pump}} \cdot \mathrm{damp}_{\mathrm{vas\_z20}} \\[1ex]
v_{\mathrm{FLOW\_hbo2\_vas\_z20\_out}} &= Q_{\mathrm{pump}} \cdot \mathrm{hbo2}_{\mathrm{vas\_z20}} \\[1ex]
v_{\mathrm{FLOW\_tca\_vas\_z20\_out}} &= Q_{\mathrm{pump}} \cdot \mathrm{tca}_{\mathrm{vas\_z20}} \\[1ex]
v_{\mathrm{FLOW\_glc\_out\_res}} &= Q_{\mathrm{pump}} \cdot \mathrm{glc}_{\mathrm{out}} \\[1ex]
v_{\mathrm{FLOW\_o2\_out\_res}} &= Q_{\mathrm{pump}} \cdot \mathrm{o2}_{\mathrm{out}} \\[1ex]
v_{\mathrm{FLOW\_lac\_out\_res}} &= Q_{\mathrm{pump}} \cdot \mathrm{lac}_{\mathrm{out}} \\[1ex]
v_{\mathrm{FLOW\_co2\_out\_res}} &= Q_{\mathrm{pump}} \cdot \mathrm{co2}_{\mathrm{out}} \\[1ex]
v_{\mathrm{FLOW\_hco3\_out\_res}} &= Q_{\mathrm{pump}} \cdot \mathrm{hco3}_{\mathrm{out}} \\[1ex]
v_{\mathrm{FLOW\_h\_out\_res}} &= Q_{\mathrm{pump}} \cdot h_{\mathrm{out}} \\[1ex]
v_{\mathrm{FLOW\_k\_out\_res}} &= Q_{\mathrm{pump}} \cdot k_{\mathrm{out}} \\[1ex]
v_{\mathrm{FLOW\_alt\_out\_res}} &= Q_{\mathrm{pump}} \cdot \mathrm{alt}_{\mathrm{out}} \\[1ex]
v_{\mathrm{FLOW\_ast\_out\_res}} &= Q_{\mathrm{pump}} \cdot \mathrm{ast}_{\mathrm{out}} \\[1ex]
v_{\mathrm{FLOW\_ldh\_out\_res}} &= Q_{\mathrm{pump}} \cdot \mathrm{ldh}_{\mathrm{out}} \\[1ex]
v_{\mathrm{FLOW\_damp\_out\_res}} &= Q_{\mathrm{pump}} \cdot \mathrm{damp}_{\mathrm{out}} \\[1ex]
v_{\mathrm{FLOW\_hbo2\_out\_res}} &= Q_{\mathrm{pump}} \cdot \mathrm{hbo2}_{\mathrm{out}} \\[1ex]
v_{\mathrm{FLOW\_tca\_out\_res}} &= Q_{\mathrm{pump}} \cdot \mathrm{tca}_{\mathrm{out}} \\[1ex]
v_{\mathrm{HBEX\_res}} &= V_{\mathrm{res}} \cdot \mathrm{HB}_{\mathrm{k}} \cdot \mathopen{}\left(\frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{res}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{res}}}{\alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{res}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{res}}}{\alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}} - \mathrm{hbo2}_{\mathrm{res}}\right) \\[1ex]
v_{\mathrm{HBEX\_in}} &= V_{\mathrm{in}} \cdot \mathrm{HB}_{\mathrm{k}} \cdot \mathopen{}\left(\frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{in}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{in}}}{\alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{in}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{in}}}{\alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}} - \mathrm{hbo2}_{\mathrm{in}}\right) \\[1ex]
v_{\mathrm{HBEX\_out}} &= V_{\mathrm{out}} \cdot \mathrm{HB}_{\mathrm{k}} \cdot \mathopen{}\left(\frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{out}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{out}}}{\alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{out}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{out}}}{\alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}} - \mathrm{hbo2}_{\mathrm{out}}\right) \\[1ex]
v_{\mathrm{HBEX\_vas\_z1}} &= V_{\mathrm{vas\_z1}} \cdot \mathrm{HB}_{\mathrm{k}} \cdot \mathopen{}\left(\frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{vas\_z1}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{vas\_z1}}}{\alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{vas\_z1}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{vas\_z1}}}{\alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}} - \mathrm{hbo2}_{\mathrm{vas\_z1}}\right) \\[1ex]
v_{\mathrm{HBEX\_vas\_z2}} &= V_{\mathrm{vas\_z2}} \cdot \mathrm{HB}_{\mathrm{k}} \cdot \mathopen{}\left(\frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{vas\_z2}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{vas\_z2}}}{\alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{vas\_z2}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{vas\_z2}}}{\alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}} - \mathrm{hbo2}_{\mathrm{vas\_z2}}\right) \\[1ex]
v_{\mathrm{HBEX\_vas\_z3}} &= V_{\mathrm{vas\_z3}} \cdot \mathrm{HB}_{\mathrm{k}} \cdot \mathopen{}\left(\frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{vas\_z3}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{vas\_z3}}}{\alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{vas\_z3}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{vas\_z3}}}{\alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}} - \mathrm{hbo2}_{\mathrm{vas\_z3}}\right) \\[1ex]
v_{\mathrm{HBEX\_vas\_z4}} &= V_{\mathrm{vas\_z4}} \cdot \mathrm{HB}_{\mathrm{k}} \cdot \mathopen{}\left(\frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{vas\_z4}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{vas\_z4}}}{\alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{vas\_z4}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{vas\_z4}}}{\alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}} - \mathrm{hbo2}_{\mathrm{vas\_z4}}\right) \\[1ex]
v_{\mathrm{HBEX\_vas\_z5}} &= V_{\mathrm{vas\_z5}} \cdot \mathrm{HB}_{\mathrm{k}} \cdot \mathopen{}\left(\frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{vas\_z5}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{vas\_z5}}}{\alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{vas\_z5}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{vas\_z5}}}{\alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}} - \mathrm{hbo2}_{\mathrm{vas\_z5}}\right) \\[1ex]
v_{\mathrm{HBEX\_vas\_z6}} &= V_{\mathrm{vas\_z6}} \cdot \mathrm{HB}_{\mathrm{k}} \cdot \mathopen{}\left(\frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{vas\_z6}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{vas\_z6}}}{\alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{vas\_z6}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{vas\_z6}}}{\alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}} - \mathrm{hbo2}_{\mathrm{vas\_z6}}\right) \\[1ex]
v_{\mathrm{HBEX\_vas\_z7}} &= V_{\mathrm{vas\_z7}} \cdot \mathrm{HB}_{\mathrm{k}} \cdot \mathopen{}\left(\frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{vas\_z7}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{vas\_z7}}}{\alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{vas\_z7}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{vas\_z7}}}{\alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}} - \mathrm{hbo2}_{\mathrm{vas\_z7}}\right) \\[1ex]
v_{\mathrm{HBEX\_vas\_z8}} &= V_{\mathrm{vas\_z8}} \cdot \mathrm{HB}_{\mathrm{k}} \cdot \mathopen{}\left(\frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{vas\_z8}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{vas\_z8}}}{\alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{vas\_z8}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{vas\_z8}}}{\alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}} - \mathrm{hbo2}_{\mathrm{vas\_z8}}\right) \\[1ex]
v_{\mathrm{HBEX\_vas\_z9}} &= V_{\mathrm{vas\_z9}} \cdot \mathrm{HB}_{\mathrm{k}} \cdot \mathopen{}\left(\frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{vas\_z9}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{vas\_z9}}}{\alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{vas\_z9}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{vas\_z9}}}{\alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}} - \mathrm{hbo2}_{\mathrm{vas\_z9}}\right) \\[1ex]
v_{\mathrm{HBEX\_vas\_z10}} &= V_{\mathrm{vas\_z10}} \cdot \mathrm{HB}_{\mathrm{k}} \cdot \mathopen{}\left(\frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{vas\_z10}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{vas\_z10}}}{\alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{vas\_z10}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{vas\_z10}}}{\alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}} - \mathrm{hbo2}_{\mathrm{vas\_z10}}\right) \\[1ex]
v_{\mathrm{HBEX\_vas\_z11}} &= V_{\mathrm{vas\_z11}} \cdot \mathrm{HB}_{\mathrm{k}} \cdot \mathopen{}\left(\frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{vas\_z11}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{vas\_z11}}}{\alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{vas\_z11}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{vas\_z11}}}{\alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}} - \mathrm{hbo2}_{\mathrm{vas\_z11}}\right) \\[1ex]
v_{\mathrm{HBEX\_vas\_z12}} &= V_{\mathrm{vas\_z12}} \cdot \mathrm{HB}_{\mathrm{k}} \cdot \mathopen{}\left(\frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{vas\_z12}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{vas\_z12}}}{\alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{vas\_z12}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{vas\_z12}}}{\alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}} - \mathrm{hbo2}_{\mathrm{vas\_z12}}\right) \\[1ex]
v_{\mathrm{HBEX\_vas\_z13}} &= V_{\mathrm{vas\_z13}} \cdot \mathrm{HB}_{\mathrm{k}} \cdot \mathopen{}\left(\frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{vas\_z13}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{vas\_z13}}}{\alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{vas\_z13}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{vas\_z13}}}{\alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}} - \mathrm{hbo2}_{\mathrm{vas\_z13}}\right) \\[1ex]
v_{\mathrm{HBEX\_vas\_z14}} &= V_{\mathrm{vas\_z14}} \cdot \mathrm{HB}_{\mathrm{k}} \cdot \mathopen{}\left(\frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{vas\_z14}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{vas\_z14}}}{\alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{vas\_z14}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{vas\_z14}}}{\alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}} - \mathrm{hbo2}_{\mathrm{vas\_z14}}\right) \\[1ex]
v_{\mathrm{HBEX\_vas\_z15}} &= V_{\mathrm{vas\_z15}} \cdot \mathrm{HB}_{\mathrm{k}} \cdot \mathopen{}\left(\frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{vas\_z15}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{vas\_z15}}}{\alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{vas\_z15}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{vas\_z15}}}{\alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}} - \mathrm{hbo2}_{\mathrm{vas\_z15}}\right) \\[1ex]
v_{\mathrm{HBEX\_vas\_z16}} &= V_{\mathrm{vas\_z16}} \cdot \mathrm{HB}_{\mathrm{k}} \cdot \mathopen{}\left(\frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{vas\_z16}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{vas\_z16}}}{\alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{vas\_z16}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{vas\_z16}}}{\alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}} - \mathrm{hbo2}_{\mathrm{vas\_z16}}\right) \\[1ex]
v_{\mathrm{HBEX\_vas\_z17}} &= V_{\mathrm{vas\_z17}} \cdot \mathrm{HB}_{\mathrm{k}} \cdot \mathopen{}\left(\frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{vas\_z17}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{vas\_z17}}}{\alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{vas\_z17}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{vas\_z17}}}{\alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}} - \mathrm{hbo2}_{\mathrm{vas\_z17}}\right) \\[1ex]
v_{\mathrm{HBEX\_vas\_z18}} &= V_{\mathrm{vas\_z18}} \cdot \mathrm{HB}_{\mathrm{k}} \cdot \mathopen{}\left(\frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{vas\_z18}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{vas\_z18}}}{\alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{vas\_z18}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{vas\_z18}}}{\alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}} - \mathrm{hbo2}_{\mathrm{vas\_z18}}\right) \\[1ex]
v_{\mathrm{HBEX\_vas\_z19}} &= V_{\mathrm{vas\_z19}} \cdot \mathrm{HB}_{\mathrm{k}} \cdot \mathopen{}\left(\frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{vas\_z19}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{vas\_z19}}}{\alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{vas\_z19}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{vas\_z19}}}{\alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}} - \mathrm{hbo2}_{\mathrm{vas\_z19}}\right) \\[1ex]
v_{\mathrm{HBEX\_vas\_z20}} &= V_{\mathrm{vas\_z20}} \cdot \mathrm{HB}_{\mathrm{k}} \cdot \mathopen{}\left(\frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{vas\_z20}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{vas\_z20}}}{\alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{vas\_z20}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{vas\_z20}}}{\alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}} - \mathrm{hbo2}_{\mathrm{vas\_z20}}\right) \\[1ex]
v_{\mathrm{HBUP\_z1}} &= V_{\mathrm{cell\_z1}} \cdot \mathrm{PS}_{\mathrm{HB}} \cdot f_{\mathrm{D\_o2}} \cdot \mathopen{}\left(\mathrm{hbo2}_{\mathrm{vas\_z1}} - \frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{z1\_cell}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{z1\_cell}}}{K_{\mathrm{O2}} \cdot \alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{z1\_cell}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{z1\_cell}}}{K_{\mathrm{O2}} \cdot \alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}\right) \\[1ex]
v_{\mathrm{HBUP\_z2}} &= V_{\mathrm{cell\_z2}} \cdot \mathrm{PS}_{\mathrm{HB}} \cdot f_{\mathrm{D\_o2}} \cdot \mathopen{}\left(\mathrm{hbo2}_{\mathrm{vas\_z2}} - \frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{z2\_cell}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{z2\_cell}}}{K_{\mathrm{O2}} \cdot \alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{z2\_cell}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{z2\_cell}}}{K_{\mathrm{O2}} \cdot \alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}\right) \\[1ex]
v_{\mathrm{HBUP\_z3}} &= V_{\mathrm{cell\_z3}} \cdot \mathrm{PS}_{\mathrm{HB}} \cdot f_{\mathrm{D\_o2}} \cdot \mathopen{}\left(\mathrm{hbo2}_{\mathrm{vas\_z3}} - \frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{z3\_cell}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{z3\_cell}}}{K_{\mathrm{O2}} \cdot \alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{z3\_cell}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{z3\_cell}}}{K_{\mathrm{O2}} \cdot \alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}\right) \\[1ex]
v_{\mathrm{HBUP\_z4}} &= V_{\mathrm{cell\_z4}} \cdot \mathrm{PS}_{\mathrm{HB}} \cdot f_{\mathrm{D\_o2}} \cdot \mathopen{}\left(\mathrm{hbo2}_{\mathrm{vas\_z4}} - \frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{z4\_cell}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{z4\_cell}}}{K_{\mathrm{O2}} \cdot \alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{z4\_cell}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{z4\_cell}}}{K_{\mathrm{O2}} \cdot \alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}\right) \\[1ex]
v_{\mathrm{HBUP\_z5}} &= V_{\mathrm{cell\_z5}} \cdot \mathrm{PS}_{\mathrm{HB}} \cdot f_{\mathrm{D\_o2}} \cdot \mathopen{}\left(\mathrm{hbo2}_{\mathrm{vas\_z5}} - \frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{z5\_cell}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{z5\_cell}}}{K_{\mathrm{O2}} \cdot \alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{z5\_cell}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{z5\_cell}}}{K_{\mathrm{O2}} \cdot \alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}\right) \\[1ex]
v_{\mathrm{HBUP\_z6}} &= V_{\mathrm{cell\_z6}} \cdot \mathrm{PS}_{\mathrm{HB}} \cdot f_{\mathrm{D\_o2}} \cdot \mathopen{}\left(\mathrm{hbo2}_{\mathrm{vas\_z6}} - \frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{z6\_cell}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{z6\_cell}}}{K_{\mathrm{O2}} \cdot \alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{z6\_cell}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{z6\_cell}}}{K_{\mathrm{O2}} \cdot \alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}\right) \\[1ex]
v_{\mathrm{HBUP\_z7}} &= V_{\mathrm{cell\_z7}} \cdot \mathrm{PS}_{\mathrm{HB}} \cdot f_{\mathrm{D\_o2}} \cdot \mathopen{}\left(\mathrm{hbo2}_{\mathrm{vas\_z7}} - \frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{z7\_cell}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{z7\_cell}}}{K_{\mathrm{O2}} \cdot \alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{z7\_cell}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{z7\_cell}}}{K_{\mathrm{O2}} \cdot \alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}\right) \\[1ex]
v_{\mathrm{HBUP\_z8}} &= V_{\mathrm{cell\_z8}} \cdot \mathrm{PS}_{\mathrm{HB}} \cdot f_{\mathrm{D\_o2}} \cdot \mathopen{}\left(\mathrm{hbo2}_{\mathrm{vas\_z8}} - \frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{z8\_cell}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{z8\_cell}}}{K_{\mathrm{O2}} \cdot \alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{z8\_cell}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{z8\_cell}}}{K_{\mathrm{O2}} \cdot \alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}\right) \\[1ex]
v_{\mathrm{HBUP\_z9}} &= V_{\mathrm{cell\_z9}} \cdot \mathrm{PS}_{\mathrm{HB}} \cdot f_{\mathrm{D\_o2}} \cdot \mathopen{}\left(\mathrm{hbo2}_{\mathrm{vas\_z9}} - \frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{z9\_cell}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{z9\_cell}}}{K_{\mathrm{O2}} \cdot \alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{z9\_cell}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{z9\_cell}}}{K_{\mathrm{O2}} \cdot \alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}\right) \\[1ex]
v_{\mathrm{HBUP\_z10}} &= V_{\mathrm{cell\_z10}} \cdot \mathrm{PS}_{\mathrm{HB}} \cdot f_{\mathrm{D\_o2}} \cdot \mathopen{}\left(\mathrm{hbo2}_{\mathrm{vas\_z10}} - \frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{z10\_cell}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{z10\_cell}}}{K_{\mathrm{O2}} \cdot \alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{z10\_cell}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{z10\_cell}}}{K_{\mathrm{O2}} \cdot \alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}\right) \\[1ex]
v_{\mathrm{HBUP\_z11}} &= V_{\mathrm{cell\_z11}} \cdot \mathrm{PS}_{\mathrm{HB}} \cdot f_{\mathrm{D\_o2}} \cdot \mathopen{}\left(\mathrm{hbo2}_{\mathrm{vas\_z11}} - \frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{z11\_cell}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{z11\_cell}}}{K_{\mathrm{O2}} \cdot \alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{z11\_cell}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{z11\_cell}}}{K_{\mathrm{O2}} \cdot \alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}\right) \\[1ex]
v_{\mathrm{HBUP\_z12}} &= V_{\mathrm{cell\_z12}} \cdot \mathrm{PS}_{\mathrm{HB}} \cdot f_{\mathrm{D\_o2}} \cdot \mathopen{}\left(\mathrm{hbo2}_{\mathrm{vas\_z12}} - \frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{z12\_cell}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{z12\_cell}}}{K_{\mathrm{O2}} \cdot \alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{z12\_cell}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{z12\_cell}}}{K_{\mathrm{O2}} \cdot \alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}\right) \\[1ex]
v_{\mathrm{HBUP\_z13}} &= V_{\mathrm{cell\_z13}} \cdot \mathrm{PS}_{\mathrm{HB}} \cdot f_{\mathrm{D\_o2}} \cdot \mathopen{}\left(\mathrm{hbo2}_{\mathrm{vas\_z13}} - \frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{z13\_cell}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{z13\_cell}}}{K_{\mathrm{O2}} \cdot \alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{z13\_cell}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{z13\_cell}}}{K_{\mathrm{O2}} \cdot \alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}\right) \\[1ex]
v_{\mathrm{HBUP\_z14}} &= V_{\mathrm{cell\_z14}} \cdot \mathrm{PS}_{\mathrm{HB}} \cdot f_{\mathrm{D\_o2}} \cdot \mathopen{}\left(\mathrm{hbo2}_{\mathrm{vas\_z14}} - \frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{z14\_cell}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{z14\_cell}}}{K_{\mathrm{O2}} \cdot \alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{z14\_cell}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{z14\_cell}}}{K_{\mathrm{O2}} \cdot \alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}\right) \\[1ex]
v_{\mathrm{HBUP\_z15}} &= V_{\mathrm{cell\_z15}} \cdot \mathrm{PS}_{\mathrm{HB}} \cdot f_{\mathrm{D\_o2}} \cdot \mathopen{}\left(\mathrm{hbo2}_{\mathrm{vas\_z15}} - \frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{z15\_cell}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{z15\_cell}}}{K_{\mathrm{O2}} \cdot \alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{z15\_cell}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{z15\_cell}}}{K_{\mathrm{O2}} \cdot \alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}\right) \\[1ex]
v_{\mathrm{HBUP\_z16}} &= V_{\mathrm{cell\_z16}} \cdot \mathrm{PS}_{\mathrm{HB}} \cdot f_{\mathrm{D\_o2}} \cdot \mathopen{}\left(\mathrm{hbo2}_{\mathrm{vas\_z16}} - \frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{z16\_cell}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{z16\_cell}}}{K_{\mathrm{O2}} \cdot \alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{z16\_cell}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{z16\_cell}}}{K_{\mathrm{O2}} \cdot \alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}\right) \\[1ex]
v_{\mathrm{HBUP\_z17}} &= V_{\mathrm{cell\_z17}} \cdot \mathrm{PS}_{\mathrm{HB}} \cdot f_{\mathrm{D\_o2}} \cdot \mathopen{}\left(\mathrm{hbo2}_{\mathrm{vas\_z17}} - \frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{z17\_cell}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{z17\_cell}}}{K_{\mathrm{O2}} \cdot \alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{z17\_cell}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{z17\_cell}}}{K_{\mathrm{O2}} \cdot \alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}\right) \\[1ex]
v_{\mathrm{HBUP\_z18}} &= V_{\mathrm{cell\_z18}} \cdot \mathrm{PS}_{\mathrm{HB}} \cdot f_{\mathrm{D\_o2}} \cdot \mathopen{}\left(\mathrm{hbo2}_{\mathrm{vas\_z18}} - \frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{z18\_cell}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{z18\_cell}}}{K_{\mathrm{O2}} \cdot \alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{z18\_cell}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{z18\_cell}}}{K_{\mathrm{O2}} \cdot \alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}\right) \\[1ex]
v_{\mathrm{HBUP\_z19}} &= V_{\mathrm{cell\_z19}} \cdot \mathrm{PS}_{\mathrm{HB}} \cdot f_{\mathrm{D\_o2}} \cdot \mathopen{}\left(\mathrm{hbo2}_{\mathrm{vas\_z19}} - \frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{z19\_cell}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{z19\_cell}}}{K_{\mathrm{O2}} \cdot \alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{z19\_cell}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{z19\_cell}}}{K_{\mathrm{O2}} \cdot \alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}\right) \\[1ex]
v_{\mathrm{HBUP\_z20}} &= V_{\mathrm{cell\_z20}} \cdot \mathrm{PS}_{\mathrm{HB}} \cdot f_{\mathrm{D\_o2}} \cdot \mathopen{}\left(\mathrm{hbo2}_{\mathrm{vas\_z20}} - \frac{\mathrm{Hb}_{\mathrm{T}} \cdot \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{z20\_cell}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{z20\_cell}}}{K_{\mathrm{O2}} \cdot \alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}{\mathrm{HB}_{\mathrm{P50}}^{\mathrm{HB}_{\mathrm{n}}} + \mathopen{}\left(\begin{cases} 0 & \text{if } \mathrm{o2}_{\mathrm{z20\_cell}} \leq 0 \\ \frac{\mathrm{o2}_{\mathrm{z20\_cell}}}{K_{\mathrm{O2}} \cdot \alpha_{\mathrm{o2}}} & \text{otherwise} \end{cases}\right)^{\mathrm{HB}_{\mathrm{n}}}}\right) \\[1ex]
v_{\mathrm{BUF\_z1}} &= V_{\mathrm{vas\_z1}} \cdot k_{\mathrm{co2}} \cdot \mathopen{}\left(\frac{h_{\mathrm{vas\_z1}} \cdot \mathrm{hco3}_{\mathrm{vas\_z1}}}{\mathrm{Ka}_{\mathrm{hco3}}} - \mathrm{co2}_{\mathrm{vas\_z1}}\right) \\[1ex]
v_{\mathrm{GLCIM\_z1}} &= \frac{\frac{\mathrm{M01}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z1}} \cdot V_{\mathrm{cell\_z1}} \cdot \mathrm{GLCIM}_{\mathrm{Vmax}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}} \cdot \mathopen{}\left(\mathrm{glc}_{\mathrm{vas\_z1}} - \mathrm{glc}_{\mathrm{z1\_cell}}\right)}{1 + \frac{\mathrm{glc}_{\mathrm{vas\_z1}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}} + \frac{\mathrm{glc}_{\mathrm{z1\_cell}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}}} \\[1ex]
v_{\mathrm{O2IM\_z1}} &= V_{\mathrm{cell\_z1}} \cdot \mathrm{PS}_{\mathrm{O2}} \cdot f_{\mathrm{D\_o2}} \cdot \mathopen{}\left(K_{\mathrm{O2}} \cdot \mathrm{o2}_{\mathrm{vas\_z1}} - \mathrm{o2}_{\mathrm{z1\_cell}}\right) \\[1ex]
v_{\mathrm{LACEX\_z1}} &= \frac{\frac{\mathrm{M01}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z1}} \cdot V_{\mathrm{cell\_z1}} \cdot \mathrm{LACEX}_{\mathrm{Vmax}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}} \cdot \mathopen{}\left(\mathrm{lac}_{\mathrm{z1\_cell}} - \frac{\mathrm{lac}_{\mathrm{vas\_z1}} \cdot h_{\mathrm{vas\_z1}}}{\mathrm{LACEX}_{\mathrm{h\_cell}}}\right)}{1 + \frac{\mathrm{lac}_{\mathrm{z1\_cell}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}} + \frac{\mathrm{lac}_{\mathrm{vas\_z1}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}}} \\[1ex]
v_{\mathrm{GLGP\_z1}} &= \frac{\mathrm{M01}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z1}} \cdot V_{\mathrm{cell\_z1}} \cdot \mathrm{GLGP}_{\mathrm{Vmax}} \cdot \mathrm{glyc}_{\mathrm{z1\_cell}}}{\mathrm{GLGP}_{\mathrm{Km\_glyc}} + \mathrm{glyc}_{\mathrm{z1\_cell}}} \\[1ex]
v_{\mathrm{GLC2PYR\_z1}} &= \frac{\frac{\frac{\frac{\mathrm{M01}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z1}} \cdot V_{\mathrm{cell\_z1}} \cdot \mathrm{GLC2PYR}_{\mathrm{Vmax}} \cdot \mathrm{glc}_{\mathrm{z1\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_glc}} + \mathrm{glc}_{\mathrm{z1\_cell}}} \cdot \mathrm{adp}_{\mathrm{z1\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_adp}} + \mathrm{adp}_{\mathrm{z1\_cell}}} \cdot \mathrm{nad}_{\mathrm{z1\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z1\_cell}}} \cdot 1}{1 + \mathopen{}\left(\frac{\mathopen{}\left| \mathrm{atp}_{\mathrm{z1\_cell}} \right|}{\mathrm{GLC2PYR}_{\mathrm{Ki\_atp}}}\right)^{\mathrm{GLC2PYR}_{\mathrm{n\_atp}}}} \\[1ex]
v_{\mathrm{LDH\_z1}} &= \frac{\frac{\mathrm{M01}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z1}} \cdot V_{\mathrm{cell\_z1}} \cdot \mathrm{LDH}_{\mathrm{Vmax}}}{\mathrm{LDH}_{\mathrm{Km\_pyr}} \cdot \mathrm{LDH}_{\mathrm{Km\_nadh}}} \cdot \mathopen{}\left(\mathrm{pyr}_{\mathrm{z1\_cell}} \cdot \mathrm{nadh}_{\mathrm{z1\_cell}} - \frac{\mathrm{lac}_{\mathrm{z1\_cell}} \cdot \mathrm{nad}_{\mathrm{z1\_cell}}}{\mathrm{LDH}_{\mathrm{Keq}}}\right)}{\mathopen{}\left(1 + \frac{\mathrm{pyr}_{\mathrm{z1\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_pyr}}} + \frac{\mathrm{lac}_{\mathrm{z1\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_lac}}}\right) \cdot \mathopen{}\left(1 + \frac{\mathrm{nadh}_{\mathrm{z1\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_nadh}}} + \frac{\mathrm{nad}_{\mathrm{z1\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_nad}}}\right)} \\[1ex]
v_{\mathrm{ATPU\_z1}} &= \frac{\mathrm{M01}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z1}} \cdot V_{\mathrm{cell\_z1}} \cdot \mathrm{ATPU}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z1\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z1\_cell}}} \\[1ex]
v_{\mathrm{TCA\_z1}} &= \frac{\frac{\mathrm{M01}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z1}} \cdot V_{\mathrm{cell\_z1}} \cdot \mathrm{TCA}_{\mathrm{Vmax}} \cdot \mathrm{pyr}_{\mathrm{z1\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_pyr}} + \mathrm{pyr}_{\mathrm{z1\_cell}}} \cdot \mathrm{nad}_{\mathrm{z1\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z1\_cell}}} \cdot \mathopen{}\left(1 - \mathrm{WI}_{\mathrm{ox}} \cdot s_{\mathrm{wi}}\right) \\[1ex]
v_{\mathrm{OXPHOS\_z1}} &= \frac{\frac{\frac{\mathrm{M01}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z1}} \cdot V_{\mathrm{cell\_z1}} \cdot \mathrm{OXPHOS}_{\mathrm{Vmax}} \cdot \mathrm{nadh}_{\mathrm{z1\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_nadh}} + \mathrm{nadh}_{\mathrm{z1\_cell}}} \cdot \mathrm{o2}_{\mathrm{z1\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z1\_cell}}} \cdot \mathrm{adp}_{\mathrm{z1\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_adp}} + \mathrm{adp}_{\mathrm{z1\_cell}}} \cdot \mathopen{}\left(1 - \mathrm{WI}_{\mathrm{ox}} \cdot s_{\mathrm{wi}}\right) \\[1ex]
v_{\mathrm{ROSP\_z1}} &= \frac{\frac{\mathrm{M01}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z1}} \cdot V_{\mathrm{cell\_z1}} \cdot \mathrm{ROSP}_{\mathrm{Vmax}} \cdot \mathrm{nadh}_{\mathrm{z1\_cell}}}{\mathrm{ROSP}_{\mathrm{Km\_nadh}} + \mathrm{nadh}_{\mathrm{z1\_cell}}} \cdot \mathrm{o2}_{\mathrm{z1\_cell}}}{\mathrm{ROSP}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z1\_cell}}} \cdot s_{\mathrm{hyp\_z1}} \cdot s_{\mathrm{sig\_z1}} \\[1ex]
v_{\mathrm{ROSDETOX\_z1}} &= \frac{\mathrm{M01}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z1}} \cdot V_{\mathrm{cell\_z1}} \cdot \mathrm{ROSDETOX}_{\mathrm{k}} \cdot \mathrm{gsh}_{\mathrm{z1\_cell}} \cdot \mathrm{ros}_{\mathrm{z1\_cell}}}{\mathrm{ROSDETOX}_{\mathrm{Km\_ros}} + \mathrm{ros}_{\mathrm{z1\_cell}}} \\[1ex]
v_{\mathrm{GR\_z1}} &= \frac{\mathrm{M01}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z1}} \cdot V_{\mathrm{cell\_z1}} \cdot \mathrm{GR}_{\mathrm{k}} \cdot \mathrm{gssg}_{\mathrm{z1\_cell}} \cdot \mathrm{nadph}_{\mathrm{z1\_cell}}}{\mathrm{GR}_{\mathrm{Km\_nadph}} + \mathrm{nadph}_{\mathrm{z1\_cell}}} \\[1ex]
v_{\mathrm{PPP\_z1}} &= \frac{\frac{\mathrm{M01}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z1}} \cdot V_{\mathrm{cell\_z1}} \cdot \mathrm{PPP}_{\mathrm{Vmax}} \cdot \mathrm{glc}_{\mathrm{z1\_cell}}}{\mathrm{PPP}_{\mathrm{Km\_glc}} + \mathrm{glc}_{\mathrm{z1\_cell}}} \cdot \mathrm{nadp}_{\mathrm{z1\_cell}}}{\mathrm{PPP}_{\mathrm{Km\_nadp}} + \mathrm{nadp}_{\mathrm{z1\_cell}}} \\[1ex]
v_{\mathrm{ALTD\_z1}} &= v_{\mathrm{nec\_z1}} \cdot \mathrm{alt}_{\mathrm{z1\_cell}} \cdot V_{\mathrm{cell\_z1}} \\[1ex]
v_{\mathrm{ALTR\_z1}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{alt}_{\mathrm{z1\_dead}} \cdot V_{\mathrm{cell\_z1}} \\[1ex]
v_{\mathrm{ASTD\_z1}} &= v_{\mathrm{nec\_z1}} \cdot \mathrm{ast}_{\mathrm{z1\_cell}} \cdot V_{\mathrm{cell\_z1}} \\[1ex]
v_{\mathrm{ASTR\_z1}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{ast}_{\mathrm{z1\_dead}} \cdot V_{\mathrm{cell\_z1}} \\[1ex]
v_{\mathrm{LDHD\_z1}} &= v_{\mathrm{nec\_z1}} \cdot \mathrm{ldh}_{\mathrm{z1\_cell}} \cdot V_{\mathrm{cell\_z1}} \\[1ex]
v_{\mathrm{LDHR\_z1}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{ldh}_{\mathrm{z1\_dead}} \cdot V_{\mathrm{cell\_z1}} \\[1ex]
v_{\mathrm{KD\_z1}} &= v_{\mathrm{nec\_z1}} \cdot k_{\mathrm{z1\_cell}} \cdot V_{\mathrm{cell\_z1}} \\[1ex]
v_{\mathrm{KR\_z1}} &= \mathrm{KR}_{\mathrm{k}} \cdot k_{\mathrm{z1\_dead}} \cdot V_{\mathrm{cell\_z1}} \\[1ex]
v_{\mathrm{NTCP\_z1}} &= \frac{\mathrm{M01}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z1}} \cdot V_{\mathrm{cell\_z1}} \cdot \mathrm{NTCP}_{\mathrm{Vmax}} \cdot \mathrm{tca}_{\mathrm{vas\_z1}}}{\mathrm{NTCP}_{\mathrm{Km}} + \mathrm{tca}_{\mathrm{vas\_z1}}} \\[1ex]
v_{\mathrm{BSEP\_z1}} &= \frac{\frac{\mathrm{M01}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z1}} \cdot V_{\mathrm{cell\_z1}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z1\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z1\_cell}}} \cdot \mathrm{atp}_{\mathrm{z1\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z1\_cell}}} \\[1ex]
v_{\mathrm{REP\_z1}} &= \frac{f_{\mathrm{alive\_z1}} \cdot V_{\mathrm{cell\_z1}} \cdot \mathrm{M01}_{\mathrm{\_f\_T}} \cdot \mathrm{REP}_{\mathrm{Vmax}} \cdot \mathrm{rep}_{\mathrm{z1}} \cdot \mathrm{atp}_{\mathrm{z1\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z1\_cell}}} \\[1ex]
v_{\mathrm{SDH\_z1}} &= \frac{\mathrm{M01}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z1}} \cdot V_{\mathrm{cell\_z1}} \cdot \mathrm{SDH}_{\mathrm{k}} \cdot \mathrm{suc}_{\mathrm{z1\_cell}} \cdot \mathrm{o2}_{\mathrm{z1\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z1\_cell}}} \\[1ex]
v_{\mathrm{RET\_z1}} &= \frac{\mathrm{RET}_{\mathrm{f}} \cdot \mathrm{M01}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z1}} \cdot V_{\mathrm{cell\_z1}} \cdot \mathrm{SDH}_{\mathrm{k}} \cdot \mathrm{suc}_{\mathrm{z1\_cell}} \cdot \mathrm{o2}_{\mathrm{z1\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z1\_cell}}} \\[1ex]
v_{\mathrm{FAO\_z1}} &= \frac{\frac{\mathrm{M01}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z1}} \cdot V_{\mathrm{cell\_z1}} \cdot \mathrm{FAO}_{\mathrm{Vmax}} \cdot \mathrm{fa}_{\mathrm{z1\_cell}}}{\mathrm{FAO}_{\mathrm{Km\_fa}} + \mathrm{fa}_{\mathrm{z1\_cell}}} \cdot \mathrm{nad}_{\mathrm{z1\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z1\_cell}}} \\[1ex]
v_{\mathrm{DAMPR\_z1}} &= \mathrm{M01}_{\mathrm{\_f\_T}} \cdot V_{\mathrm{cell\_z1}} \cdot \mathrm{HMGB1X}_{\mathrm{k}} \cdot \mathrm{hmgb1c}_{\mathrm{z1\_cell}} \\[1ex]
v_{\mathrm{DAMPD\_z1}} &= v_{\mathrm{nec\_z1}} \cdot f_{\mathrm{alive\_z1}} \cdot \mathrm{DAMP}_{\mathrm{content}} \cdot V_{\mathrm{cell\_z1}} \\[1ex]
v_{\mathrm{HMGB1R\_z1}} &= \mathrm{M01}_{\mathrm{\_f\_T}} \cdot V_{\mathrm{cell\_z1}} \cdot \mathrm{HMGB1R}_{\mathrm{k}} \cdot \mathrm{hmgb1}_{\mathrm{z1\_cell}} \cdot \mathopen{}\left(1 - \mathopen{}\left(1 - s_{\mathrm{hyp\_z1}}\right) \cdot \mathopen{}\left(1 - \frac{\mathrm{ros}_{\mathrm{z1\_cell}}}{\mathrm{HMGB1R}_{\mathrm{Km\_ros}} + \mathrm{ros}_{\mathrm{z1\_cell}}}\right)\right) \\[1ex]
v_{\mathrm{HMGB1D\_z1}} &= v_{\mathrm{nec\_z1}} \cdot \mathrm{hmgb1}_{\mathrm{z1\_cell}} \cdot V_{\mathrm{cell\_z1}} \\[1ex]
v_{\mathrm{HMGB1CD\_z1}} &= v_{\mathrm{nec\_z1}} \cdot \mathrm{hmgb1c}_{\mathrm{z1\_cell}} \cdot V_{\mathrm{cell\_z1}} \\[1ex]
v_{\mathrm{BUF\_z2}} &= V_{\mathrm{vas\_z2}} \cdot k_{\mathrm{co2}} \cdot \mathopen{}\left(\frac{h_{\mathrm{vas\_z2}} \cdot \mathrm{hco3}_{\mathrm{vas\_z2}}}{\mathrm{Ka}_{\mathrm{hco3}}} - \mathrm{co2}_{\mathrm{vas\_z2}}\right) \\[1ex]
v_{\mathrm{GLCIM\_z2}} &= \frac{\frac{\mathrm{M02}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z2}} \cdot V_{\mathrm{cell\_z2}} \cdot \mathrm{GLCIM}_{\mathrm{Vmax}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}} \cdot \mathopen{}\left(\mathrm{glc}_{\mathrm{vas\_z2}} - \mathrm{glc}_{\mathrm{z2\_cell}}\right)}{1 + \frac{\mathrm{glc}_{\mathrm{vas\_z2}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}} + \frac{\mathrm{glc}_{\mathrm{z2\_cell}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}}} \\[1ex]
v_{\mathrm{O2IM\_z2}} &= V_{\mathrm{cell\_z2}} \cdot \mathrm{PS}_{\mathrm{O2}} \cdot f_{\mathrm{D\_o2}} \cdot \mathopen{}\left(K_{\mathrm{O2}} \cdot \mathrm{o2}_{\mathrm{vas\_z2}} - \mathrm{o2}_{\mathrm{z2\_cell}}\right) \\[1ex]
v_{\mathrm{LACEX\_z2}} &= \frac{\frac{\mathrm{M02}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z2}} \cdot V_{\mathrm{cell\_z2}} \cdot \mathrm{LACEX}_{\mathrm{Vmax}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}} \cdot \mathopen{}\left(\mathrm{lac}_{\mathrm{z2\_cell}} - \frac{\mathrm{lac}_{\mathrm{vas\_z2}} \cdot h_{\mathrm{vas\_z2}}}{\mathrm{LACEX}_{\mathrm{h\_cell}}}\right)}{1 + \frac{\mathrm{lac}_{\mathrm{z2\_cell}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}} + \frac{\mathrm{lac}_{\mathrm{vas\_z2}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}}} \\[1ex]
v_{\mathrm{GLGP\_z2}} &= \frac{\mathrm{M02}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z2}} \cdot V_{\mathrm{cell\_z2}} \cdot \mathrm{GLGP}_{\mathrm{Vmax}} \cdot \mathrm{glyc}_{\mathrm{z2\_cell}}}{\mathrm{GLGP}_{\mathrm{Km\_glyc}} + \mathrm{glyc}_{\mathrm{z2\_cell}}} \\[1ex]
v_{\mathrm{GLC2PYR\_z2}} &= \frac{\frac{\frac{\frac{\mathrm{M02}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z2}} \cdot V_{\mathrm{cell\_z2}} \cdot \mathrm{GLC2PYR}_{\mathrm{Vmax}} \cdot \mathrm{glc}_{\mathrm{z2\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_glc}} + \mathrm{glc}_{\mathrm{z2\_cell}}} \cdot \mathrm{adp}_{\mathrm{z2\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_adp}} + \mathrm{adp}_{\mathrm{z2\_cell}}} \cdot \mathrm{nad}_{\mathrm{z2\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z2\_cell}}} \cdot 1}{1 + \mathopen{}\left(\frac{\mathopen{}\left| \mathrm{atp}_{\mathrm{z2\_cell}} \right|}{\mathrm{GLC2PYR}_{\mathrm{Ki\_atp}}}\right)^{\mathrm{GLC2PYR}_{\mathrm{n\_atp}}}} \\[1ex]
v_{\mathrm{LDH\_z2}} &= \frac{\frac{\mathrm{M02}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z2}} \cdot V_{\mathrm{cell\_z2}} \cdot \mathrm{LDH}_{\mathrm{Vmax}}}{\mathrm{LDH}_{\mathrm{Km\_pyr}} \cdot \mathrm{LDH}_{\mathrm{Km\_nadh}}} \cdot \mathopen{}\left(\mathrm{pyr}_{\mathrm{z2\_cell}} \cdot \mathrm{nadh}_{\mathrm{z2\_cell}} - \frac{\mathrm{lac}_{\mathrm{z2\_cell}} \cdot \mathrm{nad}_{\mathrm{z2\_cell}}}{\mathrm{LDH}_{\mathrm{Keq}}}\right)}{\mathopen{}\left(1 + \frac{\mathrm{pyr}_{\mathrm{z2\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_pyr}}} + \frac{\mathrm{lac}_{\mathrm{z2\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_lac}}}\right) \cdot \mathopen{}\left(1 + \frac{\mathrm{nadh}_{\mathrm{z2\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_nadh}}} + \frac{\mathrm{nad}_{\mathrm{z2\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_nad}}}\right)} \\[1ex]
v_{\mathrm{ATPU\_z2}} &= \frac{\mathrm{M02}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z2}} \cdot V_{\mathrm{cell\_z2}} \cdot \mathrm{ATPU}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z2\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z2\_cell}}} \\[1ex]
v_{\mathrm{TCA\_z2}} &= \frac{\frac{\mathrm{M02}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z2}} \cdot V_{\mathrm{cell\_z2}} \cdot \mathrm{TCA}_{\mathrm{Vmax}} \cdot \mathrm{pyr}_{\mathrm{z2\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_pyr}} + \mathrm{pyr}_{\mathrm{z2\_cell}}} \cdot \mathrm{nad}_{\mathrm{z2\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z2\_cell}}} \cdot \mathopen{}\left(1 - \mathrm{WI}_{\mathrm{ox}} \cdot s_{\mathrm{wi}}\right) \\[1ex]
v_{\mathrm{OXPHOS\_z2}} &= \frac{\frac{\frac{\mathrm{M02}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z2}} \cdot V_{\mathrm{cell\_z2}} \cdot \mathrm{OXPHOS}_{\mathrm{Vmax}} \cdot \mathrm{nadh}_{\mathrm{z2\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_nadh}} + \mathrm{nadh}_{\mathrm{z2\_cell}}} \cdot \mathrm{o2}_{\mathrm{z2\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z2\_cell}}} \cdot \mathrm{adp}_{\mathrm{z2\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_adp}} + \mathrm{adp}_{\mathrm{z2\_cell}}} \cdot \mathopen{}\left(1 - \mathrm{WI}_{\mathrm{ox}} \cdot s_{\mathrm{wi}}\right) \\[1ex]
v_{\mathrm{ROSP\_z2}} &= \frac{\frac{\mathrm{M02}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z2}} \cdot V_{\mathrm{cell\_z2}} \cdot \mathrm{ROSP}_{\mathrm{Vmax}} \cdot \mathrm{nadh}_{\mathrm{z2\_cell}}}{\mathrm{ROSP}_{\mathrm{Km\_nadh}} + \mathrm{nadh}_{\mathrm{z2\_cell}}} \cdot \mathrm{o2}_{\mathrm{z2\_cell}}}{\mathrm{ROSP}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z2\_cell}}} \cdot s_{\mathrm{hyp\_z2}} \cdot s_{\mathrm{sig\_z2}} \\[1ex]
v_{\mathrm{ROSDETOX\_z2}} &= \frac{\mathrm{M02}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z2}} \cdot V_{\mathrm{cell\_z2}} \cdot \mathrm{ROSDETOX}_{\mathrm{k}} \cdot \mathrm{gsh}_{\mathrm{z2\_cell}} \cdot \mathrm{ros}_{\mathrm{z2\_cell}}}{\mathrm{ROSDETOX}_{\mathrm{Km\_ros}} + \mathrm{ros}_{\mathrm{z2\_cell}}} \\[1ex]
v_{\mathrm{GR\_z2}} &= \frac{\mathrm{M02}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z2}} \cdot V_{\mathrm{cell\_z2}} \cdot \mathrm{GR}_{\mathrm{k}} \cdot \mathrm{gssg}_{\mathrm{z2\_cell}} \cdot \mathrm{nadph}_{\mathrm{z2\_cell}}}{\mathrm{GR}_{\mathrm{Km\_nadph}} + \mathrm{nadph}_{\mathrm{z2\_cell}}} \\[1ex]
v_{\mathrm{PPP\_z2}} &= \frac{\frac{\mathrm{M02}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z2}} \cdot V_{\mathrm{cell\_z2}} \cdot \mathrm{PPP}_{\mathrm{Vmax}} \cdot \mathrm{glc}_{\mathrm{z2\_cell}}}{\mathrm{PPP}_{\mathrm{Km\_glc}} + \mathrm{glc}_{\mathrm{z2\_cell}}} \cdot \mathrm{nadp}_{\mathrm{z2\_cell}}}{\mathrm{PPP}_{\mathrm{Km\_nadp}} + \mathrm{nadp}_{\mathrm{z2\_cell}}} \\[1ex]
v_{\mathrm{ALTD\_z2}} &= v_{\mathrm{nec\_z2}} \cdot \mathrm{alt}_{\mathrm{z2\_cell}} \cdot V_{\mathrm{cell\_z2}} \\[1ex]
v_{\mathrm{ALTR\_z2}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{alt}_{\mathrm{z2\_dead}} \cdot V_{\mathrm{cell\_z2}} \\[1ex]
v_{\mathrm{ASTD\_z2}} &= v_{\mathrm{nec\_z2}} \cdot \mathrm{ast}_{\mathrm{z2\_cell}} \cdot V_{\mathrm{cell\_z2}} \\[1ex]
v_{\mathrm{ASTR\_z2}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{ast}_{\mathrm{z2\_dead}} \cdot V_{\mathrm{cell\_z2}} \\[1ex]
v_{\mathrm{LDHD\_z2}} &= v_{\mathrm{nec\_z2}} \cdot \mathrm{ldh}_{\mathrm{z2\_cell}} \cdot V_{\mathrm{cell\_z2}} \\[1ex]
v_{\mathrm{LDHR\_z2}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{ldh}_{\mathrm{z2\_dead}} \cdot V_{\mathrm{cell\_z2}} \\[1ex]
v_{\mathrm{KD\_z2}} &= v_{\mathrm{nec\_z2}} \cdot k_{\mathrm{z2\_cell}} \cdot V_{\mathrm{cell\_z2}} \\[1ex]
v_{\mathrm{KR\_z2}} &= \mathrm{KR}_{\mathrm{k}} \cdot k_{\mathrm{z2\_dead}} \cdot V_{\mathrm{cell\_z2}} \\[1ex]
v_{\mathrm{NTCP\_z2}} &= \frac{\mathrm{M02}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z2}} \cdot V_{\mathrm{cell\_z2}} \cdot \mathrm{NTCP}_{\mathrm{Vmax}} \cdot \mathrm{tca}_{\mathrm{vas\_z2}}}{\mathrm{NTCP}_{\mathrm{Km}} + \mathrm{tca}_{\mathrm{vas\_z2}}} \\[1ex]
v_{\mathrm{BSEP\_z2}} &= \frac{\frac{\mathrm{M02}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z2}} \cdot V_{\mathrm{cell\_z2}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z2\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z2\_cell}}} \cdot \mathrm{atp}_{\mathrm{z2\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z2\_cell}}} \\[1ex]
v_{\mathrm{REP\_z2}} &= \frac{f_{\mathrm{alive\_z2}} \cdot V_{\mathrm{cell\_z2}} \cdot \mathrm{M02}_{\mathrm{\_f\_T}} \cdot \mathrm{REP}_{\mathrm{Vmax}} \cdot \mathrm{rep}_{\mathrm{z2}} \cdot \mathrm{atp}_{\mathrm{z2\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z2\_cell}}} \\[1ex]
v_{\mathrm{SDH\_z2}} &= \frac{\mathrm{M02}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z2}} \cdot V_{\mathrm{cell\_z2}} \cdot \mathrm{SDH}_{\mathrm{k}} \cdot \mathrm{suc}_{\mathrm{z2\_cell}} \cdot \mathrm{o2}_{\mathrm{z2\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z2\_cell}}} \\[1ex]
v_{\mathrm{RET\_z2}} &= \frac{\mathrm{RET}_{\mathrm{f}} \cdot \mathrm{M02}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z2}} \cdot V_{\mathrm{cell\_z2}} \cdot \mathrm{SDH}_{\mathrm{k}} \cdot \mathrm{suc}_{\mathrm{z2\_cell}} \cdot \mathrm{o2}_{\mathrm{z2\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z2\_cell}}} \\[1ex]
v_{\mathrm{FAO\_z2}} &= \frac{\frac{\mathrm{M02}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z2}} \cdot V_{\mathrm{cell\_z2}} \cdot \mathrm{FAO}_{\mathrm{Vmax}} \cdot \mathrm{fa}_{\mathrm{z2\_cell}}}{\mathrm{FAO}_{\mathrm{Km\_fa}} + \mathrm{fa}_{\mathrm{z2\_cell}}} \cdot \mathrm{nad}_{\mathrm{z2\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z2\_cell}}} \\[1ex]
v_{\mathrm{DAMPR\_z2}} &= \mathrm{M02}_{\mathrm{\_f\_T}} \cdot V_{\mathrm{cell\_z2}} \cdot \mathrm{HMGB1X}_{\mathrm{k}} \cdot \mathrm{hmgb1c}_{\mathrm{z2\_cell}} \\[1ex]
v_{\mathrm{DAMPD\_z2}} &= v_{\mathrm{nec\_z2}} \cdot f_{\mathrm{alive\_z2}} \cdot \mathrm{DAMP}_{\mathrm{content}} \cdot V_{\mathrm{cell\_z2}} \\[1ex]
v_{\mathrm{HMGB1R\_z2}} &= \mathrm{M02}_{\mathrm{\_f\_T}} \cdot V_{\mathrm{cell\_z2}} \cdot \mathrm{HMGB1R}_{\mathrm{k}} \cdot \mathrm{hmgb1}_{\mathrm{z2\_cell}} \cdot \mathopen{}\left(1 - \mathopen{}\left(1 - s_{\mathrm{hyp\_z2}}\right) \cdot \mathopen{}\left(1 - \frac{\mathrm{ros}_{\mathrm{z2\_cell}}}{\mathrm{HMGB1R}_{\mathrm{Km\_ros}} + \mathrm{ros}_{\mathrm{z2\_cell}}}\right)\right) \\[1ex]
v_{\mathrm{HMGB1D\_z2}} &= v_{\mathrm{nec\_z2}} \cdot \mathrm{hmgb1}_{\mathrm{z2\_cell}} \cdot V_{\mathrm{cell\_z2}} \\[1ex]
v_{\mathrm{HMGB1CD\_z2}} &= v_{\mathrm{nec\_z2}} \cdot \mathrm{hmgb1c}_{\mathrm{z2\_cell}} \cdot V_{\mathrm{cell\_z2}} \\[1ex]
v_{\mathrm{BUF\_z3}} &= V_{\mathrm{vas\_z3}} \cdot k_{\mathrm{co2}} \cdot \mathopen{}\left(\frac{h_{\mathrm{vas\_z3}} \cdot \mathrm{hco3}_{\mathrm{vas\_z3}}}{\mathrm{Ka}_{\mathrm{hco3}}} - \mathrm{co2}_{\mathrm{vas\_z3}}\right) \\[1ex]
v_{\mathrm{GLCIM\_z3}} &= \frac{\frac{\mathrm{M03}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z3}} \cdot V_{\mathrm{cell\_z3}} \cdot \mathrm{GLCIM}_{\mathrm{Vmax}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}} \cdot \mathopen{}\left(\mathrm{glc}_{\mathrm{vas\_z3}} - \mathrm{glc}_{\mathrm{z3\_cell}}\right)}{1 + \frac{\mathrm{glc}_{\mathrm{vas\_z3}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}} + \frac{\mathrm{glc}_{\mathrm{z3\_cell}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}}} \\[1ex]
v_{\mathrm{O2IM\_z3}} &= V_{\mathrm{cell\_z3}} \cdot \mathrm{PS}_{\mathrm{O2}} \cdot f_{\mathrm{D\_o2}} \cdot \mathopen{}\left(K_{\mathrm{O2}} \cdot \mathrm{o2}_{\mathrm{vas\_z3}} - \mathrm{o2}_{\mathrm{z3\_cell}}\right) \\[1ex]
v_{\mathrm{LACEX\_z3}} &= \frac{\frac{\mathrm{M03}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z3}} \cdot V_{\mathrm{cell\_z3}} \cdot \mathrm{LACEX}_{\mathrm{Vmax}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}} \cdot \mathopen{}\left(\mathrm{lac}_{\mathrm{z3\_cell}} - \frac{\mathrm{lac}_{\mathrm{vas\_z3}} \cdot h_{\mathrm{vas\_z3}}}{\mathrm{LACEX}_{\mathrm{h\_cell}}}\right)}{1 + \frac{\mathrm{lac}_{\mathrm{z3\_cell}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}} + \frac{\mathrm{lac}_{\mathrm{vas\_z3}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}}} \\[1ex]
v_{\mathrm{GLGP\_z3}} &= \frac{\mathrm{M03}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z3}} \cdot V_{\mathrm{cell\_z3}} \cdot \mathrm{GLGP}_{\mathrm{Vmax}} \cdot \mathrm{glyc}_{\mathrm{z3\_cell}}}{\mathrm{GLGP}_{\mathrm{Km\_glyc}} + \mathrm{glyc}_{\mathrm{z3\_cell}}} \\[1ex]
v_{\mathrm{GLC2PYR\_z3}} &= \frac{\frac{\frac{\frac{\mathrm{M03}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z3}} \cdot V_{\mathrm{cell\_z3}} \cdot \mathrm{GLC2PYR}_{\mathrm{Vmax}} \cdot \mathrm{glc}_{\mathrm{z3\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_glc}} + \mathrm{glc}_{\mathrm{z3\_cell}}} \cdot \mathrm{adp}_{\mathrm{z3\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_adp}} + \mathrm{adp}_{\mathrm{z3\_cell}}} \cdot \mathrm{nad}_{\mathrm{z3\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z3\_cell}}} \cdot 1}{1 + \mathopen{}\left(\frac{\mathopen{}\left| \mathrm{atp}_{\mathrm{z3\_cell}} \right|}{\mathrm{GLC2PYR}_{\mathrm{Ki\_atp}}}\right)^{\mathrm{GLC2PYR}_{\mathrm{n\_atp}}}} \\[1ex]
v_{\mathrm{LDH\_z3}} &= \frac{\frac{\mathrm{M03}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z3}} \cdot V_{\mathrm{cell\_z3}} \cdot \mathrm{LDH}_{\mathrm{Vmax}}}{\mathrm{LDH}_{\mathrm{Km\_pyr}} \cdot \mathrm{LDH}_{\mathrm{Km\_nadh}}} \cdot \mathopen{}\left(\mathrm{pyr}_{\mathrm{z3\_cell}} \cdot \mathrm{nadh}_{\mathrm{z3\_cell}} - \frac{\mathrm{lac}_{\mathrm{z3\_cell}} \cdot \mathrm{nad}_{\mathrm{z3\_cell}}}{\mathrm{LDH}_{\mathrm{Keq}}}\right)}{\mathopen{}\left(1 + \frac{\mathrm{pyr}_{\mathrm{z3\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_pyr}}} + \frac{\mathrm{lac}_{\mathrm{z3\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_lac}}}\right) \cdot \mathopen{}\left(1 + \frac{\mathrm{nadh}_{\mathrm{z3\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_nadh}}} + \frac{\mathrm{nad}_{\mathrm{z3\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_nad}}}\right)} \\[1ex]
v_{\mathrm{ATPU\_z3}} &= \frac{\mathrm{M03}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z3}} \cdot V_{\mathrm{cell\_z3}} \cdot \mathrm{ATPU}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z3\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z3\_cell}}} \\[1ex]
v_{\mathrm{TCA\_z3}} &= \frac{\frac{\mathrm{M03}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z3}} \cdot V_{\mathrm{cell\_z3}} \cdot \mathrm{TCA}_{\mathrm{Vmax}} \cdot \mathrm{pyr}_{\mathrm{z3\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_pyr}} + \mathrm{pyr}_{\mathrm{z3\_cell}}} \cdot \mathrm{nad}_{\mathrm{z3\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z3\_cell}}} \cdot \mathopen{}\left(1 - \mathrm{WI}_{\mathrm{ox}} \cdot s_{\mathrm{wi}}\right) \\[1ex]
v_{\mathrm{OXPHOS\_z3}} &= \frac{\frac{\frac{\mathrm{M03}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z3}} \cdot V_{\mathrm{cell\_z3}} \cdot \mathrm{OXPHOS}_{\mathrm{Vmax}} \cdot \mathrm{nadh}_{\mathrm{z3\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_nadh}} + \mathrm{nadh}_{\mathrm{z3\_cell}}} \cdot \mathrm{o2}_{\mathrm{z3\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z3\_cell}}} \cdot \mathrm{adp}_{\mathrm{z3\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_adp}} + \mathrm{adp}_{\mathrm{z3\_cell}}} \cdot \mathopen{}\left(1 - \mathrm{WI}_{\mathrm{ox}} \cdot s_{\mathrm{wi}}\right) \\[1ex]
v_{\mathrm{ROSP\_z3}} &= \frac{\frac{\mathrm{M03}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z3}} \cdot V_{\mathrm{cell\_z3}} \cdot \mathrm{ROSP}_{\mathrm{Vmax}} \cdot \mathrm{nadh}_{\mathrm{z3\_cell}}}{\mathrm{ROSP}_{\mathrm{Km\_nadh}} + \mathrm{nadh}_{\mathrm{z3\_cell}}} \cdot \mathrm{o2}_{\mathrm{z3\_cell}}}{\mathrm{ROSP}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z3\_cell}}} \cdot s_{\mathrm{hyp\_z3}} \cdot s_{\mathrm{sig\_z3}} \\[1ex]
v_{\mathrm{ROSDETOX\_z3}} &= \frac{\mathrm{M03}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z3}} \cdot V_{\mathrm{cell\_z3}} \cdot \mathrm{ROSDETOX}_{\mathrm{k}} \cdot \mathrm{gsh}_{\mathrm{z3\_cell}} \cdot \mathrm{ros}_{\mathrm{z3\_cell}}}{\mathrm{ROSDETOX}_{\mathrm{Km\_ros}} + \mathrm{ros}_{\mathrm{z3\_cell}}} \\[1ex]
v_{\mathrm{GR\_z3}} &= \frac{\mathrm{M03}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z3}} \cdot V_{\mathrm{cell\_z3}} \cdot \mathrm{GR}_{\mathrm{k}} \cdot \mathrm{gssg}_{\mathrm{z3\_cell}} \cdot \mathrm{nadph}_{\mathrm{z3\_cell}}}{\mathrm{GR}_{\mathrm{Km\_nadph}} + \mathrm{nadph}_{\mathrm{z3\_cell}}} \\[1ex]
v_{\mathrm{PPP\_z3}} &= \frac{\frac{\mathrm{M03}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z3}} \cdot V_{\mathrm{cell\_z3}} \cdot \mathrm{PPP}_{\mathrm{Vmax}} \cdot \mathrm{glc}_{\mathrm{z3\_cell}}}{\mathrm{PPP}_{\mathrm{Km\_glc}} + \mathrm{glc}_{\mathrm{z3\_cell}}} \cdot \mathrm{nadp}_{\mathrm{z3\_cell}}}{\mathrm{PPP}_{\mathrm{Km\_nadp}} + \mathrm{nadp}_{\mathrm{z3\_cell}}} \\[1ex]
v_{\mathrm{ALTD\_z3}} &= v_{\mathrm{nec\_z3}} \cdot \mathrm{alt}_{\mathrm{z3\_cell}} \cdot V_{\mathrm{cell\_z3}} \\[1ex]
v_{\mathrm{ALTR\_z3}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{alt}_{\mathrm{z3\_dead}} \cdot V_{\mathrm{cell\_z3}} \\[1ex]
v_{\mathrm{ASTD\_z3}} &= v_{\mathrm{nec\_z3}} \cdot \mathrm{ast}_{\mathrm{z3\_cell}} \cdot V_{\mathrm{cell\_z3}} \\[1ex]
v_{\mathrm{ASTR\_z3}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{ast}_{\mathrm{z3\_dead}} \cdot V_{\mathrm{cell\_z3}} \\[1ex]
v_{\mathrm{LDHD\_z3}} &= v_{\mathrm{nec\_z3}} \cdot \mathrm{ldh}_{\mathrm{z3\_cell}} \cdot V_{\mathrm{cell\_z3}} \\[1ex]
v_{\mathrm{LDHR\_z3}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{ldh}_{\mathrm{z3\_dead}} \cdot V_{\mathrm{cell\_z3}} \\[1ex]
v_{\mathrm{KD\_z3}} &= v_{\mathrm{nec\_z3}} \cdot k_{\mathrm{z3\_cell}} \cdot V_{\mathrm{cell\_z3}} \\[1ex]
v_{\mathrm{KR\_z3}} &= \mathrm{KR}_{\mathrm{k}} \cdot k_{\mathrm{z3\_dead}} \cdot V_{\mathrm{cell\_z3}} \\[1ex]
v_{\mathrm{NTCP\_z3}} &= \frac{\mathrm{M03}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z3}} \cdot V_{\mathrm{cell\_z3}} \cdot \mathrm{NTCP}_{\mathrm{Vmax}} \cdot \mathrm{tca}_{\mathrm{vas\_z3}}}{\mathrm{NTCP}_{\mathrm{Km}} + \mathrm{tca}_{\mathrm{vas\_z3}}} \\[1ex]
v_{\mathrm{BSEP\_z3}} &= \frac{\frac{\mathrm{M03}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z3}} \cdot V_{\mathrm{cell\_z3}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z3\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z3\_cell}}} \cdot \mathrm{atp}_{\mathrm{z3\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z3\_cell}}} \\[1ex]
v_{\mathrm{REP\_z3}} &= \frac{f_{\mathrm{alive\_z3}} \cdot V_{\mathrm{cell\_z3}} \cdot \mathrm{M03}_{\mathrm{\_f\_T}} \cdot \mathrm{REP}_{\mathrm{Vmax}} \cdot \mathrm{rep}_{\mathrm{z3}} \cdot \mathrm{atp}_{\mathrm{z3\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z3\_cell}}} \\[1ex]
v_{\mathrm{SDH\_z3}} &= \frac{\mathrm{M03}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z3}} \cdot V_{\mathrm{cell\_z3}} \cdot \mathrm{SDH}_{\mathrm{k}} \cdot \mathrm{suc}_{\mathrm{z3\_cell}} \cdot \mathrm{o2}_{\mathrm{z3\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z3\_cell}}} \\[1ex]
v_{\mathrm{RET\_z3}} &= \frac{\mathrm{RET}_{\mathrm{f}} \cdot \mathrm{M03}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z3}} \cdot V_{\mathrm{cell\_z3}} \cdot \mathrm{SDH}_{\mathrm{k}} \cdot \mathrm{suc}_{\mathrm{z3\_cell}} \cdot \mathrm{o2}_{\mathrm{z3\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z3\_cell}}} \\[1ex]
v_{\mathrm{FAO\_z3}} &= \frac{\frac{\mathrm{M03}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z3}} \cdot V_{\mathrm{cell\_z3}} \cdot \mathrm{FAO}_{\mathrm{Vmax}} \cdot \mathrm{fa}_{\mathrm{z3\_cell}}}{\mathrm{FAO}_{\mathrm{Km\_fa}} + \mathrm{fa}_{\mathrm{z3\_cell}}} \cdot \mathrm{nad}_{\mathrm{z3\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z3\_cell}}} \\[1ex]
v_{\mathrm{DAMPR\_z3}} &= \mathrm{M03}_{\mathrm{\_f\_T}} \cdot V_{\mathrm{cell\_z3}} \cdot \mathrm{HMGB1X}_{\mathrm{k}} \cdot \mathrm{hmgb1c}_{\mathrm{z3\_cell}} \\[1ex]
v_{\mathrm{DAMPD\_z3}} &= v_{\mathrm{nec\_z3}} \cdot f_{\mathrm{alive\_z3}} \cdot \mathrm{DAMP}_{\mathrm{content}} \cdot V_{\mathrm{cell\_z3}} \\[1ex]
v_{\mathrm{HMGB1R\_z3}} &= \mathrm{M03}_{\mathrm{\_f\_T}} \cdot V_{\mathrm{cell\_z3}} \cdot \mathrm{HMGB1R}_{\mathrm{k}} \cdot \mathrm{hmgb1}_{\mathrm{z3\_cell}} \cdot \mathopen{}\left(1 - \mathopen{}\left(1 - s_{\mathrm{hyp\_z3}}\right) \cdot \mathopen{}\left(1 - \frac{\mathrm{ros}_{\mathrm{z3\_cell}}}{\mathrm{HMGB1R}_{\mathrm{Km\_ros}} + \mathrm{ros}_{\mathrm{z3\_cell}}}\right)\right) \\[1ex]
v_{\mathrm{HMGB1D\_z3}} &= v_{\mathrm{nec\_z3}} \cdot \mathrm{hmgb1}_{\mathrm{z3\_cell}} \cdot V_{\mathrm{cell\_z3}} \\[1ex]
v_{\mathrm{HMGB1CD\_z3}} &= v_{\mathrm{nec\_z3}} \cdot \mathrm{hmgb1c}_{\mathrm{z3\_cell}} \cdot V_{\mathrm{cell\_z3}} \\[1ex]
v_{\mathrm{BUF\_z4}} &= V_{\mathrm{vas\_z4}} \cdot k_{\mathrm{co2}} \cdot \mathopen{}\left(\frac{h_{\mathrm{vas\_z4}} \cdot \mathrm{hco3}_{\mathrm{vas\_z4}}}{\mathrm{Ka}_{\mathrm{hco3}}} - \mathrm{co2}_{\mathrm{vas\_z4}}\right) \\[1ex]
v_{\mathrm{GLCIM\_z4}} &= \frac{\frac{\mathrm{M04}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z4}} \cdot V_{\mathrm{cell\_z4}} \cdot \mathrm{GLCIM}_{\mathrm{Vmax}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}} \cdot \mathopen{}\left(\mathrm{glc}_{\mathrm{vas\_z4}} - \mathrm{glc}_{\mathrm{z4\_cell}}\right)}{1 + \frac{\mathrm{glc}_{\mathrm{vas\_z4}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}} + \frac{\mathrm{glc}_{\mathrm{z4\_cell}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}}} \\[1ex]
v_{\mathrm{O2IM\_z4}} &= V_{\mathrm{cell\_z4}} \cdot \mathrm{PS}_{\mathrm{O2}} \cdot f_{\mathrm{D\_o2}} \cdot \mathopen{}\left(K_{\mathrm{O2}} \cdot \mathrm{o2}_{\mathrm{vas\_z4}} - \mathrm{o2}_{\mathrm{z4\_cell}}\right) \\[1ex]
v_{\mathrm{LACEX\_z4}} &= \frac{\frac{\mathrm{M04}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z4}} \cdot V_{\mathrm{cell\_z4}} \cdot \mathrm{LACEX}_{\mathrm{Vmax}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}} \cdot \mathopen{}\left(\mathrm{lac}_{\mathrm{z4\_cell}} - \frac{\mathrm{lac}_{\mathrm{vas\_z4}} \cdot h_{\mathrm{vas\_z4}}}{\mathrm{LACEX}_{\mathrm{h\_cell}}}\right)}{1 + \frac{\mathrm{lac}_{\mathrm{z4\_cell}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}} + \frac{\mathrm{lac}_{\mathrm{vas\_z4}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}}} \\[1ex]
v_{\mathrm{GLGP\_z4}} &= \frac{\mathrm{M04}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z4}} \cdot V_{\mathrm{cell\_z4}} \cdot \mathrm{GLGP}_{\mathrm{Vmax}} \cdot \mathrm{glyc}_{\mathrm{z4\_cell}}}{\mathrm{GLGP}_{\mathrm{Km\_glyc}} + \mathrm{glyc}_{\mathrm{z4\_cell}}} \\[1ex]
v_{\mathrm{GLC2PYR\_z4}} &= \frac{\frac{\frac{\frac{\mathrm{M04}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z4}} \cdot V_{\mathrm{cell\_z4}} \cdot \mathrm{GLC2PYR}_{\mathrm{Vmax}} \cdot \mathrm{glc}_{\mathrm{z4\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_glc}} + \mathrm{glc}_{\mathrm{z4\_cell}}} \cdot \mathrm{adp}_{\mathrm{z4\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_adp}} + \mathrm{adp}_{\mathrm{z4\_cell}}} \cdot \mathrm{nad}_{\mathrm{z4\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z4\_cell}}} \cdot 1}{1 + \mathopen{}\left(\frac{\mathopen{}\left| \mathrm{atp}_{\mathrm{z4\_cell}} \right|}{\mathrm{GLC2PYR}_{\mathrm{Ki\_atp}}}\right)^{\mathrm{GLC2PYR}_{\mathrm{n\_atp}}}} \\[1ex]
v_{\mathrm{LDH\_z4}} &= \frac{\frac{\mathrm{M04}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z4}} \cdot V_{\mathrm{cell\_z4}} \cdot \mathrm{LDH}_{\mathrm{Vmax}}}{\mathrm{LDH}_{\mathrm{Km\_pyr}} \cdot \mathrm{LDH}_{\mathrm{Km\_nadh}}} \cdot \mathopen{}\left(\mathrm{pyr}_{\mathrm{z4\_cell}} \cdot \mathrm{nadh}_{\mathrm{z4\_cell}} - \frac{\mathrm{lac}_{\mathrm{z4\_cell}} \cdot \mathrm{nad}_{\mathrm{z4\_cell}}}{\mathrm{LDH}_{\mathrm{Keq}}}\right)}{\mathopen{}\left(1 + \frac{\mathrm{pyr}_{\mathrm{z4\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_pyr}}} + \frac{\mathrm{lac}_{\mathrm{z4\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_lac}}}\right) \cdot \mathopen{}\left(1 + \frac{\mathrm{nadh}_{\mathrm{z4\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_nadh}}} + \frac{\mathrm{nad}_{\mathrm{z4\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_nad}}}\right)} \\[1ex]
v_{\mathrm{ATPU\_z4}} &= \frac{\mathrm{M04}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z4}} \cdot V_{\mathrm{cell\_z4}} \cdot \mathrm{ATPU}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z4\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z4\_cell}}} \\[1ex]
v_{\mathrm{TCA\_z4}} &= \frac{\frac{\mathrm{M04}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z4}} \cdot V_{\mathrm{cell\_z4}} \cdot \mathrm{TCA}_{\mathrm{Vmax}} \cdot \mathrm{pyr}_{\mathrm{z4\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_pyr}} + \mathrm{pyr}_{\mathrm{z4\_cell}}} \cdot \mathrm{nad}_{\mathrm{z4\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z4\_cell}}} \cdot \mathopen{}\left(1 - \mathrm{WI}_{\mathrm{ox}} \cdot s_{\mathrm{wi}}\right) \\[1ex]
v_{\mathrm{OXPHOS\_z4}} &= \frac{\frac{\frac{\mathrm{M04}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z4}} \cdot V_{\mathrm{cell\_z4}} \cdot \mathrm{OXPHOS}_{\mathrm{Vmax}} \cdot \mathrm{nadh}_{\mathrm{z4\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_nadh}} + \mathrm{nadh}_{\mathrm{z4\_cell}}} \cdot \mathrm{o2}_{\mathrm{z4\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z4\_cell}}} \cdot \mathrm{adp}_{\mathrm{z4\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_adp}} + \mathrm{adp}_{\mathrm{z4\_cell}}} \cdot \mathopen{}\left(1 - \mathrm{WI}_{\mathrm{ox}} \cdot s_{\mathrm{wi}}\right) \\[1ex]
v_{\mathrm{ROSP\_z4}} &= \frac{\frac{\mathrm{M04}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z4}} \cdot V_{\mathrm{cell\_z4}} \cdot \mathrm{ROSP}_{\mathrm{Vmax}} \cdot \mathrm{nadh}_{\mathrm{z4\_cell}}}{\mathrm{ROSP}_{\mathrm{Km\_nadh}} + \mathrm{nadh}_{\mathrm{z4\_cell}}} \cdot \mathrm{o2}_{\mathrm{z4\_cell}}}{\mathrm{ROSP}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z4\_cell}}} \cdot s_{\mathrm{hyp\_z4}} \cdot s_{\mathrm{sig\_z4}} \\[1ex]
v_{\mathrm{ROSDETOX\_z4}} &= \frac{\mathrm{M04}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z4}} \cdot V_{\mathrm{cell\_z4}} \cdot \mathrm{ROSDETOX}_{\mathrm{k}} \cdot \mathrm{gsh}_{\mathrm{z4\_cell}} \cdot \mathrm{ros}_{\mathrm{z4\_cell}}}{\mathrm{ROSDETOX}_{\mathrm{Km\_ros}} + \mathrm{ros}_{\mathrm{z4\_cell}}} \\[1ex]
v_{\mathrm{GR\_z4}} &= \frac{\mathrm{M04}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z4}} \cdot V_{\mathrm{cell\_z4}} \cdot \mathrm{GR}_{\mathrm{k}} \cdot \mathrm{gssg}_{\mathrm{z4\_cell}} \cdot \mathrm{nadph}_{\mathrm{z4\_cell}}}{\mathrm{GR}_{\mathrm{Km\_nadph}} + \mathrm{nadph}_{\mathrm{z4\_cell}}} \\[1ex]
v_{\mathrm{PPP\_z4}} &= \frac{\frac{\mathrm{M04}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z4}} \cdot V_{\mathrm{cell\_z4}} \cdot \mathrm{PPP}_{\mathrm{Vmax}} \cdot \mathrm{glc}_{\mathrm{z4\_cell}}}{\mathrm{PPP}_{\mathrm{Km\_glc}} + \mathrm{glc}_{\mathrm{z4\_cell}}} \cdot \mathrm{nadp}_{\mathrm{z4\_cell}}}{\mathrm{PPP}_{\mathrm{Km\_nadp}} + \mathrm{nadp}_{\mathrm{z4\_cell}}} \\[1ex]
v_{\mathrm{ALTD\_z4}} &= v_{\mathrm{nec\_z4}} \cdot \mathrm{alt}_{\mathrm{z4\_cell}} \cdot V_{\mathrm{cell\_z4}} \\[1ex]
v_{\mathrm{ALTR\_z4}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{alt}_{\mathrm{z4\_dead}} \cdot V_{\mathrm{cell\_z4}} \\[1ex]
v_{\mathrm{ASTD\_z4}} &= v_{\mathrm{nec\_z4}} \cdot \mathrm{ast}_{\mathrm{z4\_cell}} \cdot V_{\mathrm{cell\_z4}} \\[1ex]
v_{\mathrm{ASTR\_z4}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{ast}_{\mathrm{z4\_dead}} \cdot V_{\mathrm{cell\_z4}} \\[1ex]
v_{\mathrm{LDHD\_z4}} &= v_{\mathrm{nec\_z4}} \cdot \mathrm{ldh}_{\mathrm{z4\_cell}} \cdot V_{\mathrm{cell\_z4}} \\[1ex]
v_{\mathrm{LDHR\_z4}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{ldh}_{\mathrm{z4\_dead}} \cdot V_{\mathrm{cell\_z4}} \\[1ex]
v_{\mathrm{KD\_z4}} &= v_{\mathrm{nec\_z4}} \cdot k_{\mathrm{z4\_cell}} \cdot V_{\mathrm{cell\_z4}} \\[1ex]
v_{\mathrm{KR\_z4}} &= \mathrm{KR}_{\mathrm{k}} \cdot k_{\mathrm{z4\_dead}} \cdot V_{\mathrm{cell\_z4}} \\[1ex]
v_{\mathrm{NTCP\_z4}} &= \frac{\mathrm{M04}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z4}} \cdot V_{\mathrm{cell\_z4}} \cdot \mathrm{NTCP}_{\mathrm{Vmax}} \cdot \mathrm{tca}_{\mathrm{vas\_z4}}}{\mathrm{NTCP}_{\mathrm{Km}} + \mathrm{tca}_{\mathrm{vas\_z4}}} \\[1ex]
v_{\mathrm{BSEP\_z4}} &= \frac{\frac{\mathrm{M04}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z4}} \cdot V_{\mathrm{cell\_z4}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z4\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z4\_cell}}} \cdot \mathrm{atp}_{\mathrm{z4\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z4\_cell}}} \\[1ex]
v_{\mathrm{REP\_z4}} &= \frac{f_{\mathrm{alive\_z4}} \cdot V_{\mathrm{cell\_z4}} \cdot \mathrm{M04}_{\mathrm{\_f\_T}} \cdot \mathrm{REP}_{\mathrm{Vmax}} \cdot \mathrm{rep}_{\mathrm{z4}} \cdot \mathrm{atp}_{\mathrm{z4\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z4\_cell}}} \\[1ex]
v_{\mathrm{SDH\_z4}} &= \frac{\mathrm{M04}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z4}} \cdot V_{\mathrm{cell\_z4}} \cdot \mathrm{SDH}_{\mathrm{k}} \cdot \mathrm{suc}_{\mathrm{z4\_cell}} \cdot \mathrm{o2}_{\mathrm{z4\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z4\_cell}}} \\[1ex]
v_{\mathrm{RET\_z4}} &= \frac{\mathrm{RET}_{\mathrm{f}} \cdot \mathrm{M04}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z4}} \cdot V_{\mathrm{cell\_z4}} \cdot \mathrm{SDH}_{\mathrm{k}} \cdot \mathrm{suc}_{\mathrm{z4\_cell}} \cdot \mathrm{o2}_{\mathrm{z4\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z4\_cell}}} \\[1ex]
v_{\mathrm{FAO\_z4}} &= \frac{\frac{\mathrm{M04}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z4}} \cdot V_{\mathrm{cell\_z4}} \cdot \mathrm{FAO}_{\mathrm{Vmax}} \cdot \mathrm{fa}_{\mathrm{z4\_cell}}}{\mathrm{FAO}_{\mathrm{Km\_fa}} + \mathrm{fa}_{\mathrm{z4\_cell}}} \cdot \mathrm{nad}_{\mathrm{z4\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z4\_cell}}} \\[1ex]
v_{\mathrm{DAMPR\_z4}} &= \mathrm{M04}_{\mathrm{\_f\_T}} \cdot V_{\mathrm{cell\_z4}} \cdot \mathrm{HMGB1X}_{\mathrm{k}} \cdot \mathrm{hmgb1c}_{\mathrm{z4\_cell}} \\[1ex]
v_{\mathrm{DAMPD\_z4}} &= v_{\mathrm{nec\_z4}} \cdot f_{\mathrm{alive\_z4}} \cdot \mathrm{DAMP}_{\mathrm{content}} \cdot V_{\mathrm{cell\_z4}} \\[1ex]
v_{\mathrm{HMGB1R\_z4}} &= \mathrm{M04}_{\mathrm{\_f\_T}} \cdot V_{\mathrm{cell\_z4}} \cdot \mathrm{HMGB1R}_{\mathrm{k}} \cdot \mathrm{hmgb1}_{\mathrm{z4\_cell}} \cdot \mathopen{}\left(1 - \mathopen{}\left(1 - s_{\mathrm{hyp\_z4}}\right) \cdot \mathopen{}\left(1 - \frac{\mathrm{ros}_{\mathrm{z4\_cell}}}{\mathrm{HMGB1R}_{\mathrm{Km\_ros}} + \mathrm{ros}_{\mathrm{z4\_cell}}}\right)\right) \\[1ex]
v_{\mathrm{HMGB1D\_z4}} &= v_{\mathrm{nec\_z4}} \cdot \mathrm{hmgb1}_{\mathrm{z4\_cell}} \cdot V_{\mathrm{cell\_z4}} \\[1ex]
v_{\mathrm{HMGB1CD\_z4}} &= v_{\mathrm{nec\_z4}} \cdot \mathrm{hmgb1c}_{\mathrm{z4\_cell}} \cdot V_{\mathrm{cell\_z4}} \\[1ex]
v_{\mathrm{BUF\_z5}} &= V_{\mathrm{vas\_z5}} \cdot k_{\mathrm{co2}} \cdot \mathopen{}\left(\frac{h_{\mathrm{vas\_z5}} \cdot \mathrm{hco3}_{\mathrm{vas\_z5}}}{\mathrm{Ka}_{\mathrm{hco3}}} - \mathrm{co2}_{\mathrm{vas\_z5}}\right) \\[1ex]
v_{\mathrm{GLCIM\_z5}} &= \frac{\frac{\mathrm{M05}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z5}} \cdot V_{\mathrm{cell\_z5}} \cdot \mathrm{GLCIM}_{\mathrm{Vmax}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}} \cdot \mathopen{}\left(\mathrm{glc}_{\mathrm{vas\_z5}} - \mathrm{glc}_{\mathrm{z5\_cell}}\right)}{1 + \frac{\mathrm{glc}_{\mathrm{vas\_z5}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}} + \frac{\mathrm{glc}_{\mathrm{z5\_cell}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}}} \\[1ex]
v_{\mathrm{O2IM\_z5}} &= V_{\mathrm{cell\_z5}} \cdot \mathrm{PS}_{\mathrm{O2}} \cdot f_{\mathrm{D\_o2}} \cdot \mathopen{}\left(K_{\mathrm{O2}} \cdot \mathrm{o2}_{\mathrm{vas\_z5}} - \mathrm{o2}_{\mathrm{z5\_cell}}\right) \\[1ex]
v_{\mathrm{LACEX\_z5}} &= \frac{\frac{\mathrm{M05}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z5}} \cdot V_{\mathrm{cell\_z5}} \cdot \mathrm{LACEX}_{\mathrm{Vmax}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}} \cdot \mathopen{}\left(\mathrm{lac}_{\mathrm{z5\_cell}} - \frac{\mathrm{lac}_{\mathrm{vas\_z5}} \cdot h_{\mathrm{vas\_z5}}}{\mathrm{LACEX}_{\mathrm{h\_cell}}}\right)}{1 + \frac{\mathrm{lac}_{\mathrm{z5\_cell}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}} + \frac{\mathrm{lac}_{\mathrm{vas\_z5}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}}} \\[1ex]
v_{\mathrm{GLGP\_z5}} &= \frac{\mathrm{M05}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z5}} \cdot V_{\mathrm{cell\_z5}} \cdot \mathrm{GLGP}_{\mathrm{Vmax}} \cdot \mathrm{glyc}_{\mathrm{z5\_cell}}}{\mathrm{GLGP}_{\mathrm{Km\_glyc}} + \mathrm{glyc}_{\mathrm{z5\_cell}}} \\[1ex]
v_{\mathrm{GLC2PYR\_z5}} &= \frac{\frac{\frac{\frac{\mathrm{M05}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z5}} \cdot V_{\mathrm{cell\_z5}} \cdot \mathrm{GLC2PYR}_{\mathrm{Vmax}} \cdot \mathrm{glc}_{\mathrm{z5\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_glc}} + \mathrm{glc}_{\mathrm{z5\_cell}}} \cdot \mathrm{adp}_{\mathrm{z5\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_adp}} + \mathrm{adp}_{\mathrm{z5\_cell}}} \cdot \mathrm{nad}_{\mathrm{z5\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z5\_cell}}} \cdot 1}{1 + \mathopen{}\left(\frac{\mathopen{}\left| \mathrm{atp}_{\mathrm{z5\_cell}} \right|}{\mathrm{GLC2PYR}_{\mathrm{Ki\_atp}}}\right)^{\mathrm{GLC2PYR}_{\mathrm{n\_atp}}}} \\[1ex]
v_{\mathrm{LDH\_z5}} &= \frac{\frac{\mathrm{M05}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z5}} \cdot V_{\mathrm{cell\_z5}} \cdot \mathrm{LDH}_{\mathrm{Vmax}}}{\mathrm{LDH}_{\mathrm{Km\_pyr}} \cdot \mathrm{LDH}_{\mathrm{Km\_nadh}}} \cdot \mathopen{}\left(\mathrm{pyr}_{\mathrm{z5\_cell}} \cdot \mathrm{nadh}_{\mathrm{z5\_cell}} - \frac{\mathrm{lac}_{\mathrm{z5\_cell}} \cdot \mathrm{nad}_{\mathrm{z5\_cell}}}{\mathrm{LDH}_{\mathrm{Keq}}}\right)}{\mathopen{}\left(1 + \frac{\mathrm{pyr}_{\mathrm{z5\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_pyr}}} + \frac{\mathrm{lac}_{\mathrm{z5\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_lac}}}\right) \cdot \mathopen{}\left(1 + \frac{\mathrm{nadh}_{\mathrm{z5\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_nadh}}} + \frac{\mathrm{nad}_{\mathrm{z5\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_nad}}}\right)} \\[1ex]
v_{\mathrm{ATPU\_z5}} &= \frac{\mathrm{M05}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z5}} \cdot V_{\mathrm{cell\_z5}} \cdot \mathrm{ATPU}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z5\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z5\_cell}}} \\[1ex]
v_{\mathrm{TCA\_z5}} &= \frac{\frac{\mathrm{M05}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z5}} \cdot V_{\mathrm{cell\_z5}} \cdot \mathrm{TCA}_{\mathrm{Vmax}} \cdot \mathrm{pyr}_{\mathrm{z5\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_pyr}} + \mathrm{pyr}_{\mathrm{z5\_cell}}} \cdot \mathrm{nad}_{\mathrm{z5\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z5\_cell}}} \cdot \mathopen{}\left(1 - \mathrm{WI}_{\mathrm{ox}} \cdot s_{\mathrm{wi}}\right) \\[1ex]
v_{\mathrm{OXPHOS\_z5}} &= \frac{\frac{\frac{\mathrm{M05}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z5}} \cdot V_{\mathrm{cell\_z5}} \cdot \mathrm{OXPHOS}_{\mathrm{Vmax}} \cdot \mathrm{nadh}_{\mathrm{z5\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_nadh}} + \mathrm{nadh}_{\mathrm{z5\_cell}}} \cdot \mathrm{o2}_{\mathrm{z5\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z5\_cell}}} \cdot \mathrm{adp}_{\mathrm{z5\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_adp}} + \mathrm{adp}_{\mathrm{z5\_cell}}} \cdot \mathopen{}\left(1 - \mathrm{WI}_{\mathrm{ox}} \cdot s_{\mathrm{wi}}\right) \\[1ex]
v_{\mathrm{ROSP\_z5}} &= \frac{\frac{\mathrm{M05}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z5}} \cdot V_{\mathrm{cell\_z5}} \cdot \mathrm{ROSP}_{\mathrm{Vmax}} \cdot \mathrm{nadh}_{\mathrm{z5\_cell}}}{\mathrm{ROSP}_{\mathrm{Km\_nadh}} + \mathrm{nadh}_{\mathrm{z5\_cell}}} \cdot \mathrm{o2}_{\mathrm{z5\_cell}}}{\mathrm{ROSP}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z5\_cell}}} \cdot s_{\mathrm{hyp\_z5}} \cdot s_{\mathrm{sig\_z5}} \\[1ex]
v_{\mathrm{ROSDETOX\_z5}} &= \frac{\mathrm{M05}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z5}} \cdot V_{\mathrm{cell\_z5}} \cdot \mathrm{ROSDETOX}_{\mathrm{k}} \cdot \mathrm{gsh}_{\mathrm{z5\_cell}} \cdot \mathrm{ros}_{\mathrm{z5\_cell}}}{\mathrm{ROSDETOX}_{\mathrm{Km\_ros}} + \mathrm{ros}_{\mathrm{z5\_cell}}} \\[1ex]
v_{\mathrm{GR\_z5}} &= \frac{\mathrm{M05}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z5}} \cdot V_{\mathrm{cell\_z5}} \cdot \mathrm{GR}_{\mathrm{k}} \cdot \mathrm{gssg}_{\mathrm{z5\_cell}} \cdot \mathrm{nadph}_{\mathrm{z5\_cell}}}{\mathrm{GR}_{\mathrm{Km\_nadph}} + \mathrm{nadph}_{\mathrm{z5\_cell}}} \\[1ex]
v_{\mathrm{PPP\_z5}} &= \frac{\frac{\mathrm{M05}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z5}} \cdot V_{\mathrm{cell\_z5}} \cdot \mathrm{PPP}_{\mathrm{Vmax}} \cdot \mathrm{glc}_{\mathrm{z5\_cell}}}{\mathrm{PPP}_{\mathrm{Km\_glc}} + \mathrm{glc}_{\mathrm{z5\_cell}}} \cdot \mathrm{nadp}_{\mathrm{z5\_cell}}}{\mathrm{PPP}_{\mathrm{Km\_nadp}} + \mathrm{nadp}_{\mathrm{z5\_cell}}} \\[1ex]
v_{\mathrm{ALTD\_z5}} &= v_{\mathrm{nec\_z5}} \cdot \mathrm{alt}_{\mathrm{z5\_cell}} \cdot V_{\mathrm{cell\_z5}} \\[1ex]
v_{\mathrm{ALTR\_z5}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{alt}_{\mathrm{z5\_dead}} \cdot V_{\mathrm{cell\_z5}} \\[1ex]
v_{\mathrm{ASTD\_z5}} &= v_{\mathrm{nec\_z5}} \cdot \mathrm{ast}_{\mathrm{z5\_cell}} \cdot V_{\mathrm{cell\_z5}} \\[1ex]
v_{\mathrm{ASTR\_z5}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{ast}_{\mathrm{z5\_dead}} \cdot V_{\mathrm{cell\_z5}} \\[1ex]
v_{\mathrm{LDHD\_z5}} &= v_{\mathrm{nec\_z5}} \cdot \mathrm{ldh}_{\mathrm{z5\_cell}} \cdot V_{\mathrm{cell\_z5}} \\[1ex]
v_{\mathrm{LDHR\_z5}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{ldh}_{\mathrm{z5\_dead}} \cdot V_{\mathrm{cell\_z5}} \\[1ex]
v_{\mathrm{KD\_z5}} &= v_{\mathrm{nec\_z5}} \cdot k_{\mathrm{z5\_cell}} \cdot V_{\mathrm{cell\_z5}} \\[1ex]
v_{\mathrm{KR\_z5}} &= \mathrm{KR}_{\mathrm{k}} \cdot k_{\mathrm{z5\_dead}} \cdot V_{\mathrm{cell\_z5}} \\[1ex]
v_{\mathrm{NTCP\_z5}} &= \frac{\mathrm{M05}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z5}} \cdot V_{\mathrm{cell\_z5}} \cdot \mathrm{NTCP}_{\mathrm{Vmax}} \cdot \mathrm{tca}_{\mathrm{vas\_z5}}}{\mathrm{NTCP}_{\mathrm{Km}} + \mathrm{tca}_{\mathrm{vas\_z5}}} \\[1ex]
v_{\mathrm{BSEP\_z5}} &= \frac{\frac{\mathrm{M05}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z5}} \cdot V_{\mathrm{cell\_z5}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z5\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z5\_cell}}} \cdot \mathrm{atp}_{\mathrm{z5\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z5\_cell}}} \\[1ex]
v_{\mathrm{REP\_z5}} &= \frac{f_{\mathrm{alive\_z5}} \cdot V_{\mathrm{cell\_z5}} \cdot \mathrm{M05}_{\mathrm{\_f\_T}} \cdot \mathrm{REP}_{\mathrm{Vmax}} \cdot \mathrm{rep}_{\mathrm{z5}} \cdot \mathrm{atp}_{\mathrm{z5\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z5\_cell}}} \\[1ex]
v_{\mathrm{SDH\_z5}} &= \frac{\mathrm{M05}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z5}} \cdot V_{\mathrm{cell\_z5}} \cdot \mathrm{SDH}_{\mathrm{k}} \cdot \mathrm{suc}_{\mathrm{z5\_cell}} \cdot \mathrm{o2}_{\mathrm{z5\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z5\_cell}}} \\[1ex]
v_{\mathrm{RET\_z5}} &= \frac{\mathrm{RET}_{\mathrm{f}} \cdot \mathrm{M05}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z5}} \cdot V_{\mathrm{cell\_z5}} \cdot \mathrm{SDH}_{\mathrm{k}} \cdot \mathrm{suc}_{\mathrm{z5\_cell}} \cdot \mathrm{o2}_{\mathrm{z5\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z5\_cell}}} \\[1ex]
v_{\mathrm{FAO\_z5}} &= \frac{\frac{\mathrm{M05}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z5}} \cdot V_{\mathrm{cell\_z5}} \cdot \mathrm{FAO}_{\mathrm{Vmax}} \cdot \mathrm{fa}_{\mathrm{z5\_cell}}}{\mathrm{FAO}_{\mathrm{Km\_fa}} + \mathrm{fa}_{\mathrm{z5\_cell}}} \cdot \mathrm{nad}_{\mathrm{z5\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z5\_cell}}} \\[1ex]
v_{\mathrm{DAMPR\_z5}} &= \mathrm{M05}_{\mathrm{\_f\_T}} \cdot V_{\mathrm{cell\_z5}} \cdot \mathrm{HMGB1X}_{\mathrm{k}} \cdot \mathrm{hmgb1c}_{\mathrm{z5\_cell}} \\[1ex]
v_{\mathrm{DAMPD\_z5}} &= v_{\mathrm{nec\_z5}} \cdot f_{\mathrm{alive\_z5}} \cdot \mathrm{DAMP}_{\mathrm{content}} \cdot V_{\mathrm{cell\_z5}} \\[1ex]
v_{\mathrm{HMGB1R\_z5}} &= \mathrm{M05}_{\mathrm{\_f\_T}} \cdot V_{\mathrm{cell\_z5}} \cdot \mathrm{HMGB1R}_{\mathrm{k}} \cdot \mathrm{hmgb1}_{\mathrm{z5\_cell}} \cdot \mathopen{}\left(1 - \mathopen{}\left(1 - s_{\mathrm{hyp\_z5}}\right) \cdot \mathopen{}\left(1 - \frac{\mathrm{ros}_{\mathrm{z5\_cell}}}{\mathrm{HMGB1R}_{\mathrm{Km\_ros}} + \mathrm{ros}_{\mathrm{z5\_cell}}}\right)\right) \\[1ex]
v_{\mathrm{HMGB1D\_z5}} &= v_{\mathrm{nec\_z5}} \cdot \mathrm{hmgb1}_{\mathrm{z5\_cell}} \cdot V_{\mathrm{cell\_z5}} \\[1ex]
v_{\mathrm{HMGB1CD\_z5}} &= v_{\mathrm{nec\_z5}} \cdot \mathrm{hmgb1c}_{\mathrm{z5\_cell}} \cdot V_{\mathrm{cell\_z5}} \\[1ex]
v_{\mathrm{BUF\_z6}} &= V_{\mathrm{vas\_z6}} \cdot k_{\mathrm{co2}} \cdot \mathopen{}\left(\frac{h_{\mathrm{vas\_z6}} \cdot \mathrm{hco3}_{\mathrm{vas\_z6}}}{\mathrm{Ka}_{\mathrm{hco3}}} - \mathrm{co2}_{\mathrm{vas\_z6}}\right) \\[1ex]
v_{\mathrm{GLCIM\_z6}} &= \frac{\frac{\mathrm{M06}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z6}} \cdot V_{\mathrm{cell\_z6}} \cdot \mathrm{GLCIM}_{\mathrm{Vmax}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}} \cdot \mathopen{}\left(\mathrm{glc}_{\mathrm{vas\_z6}} - \mathrm{glc}_{\mathrm{z6\_cell}}\right)}{1 + \frac{\mathrm{glc}_{\mathrm{vas\_z6}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}} + \frac{\mathrm{glc}_{\mathrm{z6\_cell}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}}} \\[1ex]
v_{\mathrm{O2IM\_z6}} &= V_{\mathrm{cell\_z6}} \cdot \mathrm{PS}_{\mathrm{O2}} \cdot f_{\mathrm{D\_o2}} \cdot \mathopen{}\left(K_{\mathrm{O2}} \cdot \mathrm{o2}_{\mathrm{vas\_z6}} - \mathrm{o2}_{\mathrm{z6\_cell}}\right) \\[1ex]
v_{\mathrm{LACEX\_z6}} &= \frac{\frac{\mathrm{M06}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z6}} \cdot V_{\mathrm{cell\_z6}} \cdot \mathrm{LACEX}_{\mathrm{Vmax}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}} \cdot \mathopen{}\left(\mathrm{lac}_{\mathrm{z6\_cell}} - \frac{\mathrm{lac}_{\mathrm{vas\_z6}} \cdot h_{\mathrm{vas\_z6}}}{\mathrm{LACEX}_{\mathrm{h\_cell}}}\right)}{1 + \frac{\mathrm{lac}_{\mathrm{z6\_cell}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}} + \frac{\mathrm{lac}_{\mathrm{vas\_z6}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}}} \\[1ex]
v_{\mathrm{GLGP\_z6}} &= \frac{\mathrm{M06}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z6}} \cdot V_{\mathrm{cell\_z6}} \cdot \mathrm{GLGP}_{\mathrm{Vmax}} \cdot \mathrm{glyc}_{\mathrm{z6\_cell}}}{\mathrm{GLGP}_{\mathrm{Km\_glyc}} + \mathrm{glyc}_{\mathrm{z6\_cell}}} \\[1ex]
v_{\mathrm{GLC2PYR\_z6}} &= \frac{\frac{\frac{\frac{\mathrm{M06}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z6}} \cdot V_{\mathrm{cell\_z6}} \cdot \mathrm{GLC2PYR}_{\mathrm{Vmax}} \cdot \mathrm{glc}_{\mathrm{z6\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_glc}} + \mathrm{glc}_{\mathrm{z6\_cell}}} \cdot \mathrm{adp}_{\mathrm{z6\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_adp}} + \mathrm{adp}_{\mathrm{z6\_cell}}} \cdot \mathrm{nad}_{\mathrm{z6\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z6\_cell}}} \cdot 1}{1 + \mathopen{}\left(\frac{\mathopen{}\left| \mathrm{atp}_{\mathrm{z6\_cell}} \right|}{\mathrm{GLC2PYR}_{\mathrm{Ki\_atp}}}\right)^{\mathrm{GLC2PYR}_{\mathrm{n\_atp}}}} \\[1ex]
v_{\mathrm{LDH\_z6}} &= \frac{\frac{\mathrm{M06}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z6}} \cdot V_{\mathrm{cell\_z6}} \cdot \mathrm{LDH}_{\mathrm{Vmax}}}{\mathrm{LDH}_{\mathrm{Km\_pyr}} \cdot \mathrm{LDH}_{\mathrm{Km\_nadh}}} \cdot \mathopen{}\left(\mathrm{pyr}_{\mathrm{z6\_cell}} \cdot \mathrm{nadh}_{\mathrm{z6\_cell}} - \frac{\mathrm{lac}_{\mathrm{z6\_cell}} \cdot \mathrm{nad}_{\mathrm{z6\_cell}}}{\mathrm{LDH}_{\mathrm{Keq}}}\right)}{\mathopen{}\left(1 + \frac{\mathrm{pyr}_{\mathrm{z6\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_pyr}}} + \frac{\mathrm{lac}_{\mathrm{z6\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_lac}}}\right) \cdot \mathopen{}\left(1 + \frac{\mathrm{nadh}_{\mathrm{z6\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_nadh}}} + \frac{\mathrm{nad}_{\mathrm{z6\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_nad}}}\right)} \\[1ex]
v_{\mathrm{ATPU\_z6}} &= \frac{\mathrm{M06}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z6}} \cdot V_{\mathrm{cell\_z6}} \cdot \mathrm{ATPU}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z6\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z6\_cell}}} \\[1ex]
v_{\mathrm{TCA\_z6}} &= \frac{\frac{\mathrm{M06}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z6}} \cdot V_{\mathrm{cell\_z6}} \cdot \mathrm{TCA}_{\mathrm{Vmax}} \cdot \mathrm{pyr}_{\mathrm{z6\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_pyr}} + \mathrm{pyr}_{\mathrm{z6\_cell}}} \cdot \mathrm{nad}_{\mathrm{z6\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z6\_cell}}} \cdot \mathopen{}\left(1 - \mathrm{WI}_{\mathrm{ox}} \cdot s_{\mathrm{wi}}\right) \\[1ex]
v_{\mathrm{OXPHOS\_z6}} &= \frac{\frac{\frac{\mathrm{M06}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z6}} \cdot V_{\mathrm{cell\_z6}} \cdot \mathrm{OXPHOS}_{\mathrm{Vmax}} \cdot \mathrm{nadh}_{\mathrm{z6\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_nadh}} + \mathrm{nadh}_{\mathrm{z6\_cell}}} \cdot \mathrm{o2}_{\mathrm{z6\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z6\_cell}}} \cdot \mathrm{adp}_{\mathrm{z6\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_adp}} + \mathrm{adp}_{\mathrm{z6\_cell}}} \cdot \mathopen{}\left(1 - \mathrm{WI}_{\mathrm{ox}} \cdot s_{\mathrm{wi}}\right) \\[1ex]
v_{\mathrm{ROSP\_z6}} &= \frac{\frac{\mathrm{M06}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z6}} \cdot V_{\mathrm{cell\_z6}} \cdot \mathrm{ROSP}_{\mathrm{Vmax}} \cdot \mathrm{nadh}_{\mathrm{z6\_cell}}}{\mathrm{ROSP}_{\mathrm{Km\_nadh}} + \mathrm{nadh}_{\mathrm{z6\_cell}}} \cdot \mathrm{o2}_{\mathrm{z6\_cell}}}{\mathrm{ROSP}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z6\_cell}}} \cdot s_{\mathrm{hyp\_z6}} \cdot s_{\mathrm{sig\_z6}} \\[1ex]
v_{\mathrm{ROSDETOX\_z6}} &= \frac{\mathrm{M06}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z6}} \cdot V_{\mathrm{cell\_z6}} \cdot \mathrm{ROSDETOX}_{\mathrm{k}} \cdot \mathrm{gsh}_{\mathrm{z6\_cell}} \cdot \mathrm{ros}_{\mathrm{z6\_cell}}}{\mathrm{ROSDETOX}_{\mathrm{Km\_ros}} + \mathrm{ros}_{\mathrm{z6\_cell}}} \\[1ex]
v_{\mathrm{GR\_z6}} &= \frac{\mathrm{M06}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z6}} \cdot V_{\mathrm{cell\_z6}} \cdot \mathrm{GR}_{\mathrm{k}} \cdot \mathrm{gssg}_{\mathrm{z6\_cell}} \cdot \mathrm{nadph}_{\mathrm{z6\_cell}}}{\mathrm{GR}_{\mathrm{Km\_nadph}} + \mathrm{nadph}_{\mathrm{z6\_cell}}} \\[1ex]
v_{\mathrm{PPP\_z6}} &= \frac{\frac{\mathrm{M06}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z6}} \cdot V_{\mathrm{cell\_z6}} \cdot \mathrm{PPP}_{\mathrm{Vmax}} \cdot \mathrm{glc}_{\mathrm{z6\_cell}}}{\mathrm{PPP}_{\mathrm{Km\_glc}} + \mathrm{glc}_{\mathrm{z6\_cell}}} \cdot \mathrm{nadp}_{\mathrm{z6\_cell}}}{\mathrm{PPP}_{\mathrm{Km\_nadp}} + \mathrm{nadp}_{\mathrm{z6\_cell}}} \\[1ex]
v_{\mathrm{ALTD\_z6}} &= v_{\mathrm{nec\_z6}} \cdot \mathrm{alt}_{\mathrm{z6\_cell}} \cdot V_{\mathrm{cell\_z6}} \\[1ex]
v_{\mathrm{ALTR\_z6}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{alt}_{\mathrm{z6\_dead}} \cdot V_{\mathrm{cell\_z6}} \\[1ex]
v_{\mathrm{ASTD\_z6}} &= v_{\mathrm{nec\_z6}} \cdot \mathrm{ast}_{\mathrm{z6\_cell}} \cdot V_{\mathrm{cell\_z6}} \\[1ex]
v_{\mathrm{ASTR\_z6}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{ast}_{\mathrm{z6\_dead}} \cdot V_{\mathrm{cell\_z6}} \\[1ex]
v_{\mathrm{LDHD\_z6}} &= v_{\mathrm{nec\_z6}} \cdot \mathrm{ldh}_{\mathrm{z6\_cell}} \cdot V_{\mathrm{cell\_z6}} \\[1ex]
v_{\mathrm{LDHR\_z6}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{ldh}_{\mathrm{z6\_dead}} \cdot V_{\mathrm{cell\_z6}} \\[1ex]
v_{\mathrm{KD\_z6}} &= v_{\mathrm{nec\_z6}} \cdot k_{\mathrm{z6\_cell}} \cdot V_{\mathrm{cell\_z6}} \\[1ex]
v_{\mathrm{KR\_z6}} &= \mathrm{KR}_{\mathrm{k}} \cdot k_{\mathrm{z6\_dead}} \cdot V_{\mathrm{cell\_z6}} \\[1ex]
v_{\mathrm{NTCP\_z6}} &= \frac{\mathrm{M06}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z6}} \cdot V_{\mathrm{cell\_z6}} \cdot \mathrm{NTCP}_{\mathrm{Vmax}} \cdot \mathrm{tca}_{\mathrm{vas\_z6}}}{\mathrm{NTCP}_{\mathrm{Km}} + \mathrm{tca}_{\mathrm{vas\_z6}}} \\[1ex]
v_{\mathrm{BSEP\_z6}} &= \frac{\frac{\mathrm{M06}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z6}} \cdot V_{\mathrm{cell\_z6}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z6\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z6\_cell}}} \cdot \mathrm{atp}_{\mathrm{z6\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z6\_cell}}} \\[1ex]
v_{\mathrm{REP\_z6}} &= \frac{f_{\mathrm{alive\_z6}} \cdot V_{\mathrm{cell\_z6}} \cdot \mathrm{M06}_{\mathrm{\_f\_T}} \cdot \mathrm{REP}_{\mathrm{Vmax}} \cdot \mathrm{rep}_{\mathrm{z6}} \cdot \mathrm{atp}_{\mathrm{z6\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z6\_cell}}} \\[1ex]
v_{\mathrm{SDH\_z6}} &= \frac{\mathrm{M06}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z6}} \cdot V_{\mathrm{cell\_z6}} \cdot \mathrm{SDH}_{\mathrm{k}} \cdot \mathrm{suc}_{\mathrm{z6\_cell}} \cdot \mathrm{o2}_{\mathrm{z6\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z6\_cell}}} \\[1ex]
v_{\mathrm{RET\_z6}} &= \frac{\mathrm{RET}_{\mathrm{f}} \cdot \mathrm{M06}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z6}} \cdot V_{\mathrm{cell\_z6}} \cdot \mathrm{SDH}_{\mathrm{k}} \cdot \mathrm{suc}_{\mathrm{z6\_cell}} \cdot \mathrm{o2}_{\mathrm{z6\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z6\_cell}}} \\[1ex]
v_{\mathrm{FAO\_z6}} &= \frac{\frac{\mathrm{M06}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z6}} \cdot V_{\mathrm{cell\_z6}} \cdot \mathrm{FAO}_{\mathrm{Vmax}} \cdot \mathrm{fa}_{\mathrm{z6\_cell}}}{\mathrm{FAO}_{\mathrm{Km\_fa}} + \mathrm{fa}_{\mathrm{z6\_cell}}} \cdot \mathrm{nad}_{\mathrm{z6\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z6\_cell}}} \\[1ex]
v_{\mathrm{DAMPR\_z6}} &= \mathrm{M06}_{\mathrm{\_f\_T}} \cdot V_{\mathrm{cell\_z6}} \cdot \mathrm{HMGB1X}_{\mathrm{k}} \cdot \mathrm{hmgb1c}_{\mathrm{z6\_cell}} \\[1ex]
v_{\mathrm{DAMPD\_z6}} &= v_{\mathrm{nec\_z6}} \cdot f_{\mathrm{alive\_z6}} \cdot \mathrm{DAMP}_{\mathrm{content}} \cdot V_{\mathrm{cell\_z6}} \\[1ex]
v_{\mathrm{HMGB1R\_z6}} &= \mathrm{M06}_{\mathrm{\_f\_T}} \cdot V_{\mathrm{cell\_z6}} \cdot \mathrm{HMGB1R}_{\mathrm{k}} \cdot \mathrm{hmgb1}_{\mathrm{z6\_cell}} \cdot \mathopen{}\left(1 - \mathopen{}\left(1 - s_{\mathrm{hyp\_z6}}\right) \cdot \mathopen{}\left(1 - \frac{\mathrm{ros}_{\mathrm{z6\_cell}}}{\mathrm{HMGB1R}_{\mathrm{Km\_ros}} + \mathrm{ros}_{\mathrm{z6\_cell}}}\right)\right) \\[1ex]
v_{\mathrm{HMGB1D\_z6}} &= v_{\mathrm{nec\_z6}} \cdot \mathrm{hmgb1}_{\mathrm{z6\_cell}} \cdot V_{\mathrm{cell\_z6}} \\[1ex]
v_{\mathrm{HMGB1CD\_z6}} &= v_{\mathrm{nec\_z6}} \cdot \mathrm{hmgb1c}_{\mathrm{z6\_cell}} \cdot V_{\mathrm{cell\_z6}} \\[1ex]
v_{\mathrm{BUF\_z7}} &= V_{\mathrm{vas\_z7}} \cdot k_{\mathrm{co2}} \cdot \mathopen{}\left(\frac{h_{\mathrm{vas\_z7}} \cdot \mathrm{hco3}_{\mathrm{vas\_z7}}}{\mathrm{Ka}_{\mathrm{hco3}}} - \mathrm{co2}_{\mathrm{vas\_z7}}\right) \\[1ex]
v_{\mathrm{GLCIM\_z7}} &= \frac{\frac{\mathrm{M07}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z7}} \cdot V_{\mathrm{cell\_z7}} \cdot \mathrm{GLCIM}_{\mathrm{Vmax}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}} \cdot \mathopen{}\left(\mathrm{glc}_{\mathrm{vas\_z7}} - \mathrm{glc}_{\mathrm{z7\_cell}}\right)}{1 + \frac{\mathrm{glc}_{\mathrm{vas\_z7}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}} + \frac{\mathrm{glc}_{\mathrm{z7\_cell}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}}} \\[1ex]
v_{\mathrm{O2IM\_z7}} &= V_{\mathrm{cell\_z7}} \cdot \mathrm{PS}_{\mathrm{O2}} \cdot f_{\mathrm{D\_o2}} \cdot \mathopen{}\left(K_{\mathrm{O2}} \cdot \mathrm{o2}_{\mathrm{vas\_z7}} - \mathrm{o2}_{\mathrm{z7\_cell}}\right) \\[1ex]
v_{\mathrm{LACEX\_z7}} &= \frac{\frac{\mathrm{M07}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z7}} \cdot V_{\mathrm{cell\_z7}} \cdot \mathrm{LACEX}_{\mathrm{Vmax}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}} \cdot \mathopen{}\left(\mathrm{lac}_{\mathrm{z7\_cell}} - \frac{\mathrm{lac}_{\mathrm{vas\_z7}} \cdot h_{\mathrm{vas\_z7}}}{\mathrm{LACEX}_{\mathrm{h\_cell}}}\right)}{1 + \frac{\mathrm{lac}_{\mathrm{z7\_cell}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}} + \frac{\mathrm{lac}_{\mathrm{vas\_z7}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}}} \\[1ex]
v_{\mathrm{GLGP\_z7}} &= \frac{\mathrm{M07}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z7}} \cdot V_{\mathrm{cell\_z7}} \cdot \mathrm{GLGP}_{\mathrm{Vmax}} \cdot \mathrm{glyc}_{\mathrm{z7\_cell}}}{\mathrm{GLGP}_{\mathrm{Km\_glyc}} + \mathrm{glyc}_{\mathrm{z7\_cell}}} \\[1ex]
v_{\mathrm{GLC2PYR\_z7}} &= \frac{\frac{\frac{\frac{\mathrm{M07}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z7}} \cdot V_{\mathrm{cell\_z7}} \cdot \mathrm{GLC2PYR}_{\mathrm{Vmax}} \cdot \mathrm{glc}_{\mathrm{z7\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_glc}} + \mathrm{glc}_{\mathrm{z7\_cell}}} \cdot \mathrm{adp}_{\mathrm{z7\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_adp}} + \mathrm{adp}_{\mathrm{z7\_cell}}} \cdot \mathrm{nad}_{\mathrm{z7\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z7\_cell}}} \cdot 1}{1 + \mathopen{}\left(\frac{\mathopen{}\left| \mathrm{atp}_{\mathrm{z7\_cell}} \right|}{\mathrm{GLC2PYR}_{\mathrm{Ki\_atp}}}\right)^{\mathrm{GLC2PYR}_{\mathrm{n\_atp}}}} \\[1ex]
v_{\mathrm{LDH\_z7}} &= \frac{\frac{\mathrm{M07}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z7}} \cdot V_{\mathrm{cell\_z7}} \cdot \mathrm{LDH}_{\mathrm{Vmax}}}{\mathrm{LDH}_{\mathrm{Km\_pyr}} \cdot \mathrm{LDH}_{\mathrm{Km\_nadh}}} \cdot \mathopen{}\left(\mathrm{pyr}_{\mathrm{z7\_cell}} \cdot \mathrm{nadh}_{\mathrm{z7\_cell}} - \frac{\mathrm{lac}_{\mathrm{z7\_cell}} \cdot \mathrm{nad}_{\mathrm{z7\_cell}}}{\mathrm{LDH}_{\mathrm{Keq}}}\right)}{\mathopen{}\left(1 + \frac{\mathrm{pyr}_{\mathrm{z7\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_pyr}}} + \frac{\mathrm{lac}_{\mathrm{z7\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_lac}}}\right) \cdot \mathopen{}\left(1 + \frac{\mathrm{nadh}_{\mathrm{z7\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_nadh}}} + \frac{\mathrm{nad}_{\mathrm{z7\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_nad}}}\right)} \\[1ex]
v_{\mathrm{ATPU\_z7}} &= \frac{\mathrm{M07}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z7}} \cdot V_{\mathrm{cell\_z7}} \cdot \mathrm{ATPU}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z7\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z7\_cell}}} \\[1ex]
v_{\mathrm{TCA\_z7}} &= \frac{\frac{\mathrm{M07}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z7}} \cdot V_{\mathrm{cell\_z7}} \cdot \mathrm{TCA}_{\mathrm{Vmax}} \cdot \mathrm{pyr}_{\mathrm{z7\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_pyr}} + \mathrm{pyr}_{\mathrm{z7\_cell}}} \cdot \mathrm{nad}_{\mathrm{z7\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z7\_cell}}} \cdot \mathopen{}\left(1 - \mathrm{WI}_{\mathrm{ox}} \cdot s_{\mathrm{wi}}\right) \\[1ex]
v_{\mathrm{OXPHOS\_z7}} &= \frac{\frac{\frac{\mathrm{M07}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z7}} \cdot V_{\mathrm{cell\_z7}} \cdot \mathrm{OXPHOS}_{\mathrm{Vmax}} \cdot \mathrm{nadh}_{\mathrm{z7\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_nadh}} + \mathrm{nadh}_{\mathrm{z7\_cell}}} \cdot \mathrm{o2}_{\mathrm{z7\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z7\_cell}}} \cdot \mathrm{adp}_{\mathrm{z7\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_adp}} + \mathrm{adp}_{\mathrm{z7\_cell}}} \cdot \mathopen{}\left(1 - \mathrm{WI}_{\mathrm{ox}} \cdot s_{\mathrm{wi}}\right) \\[1ex]
v_{\mathrm{ROSP\_z7}} &= \frac{\frac{\mathrm{M07}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z7}} \cdot V_{\mathrm{cell\_z7}} \cdot \mathrm{ROSP}_{\mathrm{Vmax}} \cdot \mathrm{nadh}_{\mathrm{z7\_cell}}}{\mathrm{ROSP}_{\mathrm{Km\_nadh}} + \mathrm{nadh}_{\mathrm{z7\_cell}}} \cdot \mathrm{o2}_{\mathrm{z7\_cell}}}{\mathrm{ROSP}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z7\_cell}}} \cdot s_{\mathrm{hyp\_z7}} \cdot s_{\mathrm{sig\_z7}} \\[1ex]
v_{\mathrm{ROSDETOX\_z7}} &= \frac{\mathrm{M07}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z7}} \cdot V_{\mathrm{cell\_z7}} \cdot \mathrm{ROSDETOX}_{\mathrm{k}} \cdot \mathrm{gsh}_{\mathrm{z7\_cell}} \cdot \mathrm{ros}_{\mathrm{z7\_cell}}}{\mathrm{ROSDETOX}_{\mathrm{Km\_ros}} + \mathrm{ros}_{\mathrm{z7\_cell}}} \\[1ex]
v_{\mathrm{GR\_z7}} &= \frac{\mathrm{M07}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z7}} \cdot V_{\mathrm{cell\_z7}} \cdot \mathrm{GR}_{\mathrm{k}} \cdot \mathrm{gssg}_{\mathrm{z7\_cell}} \cdot \mathrm{nadph}_{\mathrm{z7\_cell}}}{\mathrm{GR}_{\mathrm{Km\_nadph}} + \mathrm{nadph}_{\mathrm{z7\_cell}}} \\[1ex]
v_{\mathrm{PPP\_z7}} &= \frac{\frac{\mathrm{M07}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z7}} \cdot V_{\mathrm{cell\_z7}} \cdot \mathrm{PPP}_{\mathrm{Vmax}} \cdot \mathrm{glc}_{\mathrm{z7\_cell}}}{\mathrm{PPP}_{\mathrm{Km\_glc}} + \mathrm{glc}_{\mathrm{z7\_cell}}} \cdot \mathrm{nadp}_{\mathrm{z7\_cell}}}{\mathrm{PPP}_{\mathrm{Km\_nadp}} + \mathrm{nadp}_{\mathrm{z7\_cell}}} \\[1ex]
v_{\mathrm{ALTD\_z7}} &= v_{\mathrm{nec\_z7}} \cdot \mathrm{alt}_{\mathrm{z7\_cell}} \cdot V_{\mathrm{cell\_z7}} \\[1ex]
v_{\mathrm{ALTR\_z7}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{alt}_{\mathrm{z7\_dead}} \cdot V_{\mathrm{cell\_z7}} \\[1ex]
v_{\mathrm{ASTD\_z7}} &= v_{\mathrm{nec\_z7}} \cdot \mathrm{ast}_{\mathrm{z7\_cell}} \cdot V_{\mathrm{cell\_z7}} \\[1ex]
v_{\mathrm{ASTR\_z7}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{ast}_{\mathrm{z7\_dead}} \cdot V_{\mathrm{cell\_z7}} \\[1ex]
v_{\mathrm{LDHD\_z7}} &= v_{\mathrm{nec\_z7}} \cdot \mathrm{ldh}_{\mathrm{z7\_cell}} \cdot V_{\mathrm{cell\_z7}} \\[1ex]
v_{\mathrm{LDHR\_z7}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{ldh}_{\mathrm{z7\_dead}} \cdot V_{\mathrm{cell\_z7}} \\[1ex]
v_{\mathrm{KD\_z7}} &= v_{\mathrm{nec\_z7}} \cdot k_{\mathrm{z7\_cell}} \cdot V_{\mathrm{cell\_z7}} \\[1ex]
v_{\mathrm{KR\_z7}} &= \mathrm{KR}_{\mathrm{k}} \cdot k_{\mathrm{z7\_dead}} \cdot V_{\mathrm{cell\_z7}} \\[1ex]
v_{\mathrm{NTCP\_z7}} &= \frac{\mathrm{M07}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z7}} \cdot V_{\mathrm{cell\_z7}} \cdot \mathrm{NTCP}_{\mathrm{Vmax}} \cdot \mathrm{tca}_{\mathrm{vas\_z7}}}{\mathrm{NTCP}_{\mathrm{Km}} + \mathrm{tca}_{\mathrm{vas\_z7}}} \\[1ex]
v_{\mathrm{BSEP\_z7}} &= \frac{\frac{\mathrm{M07}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z7}} \cdot V_{\mathrm{cell\_z7}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z7\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z7\_cell}}} \cdot \mathrm{atp}_{\mathrm{z7\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z7\_cell}}} \\[1ex]
v_{\mathrm{REP\_z7}} &= \frac{f_{\mathrm{alive\_z7}} \cdot V_{\mathrm{cell\_z7}} \cdot \mathrm{M07}_{\mathrm{\_f\_T}} \cdot \mathrm{REP}_{\mathrm{Vmax}} \cdot \mathrm{rep}_{\mathrm{z7}} \cdot \mathrm{atp}_{\mathrm{z7\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z7\_cell}}} \\[1ex]
v_{\mathrm{SDH\_z7}} &= \frac{\mathrm{M07}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z7}} \cdot V_{\mathrm{cell\_z7}} \cdot \mathrm{SDH}_{\mathrm{k}} \cdot \mathrm{suc}_{\mathrm{z7\_cell}} \cdot \mathrm{o2}_{\mathrm{z7\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z7\_cell}}} \\[1ex]
v_{\mathrm{RET\_z7}} &= \frac{\mathrm{RET}_{\mathrm{f}} \cdot \mathrm{M07}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z7}} \cdot V_{\mathrm{cell\_z7}} \cdot \mathrm{SDH}_{\mathrm{k}} \cdot \mathrm{suc}_{\mathrm{z7\_cell}} \cdot \mathrm{o2}_{\mathrm{z7\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z7\_cell}}} \\[1ex]
v_{\mathrm{FAO\_z7}} &= \frac{\frac{\mathrm{M07}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z7}} \cdot V_{\mathrm{cell\_z7}} \cdot \mathrm{FAO}_{\mathrm{Vmax}} \cdot \mathrm{fa}_{\mathrm{z7\_cell}}}{\mathrm{FAO}_{\mathrm{Km\_fa}} + \mathrm{fa}_{\mathrm{z7\_cell}}} \cdot \mathrm{nad}_{\mathrm{z7\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z7\_cell}}} \\[1ex]
v_{\mathrm{DAMPR\_z7}} &= \mathrm{M07}_{\mathrm{\_f\_T}} \cdot V_{\mathrm{cell\_z7}} \cdot \mathrm{HMGB1X}_{\mathrm{k}} \cdot \mathrm{hmgb1c}_{\mathrm{z7\_cell}} \\[1ex]
v_{\mathrm{DAMPD\_z7}} &= v_{\mathrm{nec\_z7}} \cdot f_{\mathrm{alive\_z7}} \cdot \mathrm{DAMP}_{\mathrm{content}} \cdot V_{\mathrm{cell\_z7}} \\[1ex]
v_{\mathrm{HMGB1R\_z7}} &= \mathrm{M07}_{\mathrm{\_f\_T}} \cdot V_{\mathrm{cell\_z7}} \cdot \mathrm{HMGB1R}_{\mathrm{k}} \cdot \mathrm{hmgb1}_{\mathrm{z7\_cell}} \cdot \mathopen{}\left(1 - \mathopen{}\left(1 - s_{\mathrm{hyp\_z7}}\right) \cdot \mathopen{}\left(1 - \frac{\mathrm{ros}_{\mathrm{z7\_cell}}}{\mathrm{HMGB1R}_{\mathrm{Km\_ros}} + \mathrm{ros}_{\mathrm{z7\_cell}}}\right)\right) \\[1ex]
v_{\mathrm{HMGB1D\_z7}} &= v_{\mathrm{nec\_z7}} \cdot \mathrm{hmgb1}_{\mathrm{z7\_cell}} \cdot V_{\mathrm{cell\_z7}} \\[1ex]
v_{\mathrm{HMGB1CD\_z7}} &= v_{\mathrm{nec\_z7}} \cdot \mathrm{hmgb1c}_{\mathrm{z7\_cell}} \cdot V_{\mathrm{cell\_z7}} \\[1ex]
v_{\mathrm{BUF\_z8}} &= V_{\mathrm{vas\_z8}} \cdot k_{\mathrm{co2}} \cdot \mathopen{}\left(\frac{h_{\mathrm{vas\_z8}} \cdot \mathrm{hco3}_{\mathrm{vas\_z8}}}{\mathrm{Ka}_{\mathrm{hco3}}} - \mathrm{co2}_{\mathrm{vas\_z8}}\right) \\[1ex]
v_{\mathrm{GLCIM\_z8}} &= \frac{\frac{\mathrm{M08}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z8}} \cdot V_{\mathrm{cell\_z8}} \cdot \mathrm{GLCIM}_{\mathrm{Vmax}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}} \cdot \mathopen{}\left(\mathrm{glc}_{\mathrm{vas\_z8}} - \mathrm{glc}_{\mathrm{z8\_cell}}\right)}{1 + \frac{\mathrm{glc}_{\mathrm{vas\_z8}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}} + \frac{\mathrm{glc}_{\mathrm{z8\_cell}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}}} \\[1ex]
v_{\mathrm{O2IM\_z8}} &= V_{\mathrm{cell\_z8}} \cdot \mathrm{PS}_{\mathrm{O2}} \cdot f_{\mathrm{D\_o2}} \cdot \mathopen{}\left(K_{\mathrm{O2}} \cdot \mathrm{o2}_{\mathrm{vas\_z8}} - \mathrm{o2}_{\mathrm{z8\_cell}}\right) \\[1ex]
v_{\mathrm{LACEX\_z8}} &= \frac{\frac{\mathrm{M08}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z8}} \cdot V_{\mathrm{cell\_z8}} \cdot \mathrm{LACEX}_{\mathrm{Vmax}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}} \cdot \mathopen{}\left(\mathrm{lac}_{\mathrm{z8\_cell}} - \frac{\mathrm{lac}_{\mathrm{vas\_z8}} \cdot h_{\mathrm{vas\_z8}}}{\mathrm{LACEX}_{\mathrm{h\_cell}}}\right)}{1 + \frac{\mathrm{lac}_{\mathrm{z8\_cell}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}} + \frac{\mathrm{lac}_{\mathrm{vas\_z8}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}}} \\[1ex]
v_{\mathrm{GLGP\_z8}} &= \frac{\mathrm{M08}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z8}} \cdot V_{\mathrm{cell\_z8}} \cdot \mathrm{GLGP}_{\mathrm{Vmax}} \cdot \mathrm{glyc}_{\mathrm{z8\_cell}}}{\mathrm{GLGP}_{\mathrm{Km\_glyc}} + \mathrm{glyc}_{\mathrm{z8\_cell}}} \\[1ex]
v_{\mathrm{GLC2PYR\_z8}} &= \frac{\frac{\frac{\frac{\mathrm{M08}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z8}} \cdot V_{\mathrm{cell\_z8}} \cdot \mathrm{GLC2PYR}_{\mathrm{Vmax}} \cdot \mathrm{glc}_{\mathrm{z8\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_glc}} + \mathrm{glc}_{\mathrm{z8\_cell}}} \cdot \mathrm{adp}_{\mathrm{z8\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_adp}} + \mathrm{adp}_{\mathrm{z8\_cell}}} \cdot \mathrm{nad}_{\mathrm{z8\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z8\_cell}}} \cdot 1}{1 + \mathopen{}\left(\frac{\mathopen{}\left| \mathrm{atp}_{\mathrm{z8\_cell}} \right|}{\mathrm{GLC2PYR}_{\mathrm{Ki\_atp}}}\right)^{\mathrm{GLC2PYR}_{\mathrm{n\_atp}}}} \\[1ex]
v_{\mathrm{LDH\_z8}} &= \frac{\frac{\mathrm{M08}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z8}} \cdot V_{\mathrm{cell\_z8}} \cdot \mathrm{LDH}_{\mathrm{Vmax}}}{\mathrm{LDH}_{\mathrm{Km\_pyr}} \cdot \mathrm{LDH}_{\mathrm{Km\_nadh}}} \cdot \mathopen{}\left(\mathrm{pyr}_{\mathrm{z8\_cell}} \cdot \mathrm{nadh}_{\mathrm{z8\_cell}} - \frac{\mathrm{lac}_{\mathrm{z8\_cell}} \cdot \mathrm{nad}_{\mathrm{z8\_cell}}}{\mathrm{LDH}_{\mathrm{Keq}}}\right)}{\mathopen{}\left(1 + \frac{\mathrm{pyr}_{\mathrm{z8\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_pyr}}} + \frac{\mathrm{lac}_{\mathrm{z8\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_lac}}}\right) \cdot \mathopen{}\left(1 + \frac{\mathrm{nadh}_{\mathrm{z8\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_nadh}}} + \frac{\mathrm{nad}_{\mathrm{z8\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_nad}}}\right)} \\[1ex]
v_{\mathrm{ATPU\_z8}} &= \frac{\mathrm{M08}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z8}} \cdot V_{\mathrm{cell\_z8}} \cdot \mathrm{ATPU}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z8\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z8\_cell}}} \\[1ex]
v_{\mathrm{TCA\_z8}} &= \frac{\frac{\mathrm{M08}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z8}} \cdot V_{\mathrm{cell\_z8}} \cdot \mathrm{TCA}_{\mathrm{Vmax}} \cdot \mathrm{pyr}_{\mathrm{z8\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_pyr}} + \mathrm{pyr}_{\mathrm{z8\_cell}}} \cdot \mathrm{nad}_{\mathrm{z8\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z8\_cell}}} \cdot \mathopen{}\left(1 - \mathrm{WI}_{\mathrm{ox}} \cdot s_{\mathrm{wi}}\right) \\[1ex]
v_{\mathrm{OXPHOS\_z8}} &= \frac{\frac{\frac{\mathrm{M08}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z8}} \cdot V_{\mathrm{cell\_z8}} \cdot \mathrm{OXPHOS}_{\mathrm{Vmax}} \cdot \mathrm{nadh}_{\mathrm{z8\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_nadh}} + \mathrm{nadh}_{\mathrm{z8\_cell}}} \cdot \mathrm{o2}_{\mathrm{z8\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z8\_cell}}} \cdot \mathrm{adp}_{\mathrm{z8\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_adp}} + \mathrm{adp}_{\mathrm{z8\_cell}}} \cdot \mathopen{}\left(1 - \mathrm{WI}_{\mathrm{ox}} \cdot s_{\mathrm{wi}}\right) \\[1ex]
v_{\mathrm{ROSP\_z8}} &= \frac{\frac{\mathrm{M08}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z8}} \cdot V_{\mathrm{cell\_z8}} \cdot \mathrm{ROSP}_{\mathrm{Vmax}} \cdot \mathrm{nadh}_{\mathrm{z8\_cell}}}{\mathrm{ROSP}_{\mathrm{Km\_nadh}} + \mathrm{nadh}_{\mathrm{z8\_cell}}} \cdot \mathrm{o2}_{\mathrm{z8\_cell}}}{\mathrm{ROSP}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z8\_cell}}} \cdot s_{\mathrm{hyp\_z8}} \cdot s_{\mathrm{sig\_z8}} \\[1ex]
v_{\mathrm{ROSDETOX\_z8}} &= \frac{\mathrm{M08}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z8}} \cdot V_{\mathrm{cell\_z8}} \cdot \mathrm{ROSDETOX}_{\mathrm{k}} \cdot \mathrm{gsh}_{\mathrm{z8\_cell}} \cdot \mathrm{ros}_{\mathrm{z8\_cell}}}{\mathrm{ROSDETOX}_{\mathrm{Km\_ros}} + \mathrm{ros}_{\mathrm{z8\_cell}}} \\[1ex]
v_{\mathrm{GR\_z8}} &= \frac{\mathrm{M08}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z8}} \cdot V_{\mathrm{cell\_z8}} \cdot \mathrm{GR}_{\mathrm{k}} \cdot \mathrm{gssg}_{\mathrm{z8\_cell}} \cdot \mathrm{nadph}_{\mathrm{z8\_cell}}}{\mathrm{GR}_{\mathrm{Km\_nadph}} + \mathrm{nadph}_{\mathrm{z8\_cell}}} \\[1ex]
v_{\mathrm{PPP\_z8}} &= \frac{\frac{\mathrm{M08}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z8}} \cdot V_{\mathrm{cell\_z8}} \cdot \mathrm{PPP}_{\mathrm{Vmax}} \cdot \mathrm{glc}_{\mathrm{z8\_cell}}}{\mathrm{PPP}_{\mathrm{Km\_glc}} + \mathrm{glc}_{\mathrm{z8\_cell}}} \cdot \mathrm{nadp}_{\mathrm{z8\_cell}}}{\mathrm{PPP}_{\mathrm{Km\_nadp}} + \mathrm{nadp}_{\mathrm{z8\_cell}}} \\[1ex]
v_{\mathrm{ALTD\_z8}} &= v_{\mathrm{nec\_z8}} \cdot \mathrm{alt}_{\mathrm{z8\_cell}} \cdot V_{\mathrm{cell\_z8}} \\[1ex]
v_{\mathrm{ALTR\_z8}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{alt}_{\mathrm{z8\_dead}} \cdot V_{\mathrm{cell\_z8}} \\[1ex]
v_{\mathrm{ASTD\_z8}} &= v_{\mathrm{nec\_z8}} \cdot \mathrm{ast}_{\mathrm{z8\_cell}} \cdot V_{\mathrm{cell\_z8}} \\[1ex]
v_{\mathrm{ASTR\_z8}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{ast}_{\mathrm{z8\_dead}} \cdot V_{\mathrm{cell\_z8}} \\[1ex]
v_{\mathrm{LDHD\_z8}} &= v_{\mathrm{nec\_z8}} \cdot \mathrm{ldh}_{\mathrm{z8\_cell}} \cdot V_{\mathrm{cell\_z8}} \\[1ex]
v_{\mathrm{LDHR\_z8}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{ldh}_{\mathrm{z8\_dead}} \cdot V_{\mathrm{cell\_z8}} \\[1ex]
v_{\mathrm{KD\_z8}} &= v_{\mathrm{nec\_z8}} \cdot k_{\mathrm{z8\_cell}} \cdot V_{\mathrm{cell\_z8}} \\[1ex]
v_{\mathrm{KR\_z8}} &= \mathrm{KR}_{\mathrm{k}} \cdot k_{\mathrm{z8\_dead}} \cdot V_{\mathrm{cell\_z8}} \\[1ex]
v_{\mathrm{NTCP\_z8}} &= \frac{\mathrm{M08}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z8}} \cdot V_{\mathrm{cell\_z8}} \cdot \mathrm{NTCP}_{\mathrm{Vmax}} \cdot \mathrm{tca}_{\mathrm{vas\_z8}}}{\mathrm{NTCP}_{\mathrm{Km}} + \mathrm{tca}_{\mathrm{vas\_z8}}} \\[1ex]
v_{\mathrm{BSEP\_z8}} &= \frac{\frac{\mathrm{M08}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z8}} \cdot V_{\mathrm{cell\_z8}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z8\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z8\_cell}}} \cdot \mathrm{atp}_{\mathrm{z8\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z8\_cell}}} \\[1ex]
v_{\mathrm{REP\_z8}} &= \frac{f_{\mathrm{alive\_z8}} \cdot V_{\mathrm{cell\_z8}} \cdot \mathrm{M08}_{\mathrm{\_f\_T}} \cdot \mathrm{REP}_{\mathrm{Vmax}} \cdot \mathrm{rep}_{\mathrm{z8}} \cdot \mathrm{atp}_{\mathrm{z8\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z8\_cell}}} \\[1ex]
v_{\mathrm{SDH\_z8}} &= \frac{\mathrm{M08}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z8}} \cdot V_{\mathrm{cell\_z8}} \cdot \mathrm{SDH}_{\mathrm{k}} \cdot \mathrm{suc}_{\mathrm{z8\_cell}} \cdot \mathrm{o2}_{\mathrm{z8\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z8\_cell}}} \\[1ex]
v_{\mathrm{RET\_z8}} &= \frac{\mathrm{RET}_{\mathrm{f}} \cdot \mathrm{M08}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z8}} \cdot V_{\mathrm{cell\_z8}} \cdot \mathrm{SDH}_{\mathrm{k}} \cdot \mathrm{suc}_{\mathrm{z8\_cell}} \cdot \mathrm{o2}_{\mathrm{z8\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z8\_cell}}} \\[1ex]
v_{\mathrm{FAO\_z8}} &= \frac{\frac{\mathrm{M08}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z8}} \cdot V_{\mathrm{cell\_z8}} \cdot \mathrm{FAO}_{\mathrm{Vmax}} \cdot \mathrm{fa}_{\mathrm{z8\_cell}}}{\mathrm{FAO}_{\mathrm{Km\_fa}} + \mathrm{fa}_{\mathrm{z8\_cell}}} \cdot \mathrm{nad}_{\mathrm{z8\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z8\_cell}}} \\[1ex]
v_{\mathrm{DAMPR\_z8}} &= \mathrm{M08}_{\mathrm{\_f\_T}} \cdot V_{\mathrm{cell\_z8}} \cdot \mathrm{HMGB1X}_{\mathrm{k}} \cdot \mathrm{hmgb1c}_{\mathrm{z8\_cell}} \\[1ex]
v_{\mathrm{DAMPD\_z8}} &= v_{\mathrm{nec\_z8}} \cdot f_{\mathrm{alive\_z8}} \cdot \mathrm{DAMP}_{\mathrm{content}} \cdot V_{\mathrm{cell\_z8}} \\[1ex]
v_{\mathrm{HMGB1R\_z8}} &= \mathrm{M08}_{\mathrm{\_f\_T}} \cdot V_{\mathrm{cell\_z8}} \cdot \mathrm{HMGB1R}_{\mathrm{k}} \cdot \mathrm{hmgb1}_{\mathrm{z8\_cell}} \cdot \mathopen{}\left(1 - \mathopen{}\left(1 - s_{\mathrm{hyp\_z8}}\right) \cdot \mathopen{}\left(1 - \frac{\mathrm{ros}_{\mathrm{z8\_cell}}}{\mathrm{HMGB1R}_{\mathrm{Km\_ros}} + \mathrm{ros}_{\mathrm{z8\_cell}}}\right)\right) \\[1ex]
v_{\mathrm{HMGB1D\_z8}} &= v_{\mathrm{nec\_z8}} \cdot \mathrm{hmgb1}_{\mathrm{z8\_cell}} \cdot V_{\mathrm{cell\_z8}} \\[1ex]
v_{\mathrm{HMGB1CD\_z8}} &= v_{\mathrm{nec\_z8}} \cdot \mathrm{hmgb1c}_{\mathrm{z8\_cell}} \cdot V_{\mathrm{cell\_z8}} \\[1ex]
v_{\mathrm{BUF\_z9}} &= V_{\mathrm{vas\_z9}} \cdot k_{\mathrm{co2}} \cdot \mathopen{}\left(\frac{h_{\mathrm{vas\_z9}} \cdot \mathrm{hco3}_{\mathrm{vas\_z9}}}{\mathrm{Ka}_{\mathrm{hco3}}} - \mathrm{co2}_{\mathrm{vas\_z9}}\right) \\[1ex]
v_{\mathrm{GLCIM\_z9}} &= \frac{\frac{\mathrm{M09}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z9}} \cdot V_{\mathrm{cell\_z9}} \cdot \mathrm{GLCIM}_{\mathrm{Vmax}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}} \cdot \mathopen{}\left(\mathrm{glc}_{\mathrm{vas\_z9}} - \mathrm{glc}_{\mathrm{z9\_cell}}\right)}{1 + \frac{\mathrm{glc}_{\mathrm{vas\_z9}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}} + \frac{\mathrm{glc}_{\mathrm{z9\_cell}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}}} \\[1ex]
v_{\mathrm{O2IM\_z9}} &= V_{\mathrm{cell\_z9}} \cdot \mathrm{PS}_{\mathrm{O2}} \cdot f_{\mathrm{D\_o2}} \cdot \mathopen{}\left(K_{\mathrm{O2}} \cdot \mathrm{o2}_{\mathrm{vas\_z9}} - \mathrm{o2}_{\mathrm{z9\_cell}}\right) \\[1ex]
v_{\mathrm{LACEX\_z9}} &= \frac{\frac{\mathrm{M09}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z9}} \cdot V_{\mathrm{cell\_z9}} \cdot \mathrm{LACEX}_{\mathrm{Vmax}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}} \cdot \mathopen{}\left(\mathrm{lac}_{\mathrm{z9\_cell}} - \frac{\mathrm{lac}_{\mathrm{vas\_z9}} \cdot h_{\mathrm{vas\_z9}}}{\mathrm{LACEX}_{\mathrm{h\_cell}}}\right)}{1 + \frac{\mathrm{lac}_{\mathrm{z9\_cell}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}} + \frac{\mathrm{lac}_{\mathrm{vas\_z9}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}}} \\[1ex]
v_{\mathrm{GLGP\_z9}} &= \frac{\mathrm{M09}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z9}} \cdot V_{\mathrm{cell\_z9}} \cdot \mathrm{GLGP}_{\mathrm{Vmax}} \cdot \mathrm{glyc}_{\mathrm{z9\_cell}}}{\mathrm{GLGP}_{\mathrm{Km\_glyc}} + \mathrm{glyc}_{\mathrm{z9\_cell}}} \\[1ex]
v_{\mathrm{GLC2PYR\_z9}} &= \frac{\frac{\frac{\frac{\mathrm{M09}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z9}} \cdot V_{\mathrm{cell\_z9}} \cdot \mathrm{GLC2PYR}_{\mathrm{Vmax}} \cdot \mathrm{glc}_{\mathrm{z9\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_glc}} + \mathrm{glc}_{\mathrm{z9\_cell}}} \cdot \mathrm{adp}_{\mathrm{z9\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_adp}} + \mathrm{adp}_{\mathrm{z9\_cell}}} \cdot \mathrm{nad}_{\mathrm{z9\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z9\_cell}}} \cdot 1}{1 + \mathopen{}\left(\frac{\mathopen{}\left| \mathrm{atp}_{\mathrm{z9\_cell}} \right|}{\mathrm{GLC2PYR}_{\mathrm{Ki\_atp}}}\right)^{\mathrm{GLC2PYR}_{\mathrm{n\_atp}}}} \\[1ex]
v_{\mathrm{LDH\_z9}} &= \frac{\frac{\mathrm{M09}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z9}} \cdot V_{\mathrm{cell\_z9}} \cdot \mathrm{LDH}_{\mathrm{Vmax}}}{\mathrm{LDH}_{\mathrm{Km\_pyr}} \cdot \mathrm{LDH}_{\mathrm{Km\_nadh}}} \cdot \mathopen{}\left(\mathrm{pyr}_{\mathrm{z9\_cell}} \cdot \mathrm{nadh}_{\mathrm{z9\_cell}} - \frac{\mathrm{lac}_{\mathrm{z9\_cell}} \cdot \mathrm{nad}_{\mathrm{z9\_cell}}}{\mathrm{LDH}_{\mathrm{Keq}}}\right)}{\mathopen{}\left(1 + \frac{\mathrm{pyr}_{\mathrm{z9\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_pyr}}} + \frac{\mathrm{lac}_{\mathrm{z9\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_lac}}}\right) \cdot \mathopen{}\left(1 + \frac{\mathrm{nadh}_{\mathrm{z9\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_nadh}}} + \frac{\mathrm{nad}_{\mathrm{z9\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_nad}}}\right)} \\[1ex]
v_{\mathrm{ATPU\_z9}} &= \frac{\mathrm{M09}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z9}} \cdot V_{\mathrm{cell\_z9}} \cdot \mathrm{ATPU}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z9\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z9\_cell}}} \\[1ex]
v_{\mathrm{TCA\_z9}} &= \frac{\frac{\mathrm{M09}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z9}} \cdot V_{\mathrm{cell\_z9}} \cdot \mathrm{TCA}_{\mathrm{Vmax}} \cdot \mathrm{pyr}_{\mathrm{z9\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_pyr}} + \mathrm{pyr}_{\mathrm{z9\_cell}}} \cdot \mathrm{nad}_{\mathrm{z9\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z9\_cell}}} \cdot \mathopen{}\left(1 - \mathrm{WI}_{\mathrm{ox}} \cdot s_{\mathrm{wi}}\right) \\[1ex]
v_{\mathrm{OXPHOS\_z9}} &= \frac{\frac{\frac{\mathrm{M09}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z9}} \cdot V_{\mathrm{cell\_z9}} \cdot \mathrm{OXPHOS}_{\mathrm{Vmax}} \cdot \mathrm{nadh}_{\mathrm{z9\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_nadh}} + \mathrm{nadh}_{\mathrm{z9\_cell}}} \cdot \mathrm{o2}_{\mathrm{z9\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z9\_cell}}} \cdot \mathrm{adp}_{\mathrm{z9\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_adp}} + \mathrm{adp}_{\mathrm{z9\_cell}}} \cdot \mathopen{}\left(1 - \mathrm{WI}_{\mathrm{ox}} \cdot s_{\mathrm{wi}}\right) \\[1ex]
v_{\mathrm{ROSP\_z9}} &= \frac{\frac{\mathrm{M09}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z9}} \cdot V_{\mathrm{cell\_z9}} \cdot \mathrm{ROSP}_{\mathrm{Vmax}} \cdot \mathrm{nadh}_{\mathrm{z9\_cell}}}{\mathrm{ROSP}_{\mathrm{Km\_nadh}} + \mathrm{nadh}_{\mathrm{z9\_cell}}} \cdot \mathrm{o2}_{\mathrm{z9\_cell}}}{\mathrm{ROSP}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z9\_cell}}} \cdot s_{\mathrm{hyp\_z9}} \cdot s_{\mathrm{sig\_z9}} \\[1ex]
v_{\mathrm{ROSDETOX\_z9}} &= \frac{\mathrm{M09}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z9}} \cdot V_{\mathrm{cell\_z9}} \cdot \mathrm{ROSDETOX}_{\mathrm{k}} \cdot \mathrm{gsh}_{\mathrm{z9\_cell}} \cdot \mathrm{ros}_{\mathrm{z9\_cell}}}{\mathrm{ROSDETOX}_{\mathrm{Km\_ros}} + \mathrm{ros}_{\mathrm{z9\_cell}}} \\[1ex]
v_{\mathrm{GR\_z9}} &= \frac{\mathrm{M09}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z9}} \cdot V_{\mathrm{cell\_z9}} \cdot \mathrm{GR}_{\mathrm{k}} \cdot \mathrm{gssg}_{\mathrm{z9\_cell}} \cdot \mathrm{nadph}_{\mathrm{z9\_cell}}}{\mathrm{GR}_{\mathrm{Km\_nadph}} + \mathrm{nadph}_{\mathrm{z9\_cell}}} \\[1ex]
v_{\mathrm{PPP\_z9}} &= \frac{\frac{\mathrm{M09}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z9}} \cdot V_{\mathrm{cell\_z9}} \cdot \mathrm{PPP}_{\mathrm{Vmax}} \cdot \mathrm{glc}_{\mathrm{z9\_cell}}}{\mathrm{PPP}_{\mathrm{Km\_glc}} + \mathrm{glc}_{\mathrm{z9\_cell}}} \cdot \mathrm{nadp}_{\mathrm{z9\_cell}}}{\mathrm{PPP}_{\mathrm{Km\_nadp}} + \mathrm{nadp}_{\mathrm{z9\_cell}}} \\[1ex]
v_{\mathrm{ALTD\_z9}} &= v_{\mathrm{nec\_z9}} \cdot \mathrm{alt}_{\mathrm{z9\_cell}} \cdot V_{\mathrm{cell\_z9}} \\[1ex]
v_{\mathrm{ALTR\_z9}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{alt}_{\mathrm{z9\_dead}} \cdot V_{\mathrm{cell\_z9}} \\[1ex]
v_{\mathrm{ASTD\_z9}} &= v_{\mathrm{nec\_z9}} \cdot \mathrm{ast}_{\mathrm{z9\_cell}} \cdot V_{\mathrm{cell\_z9}} \\[1ex]
v_{\mathrm{ASTR\_z9}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{ast}_{\mathrm{z9\_dead}} \cdot V_{\mathrm{cell\_z9}} \\[1ex]
v_{\mathrm{LDHD\_z9}} &= v_{\mathrm{nec\_z9}} \cdot \mathrm{ldh}_{\mathrm{z9\_cell}} \cdot V_{\mathrm{cell\_z9}} \\[1ex]
v_{\mathrm{LDHR\_z9}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{ldh}_{\mathrm{z9\_dead}} \cdot V_{\mathrm{cell\_z9}} \\[1ex]
v_{\mathrm{KD\_z9}} &= v_{\mathrm{nec\_z9}} \cdot k_{\mathrm{z9\_cell}} \cdot V_{\mathrm{cell\_z9}} \\[1ex]
v_{\mathrm{KR\_z9}} &= \mathrm{KR}_{\mathrm{k}} \cdot k_{\mathrm{z9\_dead}} \cdot V_{\mathrm{cell\_z9}} \\[1ex]
v_{\mathrm{NTCP\_z9}} &= \frac{\mathrm{M09}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z9}} \cdot V_{\mathrm{cell\_z9}} \cdot \mathrm{NTCP}_{\mathrm{Vmax}} \cdot \mathrm{tca}_{\mathrm{vas\_z9}}}{\mathrm{NTCP}_{\mathrm{Km}} + \mathrm{tca}_{\mathrm{vas\_z9}}} \\[1ex]
v_{\mathrm{BSEP\_z9}} &= \frac{\frac{\mathrm{M09}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z9}} \cdot V_{\mathrm{cell\_z9}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z9\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z9\_cell}}} \cdot \mathrm{atp}_{\mathrm{z9\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z9\_cell}}} \\[1ex]
v_{\mathrm{REP\_z9}} &= \frac{f_{\mathrm{alive\_z9}} \cdot V_{\mathrm{cell\_z9}} \cdot \mathrm{M09}_{\mathrm{\_f\_T}} \cdot \mathrm{REP}_{\mathrm{Vmax}} \cdot \mathrm{rep}_{\mathrm{z9}} \cdot \mathrm{atp}_{\mathrm{z9\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z9\_cell}}} \\[1ex]
v_{\mathrm{SDH\_z9}} &= \frac{\mathrm{M09}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z9}} \cdot V_{\mathrm{cell\_z9}} \cdot \mathrm{SDH}_{\mathrm{k}} \cdot \mathrm{suc}_{\mathrm{z9\_cell}} \cdot \mathrm{o2}_{\mathrm{z9\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z9\_cell}}} \\[1ex]
v_{\mathrm{RET\_z9}} &= \frac{\mathrm{RET}_{\mathrm{f}} \cdot \mathrm{M09}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z9}} \cdot V_{\mathrm{cell\_z9}} \cdot \mathrm{SDH}_{\mathrm{k}} \cdot \mathrm{suc}_{\mathrm{z9\_cell}} \cdot \mathrm{o2}_{\mathrm{z9\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z9\_cell}}} \\[1ex]
v_{\mathrm{FAO\_z9}} &= \frac{\frac{\mathrm{M09}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z9}} \cdot V_{\mathrm{cell\_z9}} \cdot \mathrm{FAO}_{\mathrm{Vmax}} \cdot \mathrm{fa}_{\mathrm{z9\_cell}}}{\mathrm{FAO}_{\mathrm{Km\_fa}} + \mathrm{fa}_{\mathrm{z9\_cell}}} \cdot \mathrm{nad}_{\mathrm{z9\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z9\_cell}}} \\[1ex]
v_{\mathrm{DAMPR\_z9}} &= \mathrm{M09}_{\mathrm{\_f\_T}} \cdot V_{\mathrm{cell\_z9}} \cdot \mathrm{HMGB1X}_{\mathrm{k}} \cdot \mathrm{hmgb1c}_{\mathrm{z9\_cell}} \\[1ex]
v_{\mathrm{DAMPD\_z9}} &= v_{\mathrm{nec\_z9}} \cdot f_{\mathrm{alive\_z9}} \cdot \mathrm{DAMP}_{\mathrm{content}} \cdot V_{\mathrm{cell\_z9}} \\[1ex]
v_{\mathrm{HMGB1R\_z9}} &= \mathrm{M09}_{\mathrm{\_f\_T}} \cdot V_{\mathrm{cell\_z9}} \cdot \mathrm{HMGB1R}_{\mathrm{k}} \cdot \mathrm{hmgb1}_{\mathrm{z9\_cell}} \cdot \mathopen{}\left(1 - \mathopen{}\left(1 - s_{\mathrm{hyp\_z9}}\right) \cdot \mathopen{}\left(1 - \frac{\mathrm{ros}_{\mathrm{z9\_cell}}}{\mathrm{HMGB1R}_{\mathrm{Km\_ros}} + \mathrm{ros}_{\mathrm{z9\_cell}}}\right)\right) \\[1ex]
v_{\mathrm{HMGB1D\_z9}} &= v_{\mathrm{nec\_z9}} \cdot \mathrm{hmgb1}_{\mathrm{z9\_cell}} \cdot V_{\mathrm{cell\_z9}} \\[1ex]
v_{\mathrm{HMGB1CD\_z9}} &= v_{\mathrm{nec\_z9}} \cdot \mathrm{hmgb1c}_{\mathrm{z9\_cell}} \cdot V_{\mathrm{cell\_z9}} \\[1ex]
v_{\mathrm{BUF\_z10}} &= V_{\mathrm{vas\_z10}} \cdot k_{\mathrm{co2}} \cdot \mathopen{}\left(\frac{h_{\mathrm{vas\_z10}} \cdot \mathrm{hco3}_{\mathrm{vas\_z10}}}{\mathrm{Ka}_{\mathrm{hco3}}} - \mathrm{co2}_{\mathrm{vas\_z10}}\right) \\[1ex]
v_{\mathrm{GLCIM\_z10}} &= \frac{\frac{\mathrm{M10}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z10}} \cdot V_{\mathrm{cell\_z10}} \cdot \mathrm{GLCIM}_{\mathrm{Vmax}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}} \cdot \mathopen{}\left(\mathrm{glc}_{\mathrm{vas\_z10}} - \mathrm{glc}_{\mathrm{z10\_cell}}\right)}{1 + \frac{\mathrm{glc}_{\mathrm{vas\_z10}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}} + \frac{\mathrm{glc}_{\mathrm{z10\_cell}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}}} \\[1ex]
v_{\mathrm{O2IM\_z10}} &= V_{\mathrm{cell\_z10}} \cdot \mathrm{PS}_{\mathrm{O2}} \cdot f_{\mathrm{D\_o2}} \cdot \mathopen{}\left(K_{\mathrm{O2}} \cdot \mathrm{o2}_{\mathrm{vas\_z10}} - \mathrm{o2}_{\mathrm{z10\_cell}}\right) \\[1ex]
v_{\mathrm{LACEX\_z10}} &= \frac{\frac{\mathrm{M10}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z10}} \cdot V_{\mathrm{cell\_z10}} \cdot \mathrm{LACEX}_{\mathrm{Vmax}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}} \cdot \mathopen{}\left(\mathrm{lac}_{\mathrm{z10\_cell}} - \frac{\mathrm{lac}_{\mathrm{vas\_z10}} \cdot h_{\mathrm{vas\_z10}}}{\mathrm{LACEX}_{\mathrm{h\_cell}}}\right)}{1 + \frac{\mathrm{lac}_{\mathrm{z10\_cell}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}} + \frac{\mathrm{lac}_{\mathrm{vas\_z10}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}}} \\[1ex]
v_{\mathrm{GLGP\_z10}} &= \frac{\mathrm{M10}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z10}} \cdot V_{\mathrm{cell\_z10}} \cdot \mathrm{GLGP}_{\mathrm{Vmax}} \cdot \mathrm{glyc}_{\mathrm{z10\_cell}}}{\mathrm{GLGP}_{\mathrm{Km\_glyc}} + \mathrm{glyc}_{\mathrm{z10\_cell}}} \\[1ex]
v_{\mathrm{GLC2PYR\_z10}} &= \frac{\frac{\frac{\frac{\mathrm{M10}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z10}} \cdot V_{\mathrm{cell\_z10}} \cdot \mathrm{GLC2PYR}_{\mathrm{Vmax}} \cdot \mathrm{glc}_{\mathrm{z10\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_glc}} + \mathrm{glc}_{\mathrm{z10\_cell}}} \cdot \mathrm{adp}_{\mathrm{z10\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_adp}} + \mathrm{adp}_{\mathrm{z10\_cell}}} \cdot \mathrm{nad}_{\mathrm{z10\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z10\_cell}}} \cdot 1}{1 + \mathopen{}\left(\frac{\mathopen{}\left| \mathrm{atp}_{\mathrm{z10\_cell}} \right|}{\mathrm{GLC2PYR}_{\mathrm{Ki\_atp}}}\right)^{\mathrm{GLC2PYR}_{\mathrm{n\_atp}}}} \\[1ex]
v_{\mathrm{LDH\_z10}} &= \frac{\frac{\mathrm{M10}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z10}} \cdot V_{\mathrm{cell\_z10}} \cdot \mathrm{LDH}_{\mathrm{Vmax}}}{\mathrm{LDH}_{\mathrm{Km\_pyr}} \cdot \mathrm{LDH}_{\mathrm{Km\_nadh}}} \cdot \mathopen{}\left(\mathrm{pyr}_{\mathrm{z10\_cell}} \cdot \mathrm{nadh}_{\mathrm{z10\_cell}} - \frac{\mathrm{lac}_{\mathrm{z10\_cell}} \cdot \mathrm{nad}_{\mathrm{z10\_cell}}}{\mathrm{LDH}_{\mathrm{Keq}}}\right)}{\mathopen{}\left(1 + \frac{\mathrm{pyr}_{\mathrm{z10\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_pyr}}} + \frac{\mathrm{lac}_{\mathrm{z10\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_lac}}}\right) \cdot \mathopen{}\left(1 + \frac{\mathrm{nadh}_{\mathrm{z10\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_nadh}}} + \frac{\mathrm{nad}_{\mathrm{z10\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_nad}}}\right)} \\[1ex]
v_{\mathrm{ATPU\_z10}} &= \frac{\mathrm{M10}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z10}} \cdot V_{\mathrm{cell\_z10}} \cdot \mathrm{ATPU}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z10\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z10\_cell}}} \\[1ex]
v_{\mathrm{TCA\_z10}} &= \frac{\frac{\mathrm{M10}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z10}} \cdot V_{\mathrm{cell\_z10}} \cdot \mathrm{TCA}_{\mathrm{Vmax}} \cdot \mathrm{pyr}_{\mathrm{z10\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_pyr}} + \mathrm{pyr}_{\mathrm{z10\_cell}}} \cdot \mathrm{nad}_{\mathrm{z10\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z10\_cell}}} \cdot \mathopen{}\left(1 - \mathrm{WI}_{\mathrm{ox}} \cdot s_{\mathrm{wi}}\right) \\[1ex]
v_{\mathrm{OXPHOS\_z10}} &= \frac{\frac{\frac{\mathrm{M10}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z10}} \cdot V_{\mathrm{cell\_z10}} \cdot \mathrm{OXPHOS}_{\mathrm{Vmax}} \cdot \mathrm{nadh}_{\mathrm{z10\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_nadh}} + \mathrm{nadh}_{\mathrm{z10\_cell}}} \cdot \mathrm{o2}_{\mathrm{z10\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z10\_cell}}} \cdot \mathrm{adp}_{\mathrm{z10\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_adp}} + \mathrm{adp}_{\mathrm{z10\_cell}}} \cdot \mathopen{}\left(1 - \mathrm{WI}_{\mathrm{ox}} \cdot s_{\mathrm{wi}}\right) \\[1ex]
v_{\mathrm{ROSP\_z10}} &= \frac{\frac{\mathrm{M10}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z10}} \cdot V_{\mathrm{cell\_z10}} \cdot \mathrm{ROSP}_{\mathrm{Vmax}} \cdot \mathrm{nadh}_{\mathrm{z10\_cell}}}{\mathrm{ROSP}_{\mathrm{Km\_nadh}} + \mathrm{nadh}_{\mathrm{z10\_cell}}} \cdot \mathrm{o2}_{\mathrm{z10\_cell}}}{\mathrm{ROSP}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z10\_cell}}} \cdot s_{\mathrm{hyp\_z10}} \cdot s_{\mathrm{sig\_z10}} \\[1ex]
v_{\mathrm{ROSDETOX\_z10}} &= \frac{\mathrm{M10}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z10}} \cdot V_{\mathrm{cell\_z10}} \cdot \mathrm{ROSDETOX}_{\mathrm{k}} \cdot \mathrm{gsh}_{\mathrm{z10\_cell}} \cdot \mathrm{ros}_{\mathrm{z10\_cell}}}{\mathrm{ROSDETOX}_{\mathrm{Km\_ros}} + \mathrm{ros}_{\mathrm{z10\_cell}}} \\[1ex]
v_{\mathrm{GR\_z10}} &= \frac{\mathrm{M10}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z10}} \cdot V_{\mathrm{cell\_z10}} \cdot \mathrm{GR}_{\mathrm{k}} \cdot \mathrm{gssg}_{\mathrm{z10\_cell}} \cdot \mathrm{nadph}_{\mathrm{z10\_cell}}}{\mathrm{GR}_{\mathrm{Km\_nadph}} + \mathrm{nadph}_{\mathrm{z10\_cell}}} \\[1ex]
v_{\mathrm{PPP\_z10}} &= \frac{\frac{\mathrm{M10}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z10}} \cdot V_{\mathrm{cell\_z10}} \cdot \mathrm{PPP}_{\mathrm{Vmax}} \cdot \mathrm{glc}_{\mathrm{z10\_cell}}}{\mathrm{PPP}_{\mathrm{Km\_glc}} + \mathrm{glc}_{\mathrm{z10\_cell}}} \cdot \mathrm{nadp}_{\mathrm{z10\_cell}}}{\mathrm{PPP}_{\mathrm{Km\_nadp}} + \mathrm{nadp}_{\mathrm{z10\_cell}}} \\[1ex]
v_{\mathrm{ALTD\_z10}} &= v_{\mathrm{nec\_z10}} \cdot \mathrm{alt}_{\mathrm{z10\_cell}} \cdot V_{\mathrm{cell\_z10}} \\[1ex]
v_{\mathrm{ALTR\_z10}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{alt}_{\mathrm{z10\_dead}} \cdot V_{\mathrm{cell\_z10}} \\[1ex]
v_{\mathrm{ASTD\_z10}} &= v_{\mathrm{nec\_z10}} \cdot \mathrm{ast}_{\mathrm{z10\_cell}} \cdot V_{\mathrm{cell\_z10}} \\[1ex]
v_{\mathrm{ASTR\_z10}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{ast}_{\mathrm{z10\_dead}} \cdot V_{\mathrm{cell\_z10}} \\[1ex]
v_{\mathrm{LDHD\_z10}} &= v_{\mathrm{nec\_z10}} \cdot \mathrm{ldh}_{\mathrm{z10\_cell}} \cdot V_{\mathrm{cell\_z10}} \\[1ex]
v_{\mathrm{LDHR\_z10}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{ldh}_{\mathrm{z10\_dead}} \cdot V_{\mathrm{cell\_z10}} \\[1ex]
v_{\mathrm{KD\_z10}} &= v_{\mathrm{nec\_z10}} \cdot k_{\mathrm{z10\_cell}} \cdot V_{\mathrm{cell\_z10}} \\[1ex]
v_{\mathrm{KR\_z10}} &= \mathrm{KR}_{\mathrm{k}} \cdot k_{\mathrm{z10\_dead}} \cdot V_{\mathrm{cell\_z10}} \\[1ex]
v_{\mathrm{NTCP\_z10}} &= \frac{\mathrm{M10}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z10}} \cdot V_{\mathrm{cell\_z10}} \cdot \mathrm{NTCP}_{\mathrm{Vmax}} \cdot \mathrm{tca}_{\mathrm{vas\_z10}}}{\mathrm{NTCP}_{\mathrm{Km}} + \mathrm{tca}_{\mathrm{vas\_z10}}} \\[1ex]
v_{\mathrm{BSEP\_z10}} &= \frac{\frac{\mathrm{M10}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z10}} \cdot V_{\mathrm{cell\_z10}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z10\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z10\_cell}}} \cdot \mathrm{atp}_{\mathrm{z10\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z10\_cell}}} \\[1ex]
v_{\mathrm{REP\_z10}} &= \frac{f_{\mathrm{alive\_z10}} \cdot V_{\mathrm{cell\_z10}} \cdot \mathrm{M10}_{\mathrm{\_f\_T}} \cdot \mathrm{REP}_{\mathrm{Vmax}} \cdot \mathrm{rep}_{\mathrm{z10}} \cdot \mathrm{atp}_{\mathrm{z10\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z10\_cell}}} \\[1ex]
v_{\mathrm{SDH\_z10}} &= \frac{\mathrm{M10}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z10}} \cdot V_{\mathrm{cell\_z10}} \cdot \mathrm{SDH}_{\mathrm{k}} \cdot \mathrm{suc}_{\mathrm{z10\_cell}} \cdot \mathrm{o2}_{\mathrm{z10\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z10\_cell}}} \\[1ex]
v_{\mathrm{RET\_z10}} &= \frac{\mathrm{RET}_{\mathrm{f}} \cdot \mathrm{M10}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z10}} \cdot V_{\mathrm{cell\_z10}} \cdot \mathrm{SDH}_{\mathrm{k}} \cdot \mathrm{suc}_{\mathrm{z10\_cell}} \cdot \mathrm{o2}_{\mathrm{z10\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z10\_cell}}} \\[1ex]
v_{\mathrm{FAO\_z10}} &= \frac{\frac{\mathrm{M10}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z10}} \cdot V_{\mathrm{cell\_z10}} \cdot \mathrm{FAO}_{\mathrm{Vmax}} \cdot \mathrm{fa}_{\mathrm{z10\_cell}}}{\mathrm{FAO}_{\mathrm{Km\_fa}} + \mathrm{fa}_{\mathrm{z10\_cell}}} \cdot \mathrm{nad}_{\mathrm{z10\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z10\_cell}}} \\[1ex]
v_{\mathrm{DAMPR\_z10}} &= \mathrm{M10}_{\mathrm{\_f\_T}} \cdot V_{\mathrm{cell\_z10}} \cdot \mathrm{HMGB1X}_{\mathrm{k}} \cdot \mathrm{hmgb1c}_{\mathrm{z10\_cell}} \\[1ex]
v_{\mathrm{DAMPD\_z10}} &= v_{\mathrm{nec\_z10}} \cdot f_{\mathrm{alive\_z10}} \cdot \mathrm{DAMP}_{\mathrm{content}} \cdot V_{\mathrm{cell\_z10}} \\[1ex]
v_{\mathrm{HMGB1R\_z10}} &= \mathrm{M10}_{\mathrm{\_f\_T}} \cdot V_{\mathrm{cell\_z10}} \cdot \mathrm{HMGB1R}_{\mathrm{k}} \cdot \mathrm{hmgb1}_{\mathrm{z10\_cell}} \cdot \mathopen{}\left(1 - \mathopen{}\left(1 - s_{\mathrm{hyp\_z10}}\right) \cdot \mathopen{}\left(1 - \frac{\mathrm{ros}_{\mathrm{z10\_cell}}}{\mathrm{HMGB1R}_{\mathrm{Km\_ros}} + \mathrm{ros}_{\mathrm{z10\_cell}}}\right)\right) \\[1ex]
v_{\mathrm{HMGB1D\_z10}} &= v_{\mathrm{nec\_z10}} \cdot \mathrm{hmgb1}_{\mathrm{z10\_cell}} \cdot V_{\mathrm{cell\_z10}} \\[1ex]
v_{\mathrm{HMGB1CD\_z10}} &= v_{\mathrm{nec\_z10}} \cdot \mathrm{hmgb1c}_{\mathrm{z10\_cell}} \cdot V_{\mathrm{cell\_z10}} \\[1ex]
v_{\mathrm{BUF\_z11}} &= V_{\mathrm{vas\_z11}} \cdot k_{\mathrm{co2}} \cdot \mathopen{}\left(\frac{h_{\mathrm{vas\_z11}} \cdot \mathrm{hco3}_{\mathrm{vas\_z11}}}{\mathrm{Ka}_{\mathrm{hco3}}} - \mathrm{co2}_{\mathrm{vas\_z11}}\right) \\[1ex]
v_{\mathrm{GLCIM\_z11}} &= \frac{\frac{\mathrm{M11}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z11}} \cdot V_{\mathrm{cell\_z11}} \cdot \mathrm{GLCIM}_{\mathrm{Vmax}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}} \cdot \mathopen{}\left(\mathrm{glc}_{\mathrm{vas\_z11}} - \mathrm{glc}_{\mathrm{z11\_cell}}\right)}{1 + \frac{\mathrm{glc}_{\mathrm{vas\_z11}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}} + \frac{\mathrm{glc}_{\mathrm{z11\_cell}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}}} \\[1ex]
v_{\mathrm{O2IM\_z11}} &= V_{\mathrm{cell\_z11}} \cdot \mathrm{PS}_{\mathrm{O2}} \cdot f_{\mathrm{D\_o2}} \cdot \mathopen{}\left(K_{\mathrm{O2}} \cdot \mathrm{o2}_{\mathrm{vas\_z11}} - \mathrm{o2}_{\mathrm{z11\_cell}}\right) \\[1ex]
v_{\mathrm{LACEX\_z11}} &= \frac{\frac{\mathrm{M11}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z11}} \cdot V_{\mathrm{cell\_z11}} \cdot \mathrm{LACEX}_{\mathrm{Vmax}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}} \cdot \mathopen{}\left(\mathrm{lac}_{\mathrm{z11\_cell}} - \frac{\mathrm{lac}_{\mathrm{vas\_z11}} \cdot h_{\mathrm{vas\_z11}}}{\mathrm{LACEX}_{\mathrm{h\_cell}}}\right)}{1 + \frac{\mathrm{lac}_{\mathrm{z11\_cell}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}} + \frac{\mathrm{lac}_{\mathrm{vas\_z11}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}}} \\[1ex]
v_{\mathrm{GLGP\_z11}} &= \frac{\mathrm{M11}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z11}} \cdot V_{\mathrm{cell\_z11}} \cdot \mathrm{GLGP}_{\mathrm{Vmax}} \cdot \mathrm{glyc}_{\mathrm{z11\_cell}}}{\mathrm{GLGP}_{\mathrm{Km\_glyc}} + \mathrm{glyc}_{\mathrm{z11\_cell}}} \\[1ex]
v_{\mathrm{GLC2PYR\_z11}} &= \frac{\frac{\frac{\frac{\mathrm{M11}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z11}} \cdot V_{\mathrm{cell\_z11}} \cdot \mathrm{GLC2PYR}_{\mathrm{Vmax}} \cdot \mathrm{glc}_{\mathrm{z11\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_glc}} + \mathrm{glc}_{\mathrm{z11\_cell}}} \cdot \mathrm{adp}_{\mathrm{z11\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_adp}} + \mathrm{adp}_{\mathrm{z11\_cell}}} \cdot \mathrm{nad}_{\mathrm{z11\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z11\_cell}}} \cdot 1}{1 + \mathopen{}\left(\frac{\mathopen{}\left| \mathrm{atp}_{\mathrm{z11\_cell}} \right|}{\mathrm{GLC2PYR}_{\mathrm{Ki\_atp}}}\right)^{\mathrm{GLC2PYR}_{\mathrm{n\_atp}}}} \\[1ex]
v_{\mathrm{LDH\_z11}} &= \frac{\frac{\mathrm{M11}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z11}} \cdot V_{\mathrm{cell\_z11}} \cdot \mathrm{LDH}_{\mathrm{Vmax}}}{\mathrm{LDH}_{\mathrm{Km\_pyr}} \cdot \mathrm{LDH}_{\mathrm{Km\_nadh}}} \cdot \mathopen{}\left(\mathrm{pyr}_{\mathrm{z11\_cell}} \cdot \mathrm{nadh}_{\mathrm{z11\_cell}} - \frac{\mathrm{lac}_{\mathrm{z11\_cell}} \cdot \mathrm{nad}_{\mathrm{z11\_cell}}}{\mathrm{LDH}_{\mathrm{Keq}}}\right)}{\mathopen{}\left(1 + \frac{\mathrm{pyr}_{\mathrm{z11\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_pyr}}} + \frac{\mathrm{lac}_{\mathrm{z11\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_lac}}}\right) \cdot \mathopen{}\left(1 + \frac{\mathrm{nadh}_{\mathrm{z11\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_nadh}}} + \frac{\mathrm{nad}_{\mathrm{z11\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_nad}}}\right)} \\[1ex]
v_{\mathrm{ATPU\_z11}} &= \frac{\mathrm{M11}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z11}} \cdot V_{\mathrm{cell\_z11}} \cdot \mathrm{ATPU}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z11\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z11\_cell}}} \\[1ex]
v_{\mathrm{TCA\_z11}} &= \frac{\frac{\mathrm{M11}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z11}} \cdot V_{\mathrm{cell\_z11}} \cdot \mathrm{TCA}_{\mathrm{Vmax}} \cdot \mathrm{pyr}_{\mathrm{z11\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_pyr}} + \mathrm{pyr}_{\mathrm{z11\_cell}}} \cdot \mathrm{nad}_{\mathrm{z11\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z11\_cell}}} \cdot \mathopen{}\left(1 - \mathrm{WI}_{\mathrm{ox}} \cdot s_{\mathrm{wi}}\right) \\[1ex]
v_{\mathrm{OXPHOS\_z11}} &= \frac{\frac{\frac{\mathrm{M11}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z11}} \cdot V_{\mathrm{cell\_z11}} \cdot \mathrm{OXPHOS}_{\mathrm{Vmax}} \cdot \mathrm{nadh}_{\mathrm{z11\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_nadh}} + \mathrm{nadh}_{\mathrm{z11\_cell}}} \cdot \mathrm{o2}_{\mathrm{z11\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z11\_cell}}} \cdot \mathrm{adp}_{\mathrm{z11\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_adp}} + \mathrm{adp}_{\mathrm{z11\_cell}}} \cdot \mathopen{}\left(1 - \mathrm{WI}_{\mathrm{ox}} \cdot s_{\mathrm{wi}}\right) \\[1ex]
v_{\mathrm{ROSP\_z11}} &= \frac{\frac{\mathrm{M11}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z11}} \cdot V_{\mathrm{cell\_z11}} \cdot \mathrm{ROSP}_{\mathrm{Vmax}} \cdot \mathrm{nadh}_{\mathrm{z11\_cell}}}{\mathrm{ROSP}_{\mathrm{Km\_nadh}} + \mathrm{nadh}_{\mathrm{z11\_cell}}} \cdot \mathrm{o2}_{\mathrm{z11\_cell}}}{\mathrm{ROSP}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z11\_cell}}} \cdot s_{\mathrm{hyp\_z11}} \cdot s_{\mathrm{sig\_z11}} \\[1ex]
v_{\mathrm{ROSDETOX\_z11}} &= \frac{\mathrm{M11}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z11}} \cdot V_{\mathrm{cell\_z11}} \cdot \mathrm{ROSDETOX}_{\mathrm{k}} \cdot \mathrm{gsh}_{\mathrm{z11\_cell}} \cdot \mathrm{ros}_{\mathrm{z11\_cell}}}{\mathrm{ROSDETOX}_{\mathrm{Km\_ros}} + \mathrm{ros}_{\mathrm{z11\_cell}}} \\[1ex]
v_{\mathrm{GR\_z11}} &= \frac{\mathrm{M11}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z11}} \cdot V_{\mathrm{cell\_z11}} \cdot \mathrm{GR}_{\mathrm{k}} \cdot \mathrm{gssg}_{\mathrm{z11\_cell}} \cdot \mathrm{nadph}_{\mathrm{z11\_cell}}}{\mathrm{GR}_{\mathrm{Km\_nadph}} + \mathrm{nadph}_{\mathrm{z11\_cell}}} \\[1ex]
v_{\mathrm{PPP\_z11}} &= \frac{\frac{\mathrm{M11}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z11}} \cdot V_{\mathrm{cell\_z11}} \cdot \mathrm{PPP}_{\mathrm{Vmax}} \cdot \mathrm{glc}_{\mathrm{z11\_cell}}}{\mathrm{PPP}_{\mathrm{Km\_glc}} + \mathrm{glc}_{\mathrm{z11\_cell}}} \cdot \mathrm{nadp}_{\mathrm{z11\_cell}}}{\mathrm{PPP}_{\mathrm{Km\_nadp}} + \mathrm{nadp}_{\mathrm{z11\_cell}}} \\[1ex]
v_{\mathrm{ALTD\_z11}} &= v_{\mathrm{nec\_z11}} \cdot \mathrm{alt}_{\mathrm{z11\_cell}} \cdot V_{\mathrm{cell\_z11}} \\[1ex]
v_{\mathrm{ALTR\_z11}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{alt}_{\mathrm{z11\_dead}} \cdot V_{\mathrm{cell\_z11}} \\[1ex]
v_{\mathrm{ASTD\_z11}} &= v_{\mathrm{nec\_z11}} \cdot \mathrm{ast}_{\mathrm{z11\_cell}} \cdot V_{\mathrm{cell\_z11}} \\[1ex]
v_{\mathrm{ASTR\_z11}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{ast}_{\mathrm{z11\_dead}} \cdot V_{\mathrm{cell\_z11}} \\[1ex]
v_{\mathrm{LDHD\_z11}} &= v_{\mathrm{nec\_z11}} \cdot \mathrm{ldh}_{\mathrm{z11\_cell}} \cdot V_{\mathrm{cell\_z11}} \\[1ex]
v_{\mathrm{LDHR\_z11}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{ldh}_{\mathrm{z11\_dead}} \cdot V_{\mathrm{cell\_z11}} \\[1ex]
v_{\mathrm{KD\_z11}} &= v_{\mathrm{nec\_z11}} \cdot k_{\mathrm{z11\_cell}} \cdot V_{\mathrm{cell\_z11}} \\[1ex]
v_{\mathrm{KR\_z11}} &= \mathrm{KR}_{\mathrm{k}} \cdot k_{\mathrm{z11\_dead}} \cdot V_{\mathrm{cell\_z11}} \\[1ex]
v_{\mathrm{NTCP\_z11}} &= \frac{\mathrm{M11}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z11}} \cdot V_{\mathrm{cell\_z11}} \cdot \mathrm{NTCP}_{\mathrm{Vmax}} \cdot \mathrm{tca}_{\mathrm{vas\_z11}}}{\mathrm{NTCP}_{\mathrm{Km}} + \mathrm{tca}_{\mathrm{vas\_z11}}} \\[1ex]
v_{\mathrm{BSEP\_z11}} &= \frac{\frac{\mathrm{M11}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z11}} \cdot V_{\mathrm{cell\_z11}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z11\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z11\_cell}}} \cdot \mathrm{atp}_{\mathrm{z11\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z11\_cell}}} \\[1ex]
v_{\mathrm{REP\_z11}} &= \frac{f_{\mathrm{alive\_z11}} \cdot V_{\mathrm{cell\_z11}} \cdot \mathrm{M11}_{\mathrm{\_f\_T}} \cdot \mathrm{REP}_{\mathrm{Vmax}} \cdot \mathrm{rep}_{\mathrm{z11}} \cdot \mathrm{atp}_{\mathrm{z11\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z11\_cell}}} \\[1ex]
v_{\mathrm{SDH\_z11}} &= \frac{\mathrm{M11}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z11}} \cdot V_{\mathrm{cell\_z11}} \cdot \mathrm{SDH}_{\mathrm{k}} \cdot \mathrm{suc}_{\mathrm{z11\_cell}} \cdot \mathrm{o2}_{\mathrm{z11\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z11\_cell}}} \\[1ex]
v_{\mathrm{RET\_z11}} &= \frac{\mathrm{RET}_{\mathrm{f}} \cdot \mathrm{M11}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z11}} \cdot V_{\mathrm{cell\_z11}} \cdot \mathrm{SDH}_{\mathrm{k}} \cdot \mathrm{suc}_{\mathrm{z11\_cell}} \cdot \mathrm{o2}_{\mathrm{z11\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z11\_cell}}} \\[1ex]
v_{\mathrm{FAO\_z11}} &= \frac{\frac{\mathrm{M11}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z11}} \cdot V_{\mathrm{cell\_z11}} \cdot \mathrm{FAO}_{\mathrm{Vmax}} \cdot \mathrm{fa}_{\mathrm{z11\_cell}}}{\mathrm{FAO}_{\mathrm{Km\_fa}} + \mathrm{fa}_{\mathrm{z11\_cell}}} \cdot \mathrm{nad}_{\mathrm{z11\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z11\_cell}}} \\[1ex]
v_{\mathrm{DAMPR\_z11}} &= \mathrm{M11}_{\mathrm{\_f\_T}} \cdot V_{\mathrm{cell\_z11}} \cdot \mathrm{HMGB1X}_{\mathrm{k}} \cdot \mathrm{hmgb1c}_{\mathrm{z11\_cell}} \\[1ex]
v_{\mathrm{DAMPD\_z11}} &= v_{\mathrm{nec\_z11}} \cdot f_{\mathrm{alive\_z11}} \cdot \mathrm{DAMP}_{\mathrm{content}} \cdot V_{\mathrm{cell\_z11}} \\[1ex]
v_{\mathrm{HMGB1R\_z11}} &= \mathrm{M11}_{\mathrm{\_f\_T}} \cdot V_{\mathrm{cell\_z11}} \cdot \mathrm{HMGB1R}_{\mathrm{k}} \cdot \mathrm{hmgb1}_{\mathrm{z11\_cell}} \cdot \mathopen{}\left(1 - \mathopen{}\left(1 - s_{\mathrm{hyp\_z11}}\right) \cdot \mathopen{}\left(1 - \frac{\mathrm{ros}_{\mathrm{z11\_cell}}}{\mathrm{HMGB1R}_{\mathrm{Km\_ros}} + \mathrm{ros}_{\mathrm{z11\_cell}}}\right)\right) \\[1ex]
v_{\mathrm{HMGB1D\_z11}} &= v_{\mathrm{nec\_z11}} \cdot \mathrm{hmgb1}_{\mathrm{z11\_cell}} \cdot V_{\mathrm{cell\_z11}} \\[1ex]
v_{\mathrm{HMGB1CD\_z11}} &= v_{\mathrm{nec\_z11}} \cdot \mathrm{hmgb1c}_{\mathrm{z11\_cell}} \cdot V_{\mathrm{cell\_z11}} \\[1ex]
v_{\mathrm{BUF\_z12}} &= V_{\mathrm{vas\_z12}} \cdot k_{\mathrm{co2}} \cdot \mathopen{}\left(\frac{h_{\mathrm{vas\_z12}} \cdot \mathrm{hco3}_{\mathrm{vas\_z12}}}{\mathrm{Ka}_{\mathrm{hco3}}} - \mathrm{co2}_{\mathrm{vas\_z12}}\right) \\[1ex]
v_{\mathrm{GLCIM\_z12}} &= \frac{\frac{\mathrm{M12}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z12}} \cdot V_{\mathrm{cell\_z12}} \cdot \mathrm{GLCIM}_{\mathrm{Vmax}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}} \cdot \mathopen{}\left(\mathrm{glc}_{\mathrm{vas\_z12}} - \mathrm{glc}_{\mathrm{z12\_cell}}\right)}{1 + \frac{\mathrm{glc}_{\mathrm{vas\_z12}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}} + \frac{\mathrm{glc}_{\mathrm{z12\_cell}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}}} \\[1ex]
v_{\mathrm{O2IM\_z12}} &= V_{\mathrm{cell\_z12}} \cdot \mathrm{PS}_{\mathrm{O2}} \cdot f_{\mathrm{D\_o2}} \cdot \mathopen{}\left(K_{\mathrm{O2}} \cdot \mathrm{o2}_{\mathrm{vas\_z12}} - \mathrm{o2}_{\mathrm{z12\_cell}}\right) \\[1ex]
v_{\mathrm{LACEX\_z12}} &= \frac{\frac{\mathrm{M12}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z12}} \cdot V_{\mathrm{cell\_z12}} \cdot \mathrm{LACEX}_{\mathrm{Vmax}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}} \cdot \mathopen{}\left(\mathrm{lac}_{\mathrm{z12\_cell}} - \frac{\mathrm{lac}_{\mathrm{vas\_z12}} \cdot h_{\mathrm{vas\_z12}}}{\mathrm{LACEX}_{\mathrm{h\_cell}}}\right)}{1 + \frac{\mathrm{lac}_{\mathrm{z12\_cell}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}} + \frac{\mathrm{lac}_{\mathrm{vas\_z12}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}}} \\[1ex]
v_{\mathrm{GLGP\_z12}} &= \frac{\mathrm{M12}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z12}} \cdot V_{\mathrm{cell\_z12}} \cdot \mathrm{GLGP}_{\mathrm{Vmax}} \cdot \mathrm{glyc}_{\mathrm{z12\_cell}}}{\mathrm{GLGP}_{\mathrm{Km\_glyc}} + \mathrm{glyc}_{\mathrm{z12\_cell}}} \\[1ex]
v_{\mathrm{GLC2PYR\_z12}} &= \frac{\frac{\frac{\frac{\mathrm{M12}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z12}} \cdot V_{\mathrm{cell\_z12}} \cdot \mathrm{GLC2PYR}_{\mathrm{Vmax}} \cdot \mathrm{glc}_{\mathrm{z12\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_glc}} + \mathrm{glc}_{\mathrm{z12\_cell}}} \cdot \mathrm{adp}_{\mathrm{z12\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_adp}} + \mathrm{adp}_{\mathrm{z12\_cell}}} \cdot \mathrm{nad}_{\mathrm{z12\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z12\_cell}}} \cdot 1}{1 + \mathopen{}\left(\frac{\mathopen{}\left| \mathrm{atp}_{\mathrm{z12\_cell}} \right|}{\mathrm{GLC2PYR}_{\mathrm{Ki\_atp}}}\right)^{\mathrm{GLC2PYR}_{\mathrm{n\_atp}}}} \\[1ex]
v_{\mathrm{LDH\_z12}} &= \frac{\frac{\mathrm{M12}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z12}} \cdot V_{\mathrm{cell\_z12}} \cdot \mathrm{LDH}_{\mathrm{Vmax}}}{\mathrm{LDH}_{\mathrm{Km\_pyr}} \cdot \mathrm{LDH}_{\mathrm{Km\_nadh}}} \cdot \mathopen{}\left(\mathrm{pyr}_{\mathrm{z12\_cell}} \cdot \mathrm{nadh}_{\mathrm{z12\_cell}} - \frac{\mathrm{lac}_{\mathrm{z12\_cell}} \cdot \mathrm{nad}_{\mathrm{z12\_cell}}}{\mathrm{LDH}_{\mathrm{Keq}}}\right)}{\mathopen{}\left(1 + \frac{\mathrm{pyr}_{\mathrm{z12\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_pyr}}} + \frac{\mathrm{lac}_{\mathrm{z12\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_lac}}}\right) \cdot \mathopen{}\left(1 + \frac{\mathrm{nadh}_{\mathrm{z12\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_nadh}}} + \frac{\mathrm{nad}_{\mathrm{z12\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_nad}}}\right)} \\[1ex]
v_{\mathrm{ATPU\_z12}} &= \frac{\mathrm{M12}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z12}} \cdot V_{\mathrm{cell\_z12}} \cdot \mathrm{ATPU}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z12\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z12\_cell}}} \\[1ex]
v_{\mathrm{TCA\_z12}} &= \frac{\frac{\mathrm{M12}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z12}} \cdot V_{\mathrm{cell\_z12}} \cdot \mathrm{TCA}_{\mathrm{Vmax}} \cdot \mathrm{pyr}_{\mathrm{z12\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_pyr}} + \mathrm{pyr}_{\mathrm{z12\_cell}}} \cdot \mathrm{nad}_{\mathrm{z12\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z12\_cell}}} \cdot \mathopen{}\left(1 - \mathrm{WI}_{\mathrm{ox}} \cdot s_{\mathrm{wi}}\right) \\[1ex]
v_{\mathrm{OXPHOS\_z12}} &= \frac{\frac{\frac{\mathrm{M12}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z12}} \cdot V_{\mathrm{cell\_z12}} \cdot \mathrm{OXPHOS}_{\mathrm{Vmax}} \cdot \mathrm{nadh}_{\mathrm{z12\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_nadh}} + \mathrm{nadh}_{\mathrm{z12\_cell}}} \cdot \mathrm{o2}_{\mathrm{z12\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z12\_cell}}} \cdot \mathrm{adp}_{\mathrm{z12\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_adp}} + \mathrm{adp}_{\mathrm{z12\_cell}}} \cdot \mathopen{}\left(1 - \mathrm{WI}_{\mathrm{ox}} \cdot s_{\mathrm{wi}}\right) \\[1ex]
v_{\mathrm{ROSP\_z12}} &= \frac{\frac{\mathrm{M12}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z12}} \cdot V_{\mathrm{cell\_z12}} \cdot \mathrm{ROSP}_{\mathrm{Vmax}} \cdot \mathrm{nadh}_{\mathrm{z12\_cell}}}{\mathrm{ROSP}_{\mathrm{Km\_nadh}} + \mathrm{nadh}_{\mathrm{z12\_cell}}} \cdot \mathrm{o2}_{\mathrm{z12\_cell}}}{\mathrm{ROSP}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z12\_cell}}} \cdot s_{\mathrm{hyp\_z12}} \cdot s_{\mathrm{sig\_z12}} \\[1ex]
v_{\mathrm{ROSDETOX\_z12}} &= \frac{\mathrm{M12}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z12}} \cdot V_{\mathrm{cell\_z12}} \cdot \mathrm{ROSDETOX}_{\mathrm{k}} \cdot \mathrm{gsh}_{\mathrm{z12\_cell}} \cdot \mathrm{ros}_{\mathrm{z12\_cell}}}{\mathrm{ROSDETOX}_{\mathrm{Km\_ros}} + \mathrm{ros}_{\mathrm{z12\_cell}}} \\[1ex]
v_{\mathrm{GR\_z12}} &= \frac{\mathrm{M12}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z12}} \cdot V_{\mathrm{cell\_z12}} \cdot \mathrm{GR}_{\mathrm{k}} \cdot \mathrm{gssg}_{\mathrm{z12\_cell}} \cdot \mathrm{nadph}_{\mathrm{z12\_cell}}}{\mathrm{GR}_{\mathrm{Km\_nadph}} + \mathrm{nadph}_{\mathrm{z12\_cell}}} \\[1ex]
v_{\mathrm{PPP\_z12}} &= \frac{\frac{\mathrm{M12}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z12}} \cdot V_{\mathrm{cell\_z12}} \cdot \mathrm{PPP}_{\mathrm{Vmax}} \cdot \mathrm{glc}_{\mathrm{z12\_cell}}}{\mathrm{PPP}_{\mathrm{Km\_glc}} + \mathrm{glc}_{\mathrm{z12\_cell}}} \cdot \mathrm{nadp}_{\mathrm{z12\_cell}}}{\mathrm{PPP}_{\mathrm{Km\_nadp}} + \mathrm{nadp}_{\mathrm{z12\_cell}}} \\[1ex]
v_{\mathrm{ALTD\_z12}} &= v_{\mathrm{nec\_z12}} \cdot \mathrm{alt}_{\mathrm{z12\_cell}} \cdot V_{\mathrm{cell\_z12}} \\[1ex]
v_{\mathrm{ALTR\_z12}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{alt}_{\mathrm{z12\_dead}} \cdot V_{\mathrm{cell\_z12}} \\[1ex]
v_{\mathrm{ASTD\_z12}} &= v_{\mathrm{nec\_z12}} \cdot \mathrm{ast}_{\mathrm{z12\_cell}} \cdot V_{\mathrm{cell\_z12}} \\[1ex]
v_{\mathrm{ASTR\_z12}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{ast}_{\mathrm{z12\_dead}} \cdot V_{\mathrm{cell\_z12}} \\[1ex]
v_{\mathrm{LDHD\_z12}} &= v_{\mathrm{nec\_z12}} \cdot \mathrm{ldh}_{\mathrm{z12\_cell}} \cdot V_{\mathrm{cell\_z12}} \\[1ex]
v_{\mathrm{LDHR\_z12}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{ldh}_{\mathrm{z12\_dead}} \cdot V_{\mathrm{cell\_z12}} \\[1ex]
v_{\mathrm{KD\_z12}} &= v_{\mathrm{nec\_z12}} \cdot k_{\mathrm{z12\_cell}} \cdot V_{\mathrm{cell\_z12}} \\[1ex]
v_{\mathrm{KR\_z12}} &= \mathrm{KR}_{\mathrm{k}} \cdot k_{\mathrm{z12\_dead}} \cdot V_{\mathrm{cell\_z12}} \\[1ex]
v_{\mathrm{NTCP\_z12}} &= \frac{\mathrm{M12}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z12}} \cdot V_{\mathrm{cell\_z12}} \cdot \mathrm{NTCP}_{\mathrm{Vmax}} \cdot \mathrm{tca}_{\mathrm{vas\_z12}}}{\mathrm{NTCP}_{\mathrm{Km}} + \mathrm{tca}_{\mathrm{vas\_z12}}} \\[1ex]
v_{\mathrm{BSEP\_z12}} &= \frac{\frac{\mathrm{M12}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z12}} \cdot V_{\mathrm{cell\_z12}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z12\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z12\_cell}}} \cdot \mathrm{atp}_{\mathrm{z12\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z12\_cell}}} \\[1ex]
v_{\mathrm{REP\_z12}} &= \frac{f_{\mathrm{alive\_z12}} \cdot V_{\mathrm{cell\_z12}} \cdot \mathrm{M12}_{\mathrm{\_f\_T}} \cdot \mathrm{REP}_{\mathrm{Vmax}} \cdot \mathrm{rep}_{\mathrm{z12}} \cdot \mathrm{atp}_{\mathrm{z12\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z12\_cell}}} \\[1ex]
v_{\mathrm{SDH\_z12}} &= \frac{\mathrm{M12}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z12}} \cdot V_{\mathrm{cell\_z12}} \cdot \mathrm{SDH}_{\mathrm{k}} \cdot \mathrm{suc}_{\mathrm{z12\_cell}} \cdot \mathrm{o2}_{\mathrm{z12\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z12\_cell}}} \\[1ex]
v_{\mathrm{RET\_z12}} &= \frac{\mathrm{RET}_{\mathrm{f}} \cdot \mathrm{M12}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z12}} \cdot V_{\mathrm{cell\_z12}} \cdot \mathrm{SDH}_{\mathrm{k}} \cdot \mathrm{suc}_{\mathrm{z12\_cell}} \cdot \mathrm{o2}_{\mathrm{z12\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z12\_cell}}} \\[1ex]
v_{\mathrm{FAO\_z12}} &= \frac{\frac{\mathrm{M12}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z12}} \cdot V_{\mathrm{cell\_z12}} \cdot \mathrm{FAO}_{\mathrm{Vmax}} \cdot \mathrm{fa}_{\mathrm{z12\_cell}}}{\mathrm{FAO}_{\mathrm{Km\_fa}} + \mathrm{fa}_{\mathrm{z12\_cell}}} \cdot \mathrm{nad}_{\mathrm{z12\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z12\_cell}}} \\[1ex]
v_{\mathrm{DAMPR\_z12}} &= \mathrm{M12}_{\mathrm{\_f\_T}} \cdot V_{\mathrm{cell\_z12}} \cdot \mathrm{HMGB1X}_{\mathrm{k}} \cdot \mathrm{hmgb1c}_{\mathrm{z12\_cell}} \\[1ex]
v_{\mathrm{DAMPD\_z12}} &= v_{\mathrm{nec\_z12}} \cdot f_{\mathrm{alive\_z12}} \cdot \mathrm{DAMP}_{\mathrm{content}} \cdot V_{\mathrm{cell\_z12}} \\[1ex]
v_{\mathrm{HMGB1R\_z12}} &= \mathrm{M12}_{\mathrm{\_f\_T}} \cdot V_{\mathrm{cell\_z12}} \cdot \mathrm{HMGB1R}_{\mathrm{k}} \cdot \mathrm{hmgb1}_{\mathrm{z12\_cell}} \cdot \mathopen{}\left(1 - \mathopen{}\left(1 - s_{\mathrm{hyp\_z12}}\right) \cdot \mathopen{}\left(1 - \frac{\mathrm{ros}_{\mathrm{z12\_cell}}}{\mathrm{HMGB1R}_{\mathrm{Km\_ros}} + \mathrm{ros}_{\mathrm{z12\_cell}}}\right)\right) \\[1ex]
v_{\mathrm{HMGB1D\_z12}} &= v_{\mathrm{nec\_z12}} \cdot \mathrm{hmgb1}_{\mathrm{z12\_cell}} \cdot V_{\mathrm{cell\_z12}} \\[1ex]
v_{\mathrm{HMGB1CD\_z12}} &= v_{\mathrm{nec\_z12}} \cdot \mathrm{hmgb1c}_{\mathrm{z12\_cell}} \cdot V_{\mathrm{cell\_z12}} \\[1ex]
v_{\mathrm{BUF\_z13}} &= V_{\mathrm{vas\_z13}} \cdot k_{\mathrm{co2}} \cdot \mathopen{}\left(\frac{h_{\mathrm{vas\_z13}} \cdot \mathrm{hco3}_{\mathrm{vas\_z13}}}{\mathrm{Ka}_{\mathrm{hco3}}} - \mathrm{co2}_{\mathrm{vas\_z13}}\right) \\[1ex]
v_{\mathrm{GLCIM\_z13}} &= \frac{\frac{\mathrm{M13}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z13}} \cdot V_{\mathrm{cell\_z13}} \cdot \mathrm{GLCIM}_{\mathrm{Vmax}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}} \cdot \mathopen{}\left(\mathrm{glc}_{\mathrm{vas\_z13}} - \mathrm{glc}_{\mathrm{z13\_cell}}\right)}{1 + \frac{\mathrm{glc}_{\mathrm{vas\_z13}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}} + \frac{\mathrm{glc}_{\mathrm{z13\_cell}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}}} \\[1ex]
v_{\mathrm{O2IM\_z13}} &= V_{\mathrm{cell\_z13}} \cdot \mathrm{PS}_{\mathrm{O2}} \cdot f_{\mathrm{D\_o2}} \cdot \mathopen{}\left(K_{\mathrm{O2}} \cdot \mathrm{o2}_{\mathrm{vas\_z13}} - \mathrm{o2}_{\mathrm{z13\_cell}}\right) \\[1ex]
v_{\mathrm{LACEX\_z13}} &= \frac{\frac{\mathrm{M13}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z13}} \cdot V_{\mathrm{cell\_z13}} \cdot \mathrm{LACEX}_{\mathrm{Vmax}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}} \cdot \mathopen{}\left(\mathrm{lac}_{\mathrm{z13\_cell}} - \frac{\mathrm{lac}_{\mathrm{vas\_z13}} \cdot h_{\mathrm{vas\_z13}}}{\mathrm{LACEX}_{\mathrm{h\_cell}}}\right)}{1 + \frac{\mathrm{lac}_{\mathrm{z13\_cell}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}} + \frac{\mathrm{lac}_{\mathrm{vas\_z13}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}}} \\[1ex]
v_{\mathrm{GLGP\_z13}} &= \frac{\mathrm{M13}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z13}} \cdot V_{\mathrm{cell\_z13}} \cdot \mathrm{GLGP}_{\mathrm{Vmax}} \cdot \mathrm{glyc}_{\mathrm{z13\_cell}}}{\mathrm{GLGP}_{\mathrm{Km\_glyc}} + \mathrm{glyc}_{\mathrm{z13\_cell}}} \\[1ex]
v_{\mathrm{GLC2PYR\_z13}} &= \frac{\frac{\frac{\frac{\mathrm{M13}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z13}} \cdot V_{\mathrm{cell\_z13}} \cdot \mathrm{GLC2PYR}_{\mathrm{Vmax}} \cdot \mathrm{glc}_{\mathrm{z13\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_glc}} + \mathrm{glc}_{\mathrm{z13\_cell}}} \cdot \mathrm{adp}_{\mathrm{z13\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_adp}} + \mathrm{adp}_{\mathrm{z13\_cell}}} \cdot \mathrm{nad}_{\mathrm{z13\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z13\_cell}}} \cdot 1}{1 + \mathopen{}\left(\frac{\mathopen{}\left| \mathrm{atp}_{\mathrm{z13\_cell}} \right|}{\mathrm{GLC2PYR}_{\mathrm{Ki\_atp}}}\right)^{\mathrm{GLC2PYR}_{\mathrm{n\_atp}}}} \\[1ex]
v_{\mathrm{LDH\_z13}} &= \frac{\frac{\mathrm{M13}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z13}} \cdot V_{\mathrm{cell\_z13}} \cdot \mathrm{LDH}_{\mathrm{Vmax}}}{\mathrm{LDH}_{\mathrm{Km\_pyr}} \cdot \mathrm{LDH}_{\mathrm{Km\_nadh}}} \cdot \mathopen{}\left(\mathrm{pyr}_{\mathrm{z13\_cell}} \cdot \mathrm{nadh}_{\mathrm{z13\_cell}} - \frac{\mathrm{lac}_{\mathrm{z13\_cell}} \cdot \mathrm{nad}_{\mathrm{z13\_cell}}}{\mathrm{LDH}_{\mathrm{Keq}}}\right)}{\mathopen{}\left(1 + \frac{\mathrm{pyr}_{\mathrm{z13\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_pyr}}} + \frac{\mathrm{lac}_{\mathrm{z13\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_lac}}}\right) \cdot \mathopen{}\left(1 + \frac{\mathrm{nadh}_{\mathrm{z13\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_nadh}}} + \frac{\mathrm{nad}_{\mathrm{z13\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_nad}}}\right)} \\[1ex]
v_{\mathrm{ATPU\_z13}} &= \frac{\mathrm{M13}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z13}} \cdot V_{\mathrm{cell\_z13}} \cdot \mathrm{ATPU}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z13\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z13\_cell}}} \\[1ex]
v_{\mathrm{TCA\_z13}} &= \frac{\frac{\mathrm{M13}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z13}} \cdot V_{\mathrm{cell\_z13}} \cdot \mathrm{TCA}_{\mathrm{Vmax}} \cdot \mathrm{pyr}_{\mathrm{z13\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_pyr}} + \mathrm{pyr}_{\mathrm{z13\_cell}}} \cdot \mathrm{nad}_{\mathrm{z13\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z13\_cell}}} \cdot \mathopen{}\left(1 - \mathrm{WI}_{\mathrm{ox}} \cdot s_{\mathrm{wi}}\right) \\[1ex]
v_{\mathrm{OXPHOS\_z13}} &= \frac{\frac{\frac{\mathrm{M13}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z13}} \cdot V_{\mathrm{cell\_z13}} \cdot \mathrm{OXPHOS}_{\mathrm{Vmax}} \cdot \mathrm{nadh}_{\mathrm{z13\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_nadh}} + \mathrm{nadh}_{\mathrm{z13\_cell}}} \cdot \mathrm{o2}_{\mathrm{z13\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z13\_cell}}} \cdot \mathrm{adp}_{\mathrm{z13\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_adp}} + \mathrm{adp}_{\mathrm{z13\_cell}}} \cdot \mathopen{}\left(1 - \mathrm{WI}_{\mathrm{ox}} \cdot s_{\mathrm{wi}}\right) \\[1ex]
v_{\mathrm{ROSP\_z13}} &= \frac{\frac{\mathrm{M13}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z13}} \cdot V_{\mathrm{cell\_z13}} \cdot \mathrm{ROSP}_{\mathrm{Vmax}} \cdot \mathrm{nadh}_{\mathrm{z13\_cell}}}{\mathrm{ROSP}_{\mathrm{Km\_nadh}} + \mathrm{nadh}_{\mathrm{z13\_cell}}} \cdot \mathrm{o2}_{\mathrm{z13\_cell}}}{\mathrm{ROSP}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z13\_cell}}} \cdot s_{\mathrm{hyp\_z13}} \cdot s_{\mathrm{sig\_z13}} \\[1ex]
v_{\mathrm{ROSDETOX\_z13}} &= \frac{\mathrm{M13}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z13}} \cdot V_{\mathrm{cell\_z13}} \cdot \mathrm{ROSDETOX}_{\mathrm{k}} \cdot \mathrm{gsh}_{\mathrm{z13\_cell}} \cdot \mathrm{ros}_{\mathrm{z13\_cell}}}{\mathrm{ROSDETOX}_{\mathrm{Km\_ros}} + \mathrm{ros}_{\mathrm{z13\_cell}}} \\[1ex]
v_{\mathrm{GR\_z13}} &= \frac{\mathrm{M13}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z13}} \cdot V_{\mathrm{cell\_z13}} \cdot \mathrm{GR}_{\mathrm{k}} \cdot \mathrm{gssg}_{\mathrm{z13\_cell}} \cdot \mathrm{nadph}_{\mathrm{z13\_cell}}}{\mathrm{GR}_{\mathrm{Km\_nadph}} + \mathrm{nadph}_{\mathrm{z13\_cell}}} \\[1ex]
v_{\mathrm{PPP\_z13}} &= \frac{\frac{\mathrm{M13}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z13}} \cdot V_{\mathrm{cell\_z13}} \cdot \mathrm{PPP}_{\mathrm{Vmax}} \cdot \mathrm{glc}_{\mathrm{z13\_cell}}}{\mathrm{PPP}_{\mathrm{Km\_glc}} + \mathrm{glc}_{\mathrm{z13\_cell}}} \cdot \mathrm{nadp}_{\mathrm{z13\_cell}}}{\mathrm{PPP}_{\mathrm{Km\_nadp}} + \mathrm{nadp}_{\mathrm{z13\_cell}}} \\[1ex]
v_{\mathrm{ALTD\_z13}} &= v_{\mathrm{nec\_z13}} \cdot \mathrm{alt}_{\mathrm{z13\_cell}} \cdot V_{\mathrm{cell\_z13}} \\[1ex]
v_{\mathrm{ALTR\_z13}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{alt}_{\mathrm{z13\_dead}} \cdot V_{\mathrm{cell\_z13}} \\[1ex]
v_{\mathrm{ASTD\_z13}} &= v_{\mathrm{nec\_z13}} \cdot \mathrm{ast}_{\mathrm{z13\_cell}} \cdot V_{\mathrm{cell\_z13}} \\[1ex]
v_{\mathrm{ASTR\_z13}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{ast}_{\mathrm{z13\_dead}} \cdot V_{\mathrm{cell\_z13}} \\[1ex]
v_{\mathrm{LDHD\_z13}} &= v_{\mathrm{nec\_z13}} \cdot \mathrm{ldh}_{\mathrm{z13\_cell}} \cdot V_{\mathrm{cell\_z13}} \\[1ex]
v_{\mathrm{LDHR\_z13}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{ldh}_{\mathrm{z13\_dead}} \cdot V_{\mathrm{cell\_z13}} \\[1ex]
v_{\mathrm{KD\_z13}} &= v_{\mathrm{nec\_z13}} \cdot k_{\mathrm{z13\_cell}} \cdot V_{\mathrm{cell\_z13}} \\[1ex]
v_{\mathrm{KR\_z13}} &= \mathrm{KR}_{\mathrm{k}} \cdot k_{\mathrm{z13\_dead}} \cdot V_{\mathrm{cell\_z13}} \\[1ex]
v_{\mathrm{NTCP\_z13}} &= \frac{\mathrm{M13}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z13}} \cdot V_{\mathrm{cell\_z13}} \cdot \mathrm{NTCP}_{\mathrm{Vmax}} \cdot \mathrm{tca}_{\mathrm{vas\_z13}}}{\mathrm{NTCP}_{\mathrm{Km}} + \mathrm{tca}_{\mathrm{vas\_z13}}} \\[1ex]
v_{\mathrm{BSEP\_z13}} &= \frac{\frac{\mathrm{M13}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z13}} \cdot V_{\mathrm{cell\_z13}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z13\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z13\_cell}}} \cdot \mathrm{atp}_{\mathrm{z13\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z13\_cell}}} \\[1ex]
v_{\mathrm{REP\_z13}} &= \frac{f_{\mathrm{alive\_z13}} \cdot V_{\mathrm{cell\_z13}} \cdot \mathrm{M13}_{\mathrm{\_f\_T}} \cdot \mathrm{REP}_{\mathrm{Vmax}} \cdot \mathrm{rep}_{\mathrm{z13}} \cdot \mathrm{atp}_{\mathrm{z13\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z13\_cell}}} \\[1ex]
v_{\mathrm{SDH\_z13}} &= \frac{\mathrm{M13}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z13}} \cdot V_{\mathrm{cell\_z13}} \cdot \mathrm{SDH}_{\mathrm{k}} \cdot \mathrm{suc}_{\mathrm{z13\_cell}} \cdot \mathrm{o2}_{\mathrm{z13\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z13\_cell}}} \\[1ex]
v_{\mathrm{RET\_z13}} &= \frac{\mathrm{RET}_{\mathrm{f}} \cdot \mathrm{M13}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z13}} \cdot V_{\mathrm{cell\_z13}} \cdot \mathrm{SDH}_{\mathrm{k}} \cdot \mathrm{suc}_{\mathrm{z13\_cell}} \cdot \mathrm{o2}_{\mathrm{z13\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z13\_cell}}} \\[1ex]
v_{\mathrm{FAO\_z13}} &= \frac{\frac{\mathrm{M13}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z13}} \cdot V_{\mathrm{cell\_z13}} \cdot \mathrm{FAO}_{\mathrm{Vmax}} \cdot \mathrm{fa}_{\mathrm{z13\_cell}}}{\mathrm{FAO}_{\mathrm{Km\_fa}} + \mathrm{fa}_{\mathrm{z13\_cell}}} \cdot \mathrm{nad}_{\mathrm{z13\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z13\_cell}}} \\[1ex]
v_{\mathrm{DAMPR\_z13}} &= \mathrm{M13}_{\mathrm{\_f\_T}} \cdot V_{\mathrm{cell\_z13}} \cdot \mathrm{HMGB1X}_{\mathrm{k}} \cdot \mathrm{hmgb1c}_{\mathrm{z13\_cell}} \\[1ex]
v_{\mathrm{DAMPD\_z13}} &= v_{\mathrm{nec\_z13}} \cdot f_{\mathrm{alive\_z13}} \cdot \mathrm{DAMP}_{\mathrm{content}} \cdot V_{\mathrm{cell\_z13}} \\[1ex]
v_{\mathrm{HMGB1R\_z13}} &= \mathrm{M13}_{\mathrm{\_f\_T}} \cdot V_{\mathrm{cell\_z13}} \cdot \mathrm{HMGB1R}_{\mathrm{k}} \cdot \mathrm{hmgb1}_{\mathrm{z13\_cell}} \cdot \mathopen{}\left(1 - \mathopen{}\left(1 - s_{\mathrm{hyp\_z13}}\right) \cdot \mathopen{}\left(1 - \frac{\mathrm{ros}_{\mathrm{z13\_cell}}}{\mathrm{HMGB1R}_{\mathrm{Km\_ros}} + \mathrm{ros}_{\mathrm{z13\_cell}}}\right)\right) \\[1ex]
v_{\mathrm{HMGB1D\_z13}} &= v_{\mathrm{nec\_z13}} \cdot \mathrm{hmgb1}_{\mathrm{z13\_cell}} \cdot V_{\mathrm{cell\_z13}} \\[1ex]
v_{\mathrm{HMGB1CD\_z13}} &= v_{\mathrm{nec\_z13}} \cdot \mathrm{hmgb1c}_{\mathrm{z13\_cell}} \cdot V_{\mathrm{cell\_z13}} \\[1ex]
v_{\mathrm{BUF\_z14}} &= V_{\mathrm{vas\_z14}} \cdot k_{\mathrm{co2}} \cdot \mathopen{}\left(\frac{h_{\mathrm{vas\_z14}} \cdot \mathrm{hco3}_{\mathrm{vas\_z14}}}{\mathrm{Ka}_{\mathrm{hco3}}} - \mathrm{co2}_{\mathrm{vas\_z14}}\right) \\[1ex]
v_{\mathrm{GLCIM\_z14}} &= \frac{\frac{\mathrm{M14}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z14}} \cdot V_{\mathrm{cell\_z14}} \cdot \mathrm{GLCIM}_{\mathrm{Vmax}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}} \cdot \mathopen{}\left(\mathrm{glc}_{\mathrm{vas\_z14}} - \mathrm{glc}_{\mathrm{z14\_cell}}\right)}{1 + \frac{\mathrm{glc}_{\mathrm{vas\_z14}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}} + \frac{\mathrm{glc}_{\mathrm{z14\_cell}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}}} \\[1ex]
v_{\mathrm{O2IM\_z14}} &= V_{\mathrm{cell\_z14}} \cdot \mathrm{PS}_{\mathrm{O2}} \cdot f_{\mathrm{D\_o2}} \cdot \mathopen{}\left(K_{\mathrm{O2}} \cdot \mathrm{o2}_{\mathrm{vas\_z14}} - \mathrm{o2}_{\mathrm{z14\_cell}}\right) \\[1ex]
v_{\mathrm{LACEX\_z14}} &= \frac{\frac{\mathrm{M14}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z14}} \cdot V_{\mathrm{cell\_z14}} \cdot \mathrm{LACEX}_{\mathrm{Vmax}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}} \cdot \mathopen{}\left(\mathrm{lac}_{\mathrm{z14\_cell}} - \frac{\mathrm{lac}_{\mathrm{vas\_z14}} \cdot h_{\mathrm{vas\_z14}}}{\mathrm{LACEX}_{\mathrm{h\_cell}}}\right)}{1 + \frac{\mathrm{lac}_{\mathrm{z14\_cell}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}} + \frac{\mathrm{lac}_{\mathrm{vas\_z14}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}}} \\[1ex]
v_{\mathrm{GLGP\_z14}} &= \frac{\mathrm{M14}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z14}} \cdot V_{\mathrm{cell\_z14}} \cdot \mathrm{GLGP}_{\mathrm{Vmax}} \cdot \mathrm{glyc}_{\mathrm{z14\_cell}}}{\mathrm{GLGP}_{\mathrm{Km\_glyc}} + \mathrm{glyc}_{\mathrm{z14\_cell}}} \\[1ex]
v_{\mathrm{GLC2PYR\_z14}} &= \frac{\frac{\frac{\frac{\mathrm{M14}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z14}} \cdot V_{\mathrm{cell\_z14}} \cdot \mathrm{GLC2PYR}_{\mathrm{Vmax}} \cdot \mathrm{glc}_{\mathrm{z14\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_glc}} + \mathrm{glc}_{\mathrm{z14\_cell}}} \cdot \mathrm{adp}_{\mathrm{z14\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_adp}} + \mathrm{adp}_{\mathrm{z14\_cell}}} \cdot \mathrm{nad}_{\mathrm{z14\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z14\_cell}}} \cdot 1}{1 + \mathopen{}\left(\frac{\mathopen{}\left| \mathrm{atp}_{\mathrm{z14\_cell}} \right|}{\mathrm{GLC2PYR}_{\mathrm{Ki\_atp}}}\right)^{\mathrm{GLC2PYR}_{\mathrm{n\_atp}}}} \\[1ex]
v_{\mathrm{LDH\_z14}} &= \frac{\frac{\mathrm{M14}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z14}} \cdot V_{\mathrm{cell\_z14}} \cdot \mathrm{LDH}_{\mathrm{Vmax}}}{\mathrm{LDH}_{\mathrm{Km\_pyr}} \cdot \mathrm{LDH}_{\mathrm{Km\_nadh}}} \cdot \mathopen{}\left(\mathrm{pyr}_{\mathrm{z14\_cell}} \cdot \mathrm{nadh}_{\mathrm{z14\_cell}} - \frac{\mathrm{lac}_{\mathrm{z14\_cell}} \cdot \mathrm{nad}_{\mathrm{z14\_cell}}}{\mathrm{LDH}_{\mathrm{Keq}}}\right)}{\mathopen{}\left(1 + \frac{\mathrm{pyr}_{\mathrm{z14\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_pyr}}} + \frac{\mathrm{lac}_{\mathrm{z14\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_lac}}}\right) \cdot \mathopen{}\left(1 + \frac{\mathrm{nadh}_{\mathrm{z14\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_nadh}}} + \frac{\mathrm{nad}_{\mathrm{z14\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_nad}}}\right)} \\[1ex]
v_{\mathrm{ATPU\_z14}} &= \frac{\mathrm{M14}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z14}} \cdot V_{\mathrm{cell\_z14}} \cdot \mathrm{ATPU}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z14\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z14\_cell}}} \\[1ex]
v_{\mathrm{TCA\_z14}} &= \frac{\frac{\mathrm{M14}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z14}} \cdot V_{\mathrm{cell\_z14}} \cdot \mathrm{TCA}_{\mathrm{Vmax}} \cdot \mathrm{pyr}_{\mathrm{z14\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_pyr}} + \mathrm{pyr}_{\mathrm{z14\_cell}}} \cdot \mathrm{nad}_{\mathrm{z14\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z14\_cell}}} \cdot \mathopen{}\left(1 - \mathrm{WI}_{\mathrm{ox}} \cdot s_{\mathrm{wi}}\right) \\[1ex]
v_{\mathrm{OXPHOS\_z14}} &= \frac{\frac{\frac{\mathrm{M14}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z14}} \cdot V_{\mathrm{cell\_z14}} \cdot \mathrm{OXPHOS}_{\mathrm{Vmax}} \cdot \mathrm{nadh}_{\mathrm{z14\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_nadh}} + \mathrm{nadh}_{\mathrm{z14\_cell}}} \cdot \mathrm{o2}_{\mathrm{z14\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z14\_cell}}} \cdot \mathrm{adp}_{\mathrm{z14\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_adp}} + \mathrm{adp}_{\mathrm{z14\_cell}}} \cdot \mathopen{}\left(1 - \mathrm{WI}_{\mathrm{ox}} \cdot s_{\mathrm{wi}}\right) \\[1ex]
v_{\mathrm{ROSP\_z14}} &= \frac{\frac{\mathrm{M14}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z14}} \cdot V_{\mathrm{cell\_z14}} \cdot \mathrm{ROSP}_{\mathrm{Vmax}} \cdot \mathrm{nadh}_{\mathrm{z14\_cell}}}{\mathrm{ROSP}_{\mathrm{Km\_nadh}} + \mathrm{nadh}_{\mathrm{z14\_cell}}} \cdot \mathrm{o2}_{\mathrm{z14\_cell}}}{\mathrm{ROSP}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z14\_cell}}} \cdot s_{\mathrm{hyp\_z14}} \cdot s_{\mathrm{sig\_z14}} \\[1ex]
v_{\mathrm{ROSDETOX\_z14}} &= \frac{\mathrm{M14}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z14}} \cdot V_{\mathrm{cell\_z14}} \cdot \mathrm{ROSDETOX}_{\mathrm{k}} \cdot \mathrm{gsh}_{\mathrm{z14\_cell}} \cdot \mathrm{ros}_{\mathrm{z14\_cell}}}{\mathrm{ROSDETOX}_{\mathrm{Km\_ros}} + \mathrm{ros}_{\mathrm{z14\_cell}}} \\[1ex]
v_{\mathrm{GR\_z14}} &= \frac{\mathrm{M14}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z14}} \cdot V_{\mathrm{cell\_z14}} \cdot \mathrm{GR}_{\mathrm{k}} \cdot \mathrm{gssg}_{\mathrm{z14\_cell}} \cdot \mathrm{nadph}_{\mathrm{z14\_cell}}}{\mathrm{GR}_{\mathrm{Km\_nadph}} + \mathrm{nadph}_{\mathrm{z14\_cell}}} \\[1ex]
v_{\mathrm{PPP\_z14}} &= \frac{\frac{\mathrm{M14}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z14}} \cdot V_{\mathrm{cell\_z14}} \cdot \mathrm{PPP}_{\mathrm{Vmax}} \cdot \mathrm{glc}_{\mathrm{z14\_cell}}}{\mathrm{PPP}_{\mathrm{Km\_glc}} + \mathrm{glc}_{\mathrm{z14\_cell}}} \cdot \mathrm{nadp}_{\mathrm{z14\_cell}}}{\mathrm{PPP}_{\mathrm{Km\_nadp}} + \mathrm{nadp}_{\mathrm{z14\_cell}}} \\[1ex]
v_{\mathrm{ALTD\_z14}} &= v_{\mathrm{nec\_z14}} \cdot \mathrm{alt}_{\mathrm{z14\_cell}} \cdot V_{\mathrm{cell\_z14}} \\[1ex]
v_{\mathrm{ALTR\_z14}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{alt}_{\mathrm{z14\_dead}} \cdot V_{\mathrm{cell\_z14}} \\[1ex]
v_{\mathrm{ASTD\_z14}} &= v_{\mathrm{nec\_z14}} \cdot \mathrm{ast}_{\mathrm{z14\_cell}} \cdot V_{\mathrm{cell\_z14}} \\[1ex]
v_{\mathrm{ASTR\_z14}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{ast}_{\mathrm{z14\_dead}} \cdot V_{\mathrm{cell\_z14}} \\[1ex]
v_{\mathrm{LDHD\_z14}} &= v_{\mathrm{nec\_z14}} \cdot \mathrm{ldh}_{\mathrm{z14\_cell}} \cdot V_{\mathrm{cell\_z14}} \\[1ex]
v_{\mathrm{LDHR\_z14}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{ldh}_{\mathrm{z14\_dead}} \cdot V_{\mathrm{cell\_z14}} \\[1ex]
v_{\mathrm{KD\_z14}} &= v_{\mathrm{nec\_z14}} \cdot k_{\mathrm{z14\_cell}} \cdot V_{\mathrm{cell\_z14}} \\[1ex]
v_{\mathrm{KR\_z14}} &= \mathrm{KR}_{\mathrm{k}} \cdot k_{\mathrm{z14\_dead}} \cdot V_{\mathrm{cell\_z14}} \\[1ex]
v_{\mathrm{NTCP\_z14}} &= \frac{\mathrm{M14}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z14}} \cdot V_{\mathrm{cell\_z14}} \cdot \mathrm{NTCP}_{\mathrm{Vmax}} \cdot \mathrm{tca}_{\mathrm{vas\_z14}}}{\mathrm{NTCP}_{\mathrm{Km}} + \mathrm{tca}_{\mathrm{vas\_z14}}} \\[1ex]
v_{\mathrm{BSEP\_z14}} &= \frac{\frac{\mathrm{M14}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z14}} \cdot V_{\mathrm{cell\_z14}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z14\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z14\_cell}}} \cdot \mathrm{atp}_{\mathrm{z14\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z14\_cell}}} \\[1ex]
v_{\mathrm{REP\_z14}} &= \frac{f_{\mathrm{alive\_z14}} \cdot V_{\mathrm{cell\_z14}} \cdot \mathrm{M14}_{\mathrm{\_f\_T}} \cdot \mathrm{REP}_{\mathrm{Vmax}} \cdot \mathrm{rep}_{\mathrm{z14}} \cdot \mathrm{atp}_{\mathrm{z14\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z14\_cell}}} \\[1ex]
v_{\mathrm{SDH\_z14}} &= \frac{\mathrm{M14}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z14}} \cdot V_{\mathrm{cell\_z14}} \cdot \mathrm{SDH}_{\mathrm{k}} \cdot \mathrm{suc}_{\mathrm{z14\_cell}} \cdot \mathrm{o2}_{\mathrm{z14\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z14\_cell}}} \\[1ex]
v_{\mathrm{RET\_z14}} &= \frac{\mathrm{RET}_{\mathrm{f}} \cdot \mathrm{M14}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z14}} \cdot V_{\mathrm{cell\_z14}} \cdot \mathrm{SDH}_{\mathrm{k}} \cdot \mathrm{suc}_{\mathrm{z14\_cell}} \cdot \mathrm{o2}_{\mathrm{z14\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z14\_cell}}} \\[1ex]
v_{\mathrm{FAO\_z14}} &= \frac{\frac{\mathrm{M14}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z14}} \cdot V_{\mathrm{cell\_z14}} \cdot \mathrm{FAO}_{\mathrm{Vmax}} \cdot \mathrm{fa}_{\mathrm{z14\_cell}}}{\mathrm{FAO}_{\mathrm{Km\_fa}} + \mathrm{fa}_{\mathrm{z14\_cell}}} \cdot \mathrm{nad}_{\mathrm{z14\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z14\_cell}}} \\[1ex]
v_{\mathrm{DAMPR\_z14}} &= \mathrm{M14}_{\mathrm{\_f\_T}} \cdot V_{\mathrm{cell\_z14}} \cdot \mathrm{HMGB1X}_{\mathrm{k}} \cdot \mathrm{hmgb1c}_{\mathrm{z14\_cell}} \\[1ex]
v_{\mathrm{DAMPD\_z14}} &= v_{\mathrm{nec\_z14}} \cdot f_{\mathrm{alive\_z14}} \cdot \mathrm{DAMP}_{\mathrm{content}} \cdot V_{\mathrm{cell\_z14}} \\[1ex]
v_{\mathrm{HMGB1R\_z14}} &= \mathrm{M14}_{\mathrm{\_f\_T}} \cdot V_{\mathrm{cell\_z14}} \cdot \mathrm{HMGB1R}_{\mathrm{k}} \cdot \mathrm{hmgb1}_{\mathrm{z14\_cell}} \cdot \mathopen{}\left(1 - \mathopen{}\left(1 - s_{\mathrm{hyp\_z14}}\right) \cdot \mathopen{}\left(1 - \frac{\mathrm{ros}_{\mathrm{z14\_cell}}}{\mathrm{HMGB1R}_{\mathrm{Km\_ros}} + \mathrm{ros}_{\mathrm{z14\_cell}}}\right)\right) \\[1ex]
v_{\mathrm{HMGB1D\_z14}} &= v_{\mathrm{nec\_z14}} \cdot \mathrm{hmgb1}_{\mathrm{z14\_cell}} \cdot V_{\mathrm{cell\_z14}} \\[1ex]
v_{\mathrm{HMGB1CD\_z14}} &= v_{\mathrm{nec\_z14}} \cdot \mathrm{hmgb1c}_{\mathrm{z14\_cell}} \cdot V_{\mathrm{cell\_z14}} \\[1ex]
v_{\mathrm{BUF\_z15}} &= V_{\mathrm{vas\_z15}} \cdot k_{\mathrm{co2}} \cdot \mathopen{}\left(\frac{h_{\mathrm{vas\_z15}} \cdot \mathrm{hco3}_{\mathrm{vas\_z15}}}{\mathrm{Ka}_{\mathrm{hco3}}} - \mathrm{co2}_{\mathrm{vas\_z15}}\right) \\[1ex]
v_{\mathrm{GLCIM\_z15}} &= \frac{\frac{\mathrm{M15}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z15}} \cdot V_{\mathrm{cell\_z15}} \cdot \mathrm{GLCIM}_{\mathrm{Vmax}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}} \cdot \mathopen{}\left(\mathrm{glc}_{\mathrm{vas\_z15}} - \mathrm{glc}_{\mathrm{z15\_cell}}\right)}{1 + \frac{\mathrm{glc}_{\mathrm{vas\_z15}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}} + \frac{\mathrm{glc}_{\mathrm{z15\_cell}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}}} \\[1ex]
v_{\mathrm{O2IM\_z15}} &= V_{\mathrm{cell\_z15}} \cdot \mathrm{PS}_{\mathrm{O2}} \cdot f_{\mathrm{D\_o2}} \cdot \mathopen{}\left(K_{\mathrm{O2}} \cdot \mathrm{o2}_{\mathrm{vas\_z15}} - \mathrm{o2}_{\mathrm{z15\_cell}}\right) \\[1ex]
v_{\mathrm{LACEX\_z15}} &= \frac{\frac{\mathrm{M15}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z15}} \cdot V_{\mathrm{cell\_z15}} \cdot \mathrm{LACEX}_{\mathrm{Vmax}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}} \cdot \mathopen{}\left(\mathrm{lac}_{\mathrm{z15\_cell}} - \frac{\mathrm{lac}_{\mathrm{vas\_z15}} \cdot h_{\mathrm{vas\_z15}}}{\mathrm{LACEX}_{\mathrm{h\_cell}}}\right)}{1 + \frac{\mathrm{lac}_{\mathrm{z15\_cell}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}} + \frac{\mathrm{lac}_{\mathrm{vas\_z15}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}}} \\[1ex]
v_{\mathrm{GLGP\_z15}} &= \frac{\mathrm{M15}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z15}} \cdot V_{\mathrm{cell\_z15}} \cdot \mathrm{GLGP}_{\mathrm{Vmax}} \cdot \mathrm{glyc}_{\mathrm{z15\_cell}}}{\mathrm{GLGP}_{\mathrm{Km\_glyc}} + \mathrm{glyc}_{\mathrm{z15\_cell}}} \\[1ex]
v_{\mathrm{GLC2PYR\_z15}} &= \frac{\frac{\frac{\frac{\mathrm{M15}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z15}} \cdot V_{\mathrm{cell\_z15}} \cdot \mathrm{GLC2PYR}_{\mathrm{Vmax}} \cdot \mathrm{glc}_{\mathrm{z15\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_glc}} + \mathrm{glc}_{\mathrm{z15\_cell}}} \cdot \mathrm{adp}_{\mathrm{z15\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_adp}} + \mathrm{adp}_{\mathrm{z15\_cell}}} \cdot \mathrm{nad}_{\mathrm{z15\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z15\_cell}}} \cdot 1}{1 + \mathopen{}\left(\frac{\mathopen{}\left| \mathrm{atp}_{\mathrm{z15\_cell}} \right|}{\mathrm{GLC2PYR}_{\mathrm{Ki\_atp}}}\right)^{\mathrm{GLC2PYR}_{\mathrm{n\_atp}}}} \\[1ex]
v_{\mathrm{LDH\_z15}} &= \frac{\frac{\mathrm{M15}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z15}} \cdot V_{\mathrm{cell\_z15}} \cdot \mathrm{LDH}_{\mathrm{Vmax}}}{\mathrm{LDH}_{\mathrm{Km\_pyr}} \cdot \mathrm{LDH}_{\mathrm{Km\_nadh}}} \cdot \mathopen{}\left(\mathrm{pyr}_{\mathrm{z15\_cell}} \cdot \mathrm{nadh}_{\mathrm{z15\_cell}} - \frac{\mathrm{lac}_{\mathrm{z15\_cell}} \cdot \mathrm{nad}_{\mathrm{z15\_cell}}}{\mathrm{LDH}_{\mathrm{Keq}}}\right)}{\mathopen{}\left(1 + \frac{\mathrm{pyr}_{\mathrm{z15\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_pyr}}} + \frac{\mathrm{lac}_{\mathrm{z15\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_lac}}}\right) \cdot \mathopen{}\left(1 + \frac{\mathrm{nadh}_{\mathrm{z15\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_nadh}}} + \frac{\mathrm{nad}_{\mathrm{z15\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_nad}}}\right)} \\[1ex]
v_{\mathrm{ATPU\_z15}} &= \frac{\mathrm{M15}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z15}} \cdot V_{\mathrm{cell\_z15}} \cdot \mathrm{ATPU}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z15\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z15\_cell}}} \\[1ex]
v_{\mathrm{TCA\_z15}} &= \frac{\frac{\mathrm{M15}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z15}} \cdot V_{\mathrm{cell\_z15}} \cdot \mathrm{TCA}_{\mathrm{Vmax}} \cdot \mathrm{pyr}_{\mathrm{z15\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_pyr}} + \mathrm{pyr}_{\mathrm{z15\_cell}}} \cdot \mathrm{nad}_{\mathrm{z15\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z15\_cell}}} \cdot \mathopen{}\left(1 - \mathrm{WI}_{\mathrm{ox}} \cdot s_{\mathrm{wi}}\right) \\[1ex]
v_{\mathrm{OXPHOS\_z15}} &= \frac{\frac{\frac{\mathrm{M15}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z15}} \cdot V_{\mathrm{cell\_z15}} \cdot \mathrm{OXPHOS}_{\mathrm{Vmax}} \cdot \mathrm{nadh}_{\mathrm{z15\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_nadh}} + \mathrm{nadh}_{\mathrm{z15\_cell}}} \cdot \mathrm{o2}_{\mathrm{z15\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z15\_cell}}} \cdot \mathrm{adp}_{\mathrm{z15\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_adp}} + \mathrm{adp}_{\mathrm{z15\_cell}}} \cdot \mathopen{}\left(1 - \mathrm{WI}_{\mathrm{ox}} \cdot s_{\mathrm{wi}}\right) \\[1ex]
v_{\mathrm{ROSP\_z15}} &= \frac{\frac{\mathrm{M15}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z15}} \cdot V_{\mathrm{cell\_z15}} \cdot \mathrm{ROSP}_{\mathrm{Vmax}} \cdot \mathrm{nadh}_{\mathrm{z15\_cell}}}{\mathrm{ROSP}_{\mathrm{Km\_nadh}} + \mathrm{nadh}_{\mathrm{z15\_cell}}} \cdot \mathrm{o2}_{\mathrm{z15\_cell}}}{\mathrm{ROSP}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z15\_cell}}} \cdot s_{\mathrm{hyp\_z15}} \cdot s_{\mathrm{sig\_z15}} \\[1ex]
v_{\mathrm{ROSDETOX\_z15}} &= \frac{\mathrm{M15}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z15}} \cdot V_{\mathrm{cell\_z15}} \cdot \mathrm{ROSDETOX}_{\mathrm{k}} \cdot \mathrm{gsh}_{\mathrm{z15\_cell}} \cdot \mathrm{ros}_{\mathrm{z15\_cell}}}{\mathrm{ROSDETOX}_{\mathrm{Km\_ros}} + \mathrm{ros}_{\mathrm{z15\_cell}}} \\[1ex]
v_{\mathrm{GR\_z15}} &= \frac{\mathrm{M15}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z15}} \cdot V_{\mathrm{cell\_z15}} \cdot \mathrm{GR}_{\mathrm{k}} \cdot \mathrm{gssg}_{\mathrm{z15\_cell}} \cdot \mathrm{nadph}_{\mathrm{z15\_cell}}}{\mathrm{GR}_{\mathrm{Km\_nadph}} + \mathrm{nadph}_{\mathrm{z15\_cell}}} \\[1ex]
v_{\mathrm{PPP\_z15}} &= \frac{\frac{\mathrm{M15}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z15}} \cdot V_{\mathrm{cell\_z15}} \cdot \mathrm{PPP}_{\mathrm{Vmax}} \cdot \mathrm{glc}_{\mathrm{z15\_cell}}}{\mathrm{PPP}_{\mathrm{Km\_glc}} + \mathrm{glc}_{\mathrm{z15\_cell}}} \cdot \mathrm{nadp}_{\mathrm{z15\_cell}}}{\mathrm{PPP}_{\mathrm{Km\_nadp}} + \mathrm{nadp}_{\mathrm{z15\_cell}}} \\[1ex]
v_{\mathrm{ALTD\_z15}} &= v_{\mathrm{nec\_z15}} \cdot \mathrm{alt}_{\mathrm{z15\_cell}} \cdot V_{\mathrm{cell\_z15}} \\[1ex]
v_{\mathrm{ALTR\_z15}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{alt}_{\mathrm{z15\_dead}} \cdot V_{\mathrm{cell\_z15}} \\[1ex]
v_{\mathrm{ASTD\_z15}} &= v_{\mathrm{nec\_z15}} \cdot \mathrm{ast}_{\mathrm{z15\_cell}} \cdot V_{\mathrm{cell\_z15}} \\[1ex]
v_{\mathrm{ASTR\_z15}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{ast}_{\mathrm{z15\_dead}} \cdot V_{\mathrm{cell\_z15}} \\[1ex]
v_{\mathrm{LDHD\_z15}} &= v_{\mathrm{nec\_z15}} \cdot \mathrm{ldh}_{\mathrm{z15\_cell}} \cdot V_{\mathrm{cell\_z15}} \\[1ex]
v_{\mathrm{LDHR\_z15}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{ldh}_{\mathrm{z15\_dead}} \cdot V_{\mathrm{cell\_z15}} \\[1ex]
v_{\mathrm{KD\_z15}} &= v_{\mathrm{nec\_z15}} \cdot k_{\mathrm{z15\_cell}} \cdot V_{\mathrm{cell\_z15}} \\[1ex]
v_{\mathrm{KR\_z15}} &= \mathrm{KR}_{\mathrm{k}} \cdot k_{\mathrm{z15\_dead}} \cdot V_{\mathrm{cell\_z15}} \\[1ex]
v_{\mathrm{NTCP\_z15}} &= \frac{\mathrm{M15}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z15}} \cdot V_{\mathrm{cell\_z15}} \cdot \mathrm{NTCP}_{\mathrm{Vmax}} \cdot \mathrm{tca}_{\mathrm{vas\_z15}}}{\mathrm{NTCP}_{\mathrm{Km}} + \mathrm{tca}_{\mathrm{vas\_z15}}} \\[1ex]
v_{\mathrm{BSEP\_z15}} &= \frac{\frac{\mathrm{M15}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z15}} \cdot V_{\mathrm{cell\_z15}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z15\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z15\_cell}}} \cdot \mathrm{atp}_{\mathrm{z15\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z15\_cell}}} \\[1ex]
v_{\mathrm{REP\_z15}} &= \frac{f_{\mathrm{alive\_z15}} \cdot V_{\mathrm{cell\_z15}} \cdot \mathrm{M15}_{\mathrm{\_f\_T}} \cdot \mathrm{REP}_{\mathrm{Vmax}} \cdot \mathrm{rep}_{\mathrm{z15}} \cdot \mathrm{atp}_{\mathrm{z15\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z15\_cell}}} \\[1ex]
v_{\mathrm{SDH\_z15}} &= \frac{\mathrm{M15}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z15}} \cdot V_{\mathrm{cell\_z15}} \cdot \mathrm{SDH}_{\mathrm{k}} \cdot \mathrm{suc}_{\mathrm{z15\_cell}} \cdot \mathrm{o2}_{\mathrm{z15\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z15\_cell}}} \\[1ex]
v_{\mathrm{RET\_z15}} &= \frac{\mathrm{RET}_{\mathrm{f}} \cdot \mathrm{M15}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z15}} \cdot V_{\mathrm{cell\_z15}} \cdot \mathrm{SDH}_{\mathrm{k}} \cdot \mathrm{suc}_{\mathrm{z15\_cell}} \cdot \mathrm{o2}_{\mathrm{z15\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z15\_cell}}} \\[1ex]
v_{\mathrm{FAO\_z15}} &= \frac{\frac{\mathrm{M15}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z15}} \cdot V_{\mathrm{cell\_z15}} \cdot \mathrm{FAO}_{\mathrm{Vmax}} \cdot \mathrm{fa}_{\mathrm{z15\_cell}}}{\mathrm{FAO}_{\mathrm{Km\_fa}} + \mathrm{fa}_{\mathrm{z15\_cell}}} \cdot \mathrm{nad}_{\mathrm{z15\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z15\_cell}}} \\[1ex]
v_{\mathrm{DAMPR\_z15}} &= \mathrm{M15}_{\mathrm{\_f\_T}} \cdot V_{\mathrm{cell\_z15}} \cdot \mathrm{HMGB1X}_{\mathrm{k}} \cdot \mathrm{hmgb1c}_{\mathrm{z15\_cell}} \\[1ex]
v_{\mathrm{DAMPD\_z15}} &= v_{\mathrm{nec\_z15}} \cdot f_{\mathrm{alive\_z15}} \cdot \mathrm{DAMP}_{\mathrm{content}} \cdot V_{\mathrm{cell\_z15}} \\[1ex]
v_{\mathrm{HMGB1R\_z15}} &= \mathrm{M15}_{\mathrm{\_f\_T}} \cdot V_{\mathrm{cell\_z15}} \cdot \mathrm{HMGB1R}_{\mathrm{k}} \cdot \mathrm{hmgb1}_{\mathrm{z15\_cell}} \cdot \mathopen{}\left(1 - \mathopen{}\left(1 - s_{\mathrm{hyp\_z15}}\right) \cdot \mathopen{}\left(1 - \frac{\mathrm{ros}_{\mathrm{z15\_cell}}}{\mathrm{HMGB1R}_{\mathrm{Km\_ros}} + \mathrm{ros}_{\mathrm{z15\_cell}}}\right)\right) \\[1ex]
v_{\mathrm{HMGB1D\_z15}} &= v_{\mathrm{nec\_z15}} \cdot \mathrm{hmgb1}_{\mathrm{z15\_cell}} \cdot V_{\mathrm{cell\_z15}} \\[1ex]
v_{\mathrm{HMGB1CD\_z15}} &= v_{\mathrm{nec\_z15}} \cdot \mathrm{hmgb1c}_{\mathrm{z15\_cell}} \cdot V_{\mathrm{cell\_z15}} \\[1ex]
v_{\mathrm{BUF\_z16}} &= V_{\mathrm{vas\_z16}} \cdot k_{\mathrm{co2}} \cdot \mathopen{}\left(\frac{h_{\mathrm{vas\_z16}} \cdot \mathrm{hco3}_{\mathrm{vas\_z16}}}{\mathrm{Ka}_{\mathrm{hco3}}} - \mathrm{co2}_{\mathrm{vas\_z16}}\right) \\[1ex]
v_{\mathrm{GLCIM\_z16}} &= \frac{\frac{\mathrm{M16}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z16}} \cdot V_{\mathrm{cell\_z16}} \cdot \mathrm{GLCIM}_{\mathrm{Vmax}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}} \cdot \mathopen{}\left(\mathrm{glc}_{\mathrm{vas\_z16}} - \mathrm{glc}_{\mathrm{z16\_cell}}\right)}{1 + \frac{\mathrm{glc}_{\mathrm{vas\_z16}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}} + \frac{\mathrm{glc}_{\mathrm{z16\_cell}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}}} \\[1ex]
v_{\mathrm{O2IM\_z16}} &= V_{\mathrm{cell\_z16}} \cdot \mathrm{PS}_{\mathrm{O2}} \cdot f_{\mathrm{D\_o2}} \cdot \mathopen{}\left(K_{\mathrm{O2}} \cdot \mathrm{o2}_{\mathrm{vas\_z16}} - \mathrm{o2}_{\mathrm{z16\_cell}}\right) \\[1ex]
v_{\mathrm{LACEX\_z16}} &= \frac{\frac{\mathrm{M16}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z16}} \cdot V_{\mathrm{cell\_z16}} \cdot \mathrm{LACEX}_{\mathrm{Vmax}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}} \cdot \mathopen{}\left(\mathrm{lac}_{\mathrm{z16\_cell}} - \frac{\mathrm{lac}_{\mathrm{vas\_z16}} \cdot h_{\mathrm{vas\_z16}}}{\mathrm{LACEX}_{\mathrm{h\_cell}}}\right)}{1 + \frac{\mathrm{lac}_{\mathrm{z16\_cell}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}} + \frac{\mathrm{lac}_{\mathrm{vas\_z16}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}}} \\[1ex]
v_{\mathrm{GLGP\_z16}} &= \frac{\mathrm{M16}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z16}} \cdot V_{\mathrm{cell\_z16}} \cdot \mathrm{GLGP}_{\mathrm{Vmax}} \cdot \mathrm{glyc}_{\mathrm{z16\_cell}}}{\mathrm{GLGP}_{\mathrm{Km\_glyc}} + \mathrm{glyc}_{\mathrm{z16\_cell}}} \\[1ex]
v_{\mathrm{GLC2PYR\_z16}} &= \frac{\frac{\frac{\frac{\mathrm{M16}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z16}} \cdot V_{\mathrm{cell\_z16}} \cdot \mathrm{GLC2PYR}_{\mathrm{Vmax}} \cdot \mathrm{glc}_{\mathrm{z16\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_glc}} + \mathrm{glc}_{\mathrm{z16\_cell}}} \cdot \mathrm{adp}_{\mathrm{z16\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_adp}} + \mathrm{adp}_{\mathrm{z16\_cell}}} \cdot \mathrm{nad}_{\mathrm{z16\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z16\_cell}}} \cdot 1}{1 + \mathopen{}\left(\frac{\mathopen{}\left| \mathrm{atp}_{\mathrm{z16\_cell}} \right|}{\mathrm{GLC2PYR}_{\mathrm{Ki\_atp}}}\right)^{\mathrm{GLC2PYR}_{\mathrm{n\_atp}}}} \\[1ex]
v_{\mathrm{LDH\_z16}} &= \frac{\frac{\mathrm{M16}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z16}} \cdot V_{\mathrm{cell\_z16}} \cdot \mathrm{LDH}_{\mathrm{Vmax}}}{\mathrm{LDH}_{\mathrm{Km\_pyr}} \cdot \mathrm{LDH}_{\mathrm{Km\_nadh}}} \cdot \mathopen{}\left(\mathrm{pyr}_{\mathrm{z16\_cell}} \cdot \mathrm{nadh}_{\mathrm{z16\_cell}} - \frac{\mathrm{lac}_{\mathrm{z16\_cell}} \cdot \mathrm{nad}_{\mathrm{z16\_cell}}}{\mathrm{LDH}_{\mathrm{Keq}}}\right)}{\mathopen{}\left(1 + \frac{\mathrm{pyr}_{\mathrm{z16\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_pyr}}} + \frac{\mathrm{lac}_{\mathrm{z16\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_lac}}}\right) \cdot \mathopen{}\left(1 + \frac{\mathrm{nadh}_{\mathrm{z16\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_nadh}}} + \frac{\mathrm{nad}_{\mathrm{z16\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_nad}}}\right)} \\[1ex]
v_{\mathrm{ATPU\_z16}} &= \frac{\mathrm{M16}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z16}} \cdot V_{\mathrm{cell\_z16}} \cdot \mathrm{ATPU}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z16\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z16\_cell}}} \\[1ex]
v_{\mathrm{TCA\_z16}} &= \frac{\frac{\mathrm{M16}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z16}} \cdot V_{\mathrm{cell\_z16}} \cdot \mathrm{TCA}_{\mathrm{Vmax}} \cdot \mathrm{pyr}_{\mathrm{z16\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_pyr}} + \mathrm{pyr}_{\mathrm{z16\_cell}}} \cdot \mathrm{nad}_{\mathrm{z16\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z16\_cell}}} \cdot \mathopen{}\left(1 - \mathrm{WI}_{\mathrm{ox}} \cdot s_{\mathrm{wi}}\right) \\[1ex]
v_{\mathrm{OXPHOS\_z16}} &= \frac{\frac{\frac{\mathrm{M16}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z16}} \cdot V_{\mathrm{cell\_z16}} \cdot \mathrm{OXPHOS}_{\mathrm{Vmax}} \cdot \mathrm{nadh}_{\mathrm{z16\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_nadh}} + \mathrm{nadh}_{\mathrm{z16\_cell}}} \cdot \mathrm{o2}_{\mathrm{z16\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z16\_cell}}} \cdot \mathrm{adp}_{\mathrm{z16\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_adp}} + \mathrm{adp}_{\mathrm{z16\_cell}}} \cdot \mathopen{}\left(1 - \mathrm{WI}_{\mathrm{ox}} \cdot s_{\mathrm{wi}}\right) \\[1ex]
v_{\mathrm{ROSP\_z16}} &= \frac{\frac{\mathrm{M16}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z16}} \cdot V_{\mathrm{cell\_z16}} \cdot \mathrm{ROSP}_{\mathrm{Vmax}} \cdot \mathrm{nadh}_{\mathrm{z16\_cell}}}{\mathrm{ROSP}_{\mathrm{Km\_nadh}} + \mathrm{nadh}_{\mathrm{z16\_cell}}} \cdot \mathrm{o2}_{\mathrm{z16\_cell}}}{\mathrm{ROSP}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z16\_cell}}} \cdot s_{\mathrm{hyp\_z16}} \cdot s_{\mathrm{sig\_z16}} \\[1ex]
v_{\mathrm{ROSDETOX\_z16}} &= \frac{\mathrm{M16}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z16}} \cdot V_{\mathrm{cell\_z16}} \cdot \mathrm{ROSDETOX}_{\mathrm{k}} \cdot \mathrm{gsh}_{\mathrm{z16\_cell}} \cdot \mathrm{ros}_{\mathrm{z16\_cell}}}{\mathrm{ROSDETOX}_{\mathrm{Km\_ros}} + \mathrm{ros}_{\mathrm{z16\_cell}}} \\[1ex]
v_{\mathrm{GR\_z16}} &= \frac{\mathrm{M16}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z16}} \cdot V_{\mathrm{cell\_z16}} \cdot \mathrm{GR}_{\mathrm{k}} \cdot \mathrm{gssg}_{\mathrm{z16\_cell}} \cdot \mathrm{nadph}_{\mathrm{z16\_cell}}}{\mathrm{GR}_{\mathrm{Km\_nadph}} + \mathrm{nadph}_{\mathrm{z16\_cell}}} \\[1ex]
v_{\mathrm{PPP\_z16}} &= \frac{\frac{\mathrm{M16}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z16}} \cdot V_{\mathrm{cell\_z16}} \cdot \mathrm{PPP}_{\mathrm{Vmax}} \cdot \mathrm{glc}_{\mathrm{z16\_cell}}}{\mathrm{PPP}_{\mathrm{Km\_glc}} + \mathrm{glc}_{\mathrm{z16\_cell}}} \cdot \mathrm{nadp}_{\mathrm{z16\_cell}}}{\mathrm{PPP}_{\mathrm{Km\_nadp}} + \mathrm{nadp}_{\mathrm{z16\_cell}}} \\[1ex]
v_{\mathrm{ALTD\_z16}} &= v_{\mathrm{nec\_z16}} \cdot \mathrm{alt}_{\mathrm{z16\_cell}} \cdot V_{\mathrm{cell\_z16}} \\[1ex]
v_{\mathrm{ALTR\_z16}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{alt}_{\mathrm{z16\_dead}} \cdot V_{\mathrm{cell\_z16}} \\[1ex]
v_{\mathrm{ASTD\_z16}} &= v_{\mathrm{nec\_z16}} \cdot \mathrm{ast}_{\mathrm{z16\_cell}} \cdot V_{\mathrm{cell\_z16}} \\[1ex]
v_{\mathrm{ASTR\_z16}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{ast}_{\mathrm{z16\_dead}} \cdot V_{\mathrm{cell\_z16}} \\[1ex]
v_{\mathrm{LDHD\_z16}} &= v_{\mathrm{nec\_z16}} \cdot \mathrm{ldh}_{\mathrm{z16\_cell}} \cdot V_{\mathrm{cell\_z16}} \\[1ex]
v_{\mathrm{LDHR\_z16}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{ldh}_{\mathrm{z16\_dead}} \cdot V_{\mathrm{cell\_z16}} \\[1ex]
v_{\mathrm{KD\_z16}} &= v_{\mathrm{nec\_z16}} \cdot k_{\mathrm{z16\_cell}} \cdot V_{\mathrm{cell\_z16}} \\[1ex]
v_{\mathrm{KR\_z16}} &= \mathrm{KR}_{\mathrm{k}} \cdot k_{\mathrm{z16\_dead}} \cdot V_{\mathrm{cell\_z16}} \\[1ex]
v_{\mathrm{NTCP\_z16}} &= \frac{\mathrm{M16}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z16}} \cdot V_{\mathrm{cell\_z16}} \cdot \mathrm{NTCP}_{\mathrm{Vmax}} \cdot \mathrm{tca}_{\mathrm{vas\_z16}}}{\mathrm{NTCP}_{\mathrm{Km}} + \mathrm{tca}_{\mathrm{vas\_z16}}} \\[1ex]
v_{\mathrm{BSEP\_z16}} &= \frac{\frac{\mathrm{M16}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z16}} \cdot V_{\mathrm{cell\_z16}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z16\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z16\_cell}}} \cdot \mathrm{atp}_{\mathrm{z16\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z16\_cell}}} \\[1ex]
v_{\mathrm{REP\_z16}} &= \frac{f_{\mathrm{alive\_z16}} \cdot V_{\mathrm{cell\_z16}} \cdot \mathrm{M16}_{\mathrm{\_f\_T}} \cdot \mathrm{REP}_{\mathrm{Vmax}} \cdot \mathrm{rep}_{\mathrm{z16}} \cdot \mathrm{atp}_{\mathrm{z16\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z16\_cell}}} \\[1ex]
v_{\mathrm{SDH\_z16}} &= \frac{\mathrm{M16}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z16}} \cdot V_{\mathrm{cell\_z16}} \cdot \mathrm{SDH}_{\mathrm{k}} \cdot \mathrm{suc}_{\mathrm{z16\_cell}} \cdot \mathrm{o2}_{\mathrm{z16\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z16\_cell}}} \\[1ex]
v_{\mathrm{RET\_z16}} &= \frac{\mathrm{RET}_{\mathrm{f}} \cdot \mathrm{M16}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z16}} \cdot V_{\mathrm{cell\_z16}} \cdot \mathrm{SDH}_{\mathrm{k}} \cdot \mathrm{suc}_{\mathrm{z16\_cell}} \cdot \mathrm{o2}_{\mathrm{z16\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z16\_cell}}} \\[1ex]
v_{\mathrm{FAO\_z16}} &= \frac{\frac{\mathrm{M16}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z16}} \cdot V_{\mathrm{cell\_z16}} \cdot \mathrm{FAO}_{\mathrm{Vmax}} \cdot \mathrm{fa}_{\mathrm{z16\_cell}}}{\mathrm{FAO}_{\mathrm{Km\_fa}} + \mathrm{fa}_{\mathrm{z16\_cell}}} \cdot \mathrm{nad}_{\mathrm{z16\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z16\_cell}}} \\[1ex]
v_{\mathrm{DAMPR\_z16}} &= \mathrm{M16}_{\mathrm{\_f\_T}} \cdot V_{\mathrm{cell\_z16}} \cdot \mathrm{HMGB1X}_{\mathrm{k}} \cdot \mathrm{hmgb1c}_{\mathrm{z16\_cell}} \\[1ex]
v_{\mathrm{DAMPD\_z16}} &= v_{\mathrm{nec\_z16}} \cdot f_{\mathrm{alive\_z16}} \cdot \mathrm{DAMP}_{\mathrm{content}} \cdot V_{\mathrm{cell\_z16}} \\[1ex]
v_{\mathrm{HMGB1R\_z16}} &= \mathrm{M16}_{\mathrm{\_f\_T}} \cdot V_{\mathrm{cell\_z16}} \cdot \mathrm{HMGB1R}_{\mathrm{k}} \cdot \mathrm{hmgb1}_{\mathrm{z16\_cell}} \cdot \mathopen{}\left(1 - \mathopen{}\left(1 - s_{\mathrm{hyp\_z16}}\right) \cdot \mathopen{}\left(1 - \frac{\mathrm{ros}_{\mathrm{z16\_cell}}}{\mathrm{HMGB1R}_{\mathrm{Km\_ros}} + \mathrm{ros}_{\mathrm{z16\_cell}}}\right)\right) \\[1ex]
v_{\mathrm{HMGB1D\_z16}} &= v_{\mathrm{nec\_z16}} \cdot \mathrm{hmgb1}_{\mathrm{z16\_cell}} \cdot V_{\mathrm{cell\_z16}} \\[1ex]
v_{\mathrm{HMGB1CD\_z16}} &= v_{\mathrm{nec\_z16}} \cdot \mathrm{hmgb1c}_{\mathrm{z16\_cell}} \cdot V_{\mathrm{cell\_z16}} \\[1ex]
v_{\mathrm{BUF\_z17}} &= V_{\mathrm{vas\_z17}} \cdot k_{\mathrm{co2}} \cdot \mathopen{}\left(\frac{h_{\mathrm{vas\_z17}} \cdot \mathrm{hco3}_{\mathrm{vas\_z17}}}{\mathrm{Ka}_{\mathrm{hco3}}} - \mathrm{co2}_{\mathrm{vas\_z17}}\right) \\[1ex]
v_{\mathrm{GLCIM\_z17}} &= \frac{\frac{\mathrm{M17}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z17}} \cdot V_{\mathrm{cell\_z17}} \cdot \mathrm{GLCIM}_{\mathrm{Vmax}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}} \cdot \mathopen{}\left(\mathrm{glc}_{\mathrm{vas\_z17}} - \mathrm{glc}_{\mathrm{z17\_cell}}\right)}{1 + \frac{\mathrm{glc}_{\mathrm{vas\_z17}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}} + \frac{\mathrm{glc}_{\mathrm{z17\_cell}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}}} \\[1ex]
v_{\mathrm{O2IM\_z17}} &= V_{\mathrm{cell\_z17}} \cdot \mathrm{PS}_{\mathrm{O2}} \cdot f_{\mathrm{D\_o2}} \cdot \mathopen{}\left(K_{\mathrm{O2}} \cdot \mathrm{o2}_{\mathrm{vas\_z17}} - \mathrm{o2}_{\mathrm{z17\_cell}}\right) \\[1ex]
v_{\mathrm{LACEX\_z17}} &= \frac{\frac{\mathrm{M17}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z17}} \cdot V_{\mathrm{cell\_z17}} \cdot \mathrm{LACEX}_{\mathrm{Vmax}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}} \cdot \mathopen{}\left(\mathrm{lac}_{\mathrm{z17\_cell}} - \frac{\mathrm{lac}_{\mathrm{vas\_z17}} \cdot h_{\mathrm{vas\_z17}}}{\mathrm{LACEX}_{\mathrm{h\_cell}}}\right)}{1 + \frac{\mathrm{lac}_{\mathrm{z17\_cell}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}} + \frac{\mathrm{lac}_{\mathrm{vas\_z17}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}}} \\[1ex]
v_{\mathrm{GLGP\_z17}} &= \frac{\mathrm{M17}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z17}} \cdot V_{\mathrm{cell\_z17}} \cdot \mathrm{GLGP}_{\mathrm{Vmax}} \cdot \mathrm{glyc}_{\mathrm{z17\_cell}}}{\mathrm{GLGP}_{\mathrm{Km\_glyc}} + \mathrm{glyc}_{\mathrm{z17\_cell}}} \\[1ex]
v_{\mathrm{GLC2PYR\_z17}} &= \frac{\frac{\frac{\frac{\mathrm{M17}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z17}} \cdot V_{\mathrm{cell\_z17}} \cdot \mathrm{GLC2PYR}_{\mathrm{Vmax}} \cdot \mathrm{glc}_{\mathrm{z17\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_glc}} + \mathrm{glc}_{\mathrm{z17\_cell}}} \cdot \mathrm{adp}_{\mathrm{z17\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_adp}} + \mathrm{adp}_{\mathrm{z17\_cell}}} \cdot \mathrm{nad}_{\mathrm{z17\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z17\_cell}}} \cdot 1}{1 + \mathopen{}\left(\frac{\mathopen{}\left| \mathrm{atp}_{\mathrm{z17\_cell}} \right|}{\mathrm{GLC2PYR}_{\mathrm{Ki\_atp}}}\right)^{\mathrm{GLC2PYR}_{\mathrm{n\_atp}}}} \\[1ex]
v_{\mathrm{LDH\_z17}} &= \frac{\frac{\mathrm{M17}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z17}} \cdot V_{\mathrm{cell\_z17}} \cdot \mathrm{LDH}_{\mathrm{Vmax}}}{\mathrm{LDH}_{\mathrm{Km\_pyr}} \cdot \mathrm{LDH}_{\mathrm{Km\_nadh}}} \cdot \mathopen{}\left(\mathrm{pyr}_{\mathrm{z17\_cell}} \cdot \mathrm{nadh}_{\mathrm{z17\_cell}} - \frac{\mathrm{lac}_{\mathrm{z17\_cell}} \cdot \mathrm{nad}_{\mathrm{z17\_cell}}}{\mathrm{LDH}_{\mathrm{Keq}}}\right)}{\mathopen{}\left(1 + \frac{\mathrm{pyr}_{\mathrm{z17\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_pyr}}} + \frac{\mathrm{lac}_{\mathrm{z17\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_lac}}}\right) \cdot \mathopen{}\left(1 + \frac{\mathrm{nadh}_{\mathrm{z17\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_nadh}}} + \frac{\mathrm{nad}_{\mathrm{z17\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_nad}}}\right)} \\[1ex]
v_{\mathrm{ATPU\_z17}} &= \frac{\mathrm{M17}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z17}} \cdot V_{\mathrm{cell\_z17}} \cdot \mathrm{ATPU}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z17\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z17\_cell}}} \\[1ex]
v_{\mathrm{TCA\_z17}} &= \frac{\frac{\mathrm{M17}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z17}} \cdot V_{\mathrm{cell\_z17}} \cdot \mathrm{TCA}_{\mathrm{Vmax}} \cdot \mathrm{pyr}_{\mathrm{z17\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_pyr}} + \mathrm{pyr}_{\mathrm{z17\_cell}}} \cdot \mathrm{nad}_{\mathrm{z17\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z17\_cell}}} \cdot \mathopen{}\left(1 - \mathrm{WI}_{\mathrm{ox}} \cdot s_{\mathrm{wi}}\right) \\[1ex]
v_{\mathrm{OXPHOS\_z17}} &= \frac{\frac{\frac{\mathrm{M17}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z17}} \cdot V_{\mathrm{cell\_z17}} \cdot \mathrm{OXPHOS}_{\mathrm{Vmax}} \cdot \mathrm{nadh}_{\mathrm{z17\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_nadh}} + \mathrm{nadh}_{\mathrm{z17\_cell}}} \cdot \mathrm{o2}_{\mathrm{z17\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z17\_cell}}} \cdot \mathrm{adp}_{\mathrm{z17\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_adp}} + \mathrm{adp}_{\mathrm{z17\_cell}}} \cdot \mathopen{}\left(1 - \mathrm{WI}_{\mathrm{ox}} \cdot s_{\mathrm{wi}}\right) \\[1ex]
v_{\mathrm{ROSP\_z17}} &= \frac{\frac{\mathrm{M17}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z17}} \cdot V_{\mathrm{cell\_z17}} \cdot \mathrm{ROSP}_{\mathrm{Vmax}} \cdot \mathrm{nadh}_{\mathrm{z17\_cell}}}{\mathrm{ROSP}_{\mathrm{Km\_nadh}} + \mathrm{nadh}_{\mathrm{z17\_cell}}} \cdot \mathrm{o2}_{\mathrm{z17\_cell}}}{\mathrm{ROSP}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z17\_cell}}} \cdot s_{\mathrm{hyp\_z17}} \cdot s_{\mathrm{sig\_z17}} \\[1ex]
v_{\mathrm{ROSDETOX\_z17}} &= \frac{\mathrm{M17}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z17}} \cdot V_{\mathrm{cell\_z17}} \cdot \mathrm{ROSDETOX}_{\mathrm{k}} \cdot \mathrm{gsh}_{\mathrm{z17\_cell}} \cdot \mathrm{ros}_{\mathrm{z17\_cell}}}{\mathrm{ROSDETOX}_{\mathrm{Km\_ros}} + \mathrm{ros}_{\mathrm{z17\_cell}}} \\[1ex]
v_{\mathrm{GR\_z17}} &= \frac{\mathrm{M17}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z17}} \cdot V_{\mathrm{cell\_z17}} \cdot \mathrm{GR}_{\mathrm{k}} \cdot \mathrm{gssg}_{\mathrm{z17\_cell}} \cdot \mathrm{nadph}_{\mathrm{z17\_cell}}}{\mathrm{GR}_{\mathrm{Km\_nadph}} + \mathrm{nadph}_{\mathrm{z17\_cell}}} \\[1ex]
v_{\mathrm{PPP\_z17}} &= \frac{\frac{\mathrm{M17}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z17}} \cdot V_{\mathrm{cell\_z17}} \cdot \mathrm{PPP}_{\mathrm{Vmax}} \cdot \mathrm{glc}_{\mathrm{z17\_cell}}}{\mathrm{PPP}_{\mathrm{Km\_glc}} + \mathrm{glc}_{\mathrm{z17\_cell}}} \cdot \mathrm{nadp}_{\mathrm{z17\_cell}}}{\mathrm{PPP}_{\mathrm{Km\_nadp}} + \mathrm{nadp}_{\mathrm{z17\_cell}}} \\[1ex]
v_{\mathrm{ALTD\_z17}} &= v_{\mathrm{nec\_z17}} \cdot \mathrm{alt}_{\mathrm{z17\_cell}} \cdot V_{\mathrm{cell\_z17}} \\[1ex]
v_{\mathrm{ALTR\_z17}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{alt}_{\mathrm{z17\_dead}} \cdot V_{\mathrm{cell\_z17}} \\[1ex]
v_{\mathrm{ASTD\_z17}} &= v_{\mathrm{nec\_z17}} \cdot \mathrm{ast}_{\mathrm{z17\_cell}} \cdot V_{\mathrm{cell\_z17}} \\[1ex]
v_{\mathrm{ASTR\_z17}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{ast}_{\mathrm{z17\_dead}} \cdot V_{\mathrm{cell\_z17}} \\[1ex]
v_{\mathrm{LDHD\_z17}} &= v_{\mathrm{nec\_z17}} \cdot \mathrm{ldh}_{\mathrm{z17\_cell}} \cdot V_{\mathrm{cell\_z17}} \\[1ex]
v_{\mathrm{LDHR\_z17}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{ldh}_{\mathrm{z17\_dead}} \cdot V_{\mathrm{cell\_z17}} \\[1ex]
v_{\mathrm{KD\_z17}} &= v_{\mathrm{nec\_z17}} \cdot k_{\mathrm{z17\_cell}} \cdot V_{\mathrm{cell\_z17}} \\[1ex]
v_{\mathrm{KR\_z17}} &= \mathrm{KR}_{\mathrm{k}} \cdot k_{\mathrm{z17\_dead}} \cdot V_{\mathrm{cell\_z17}} \\[1ex]
v_{\mathrm{NTCP\_z17}} &= \frac{\mathrm{M17}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z17}} \cdot V_{\mathrm{cell\_z17}} \cdot \mathrm{NTCP}_{\mathrm{Vmax}} \cdot \mathrm{tca}_{\mathrm{vas\_z17}}}{\mathrm{NTCP}_{\mathrm{Km}} + \mathrm{tca}_{\mathrm{vas\_z17}}} \\[1ex]
v_{\mathrm{BSEP\_z17}} &= \frac{\frac{\mathrm{M17}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z17}} \cdot V_{\mathrm{cell\_z17}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z17\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z17\_cell}}} \cdot \mathrm{atp}_{\mathrm{z17\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z17\_cell}}} \\[1ex]
v_{\mathrm{REP\_z17}} &= \frac{f_{\mathrm{alive\_z17}} \cdot V_{\mathrm{cell\_z17}} \cdot \mathrm{M17}_{\mathrm{\_f\_T}} \cdot \mathrm{REP}_{\mathrm{Vmax}} \cdot \mathrm{rep}_{\mathrm{z17}} \cdot \mathrm{atp}_{\mathrm{z17\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z17\_cell}}} \\[1ex]
v_{\mathrm{SDH\_z17}} &= \frac{\mathrm{M17}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z17}} \cdot V_{\mathrm{cell\_z17}} \cdot \mathrm{SDH}_{\mathrm{k}} \cdot \mathrm{suc}_{\mathrm{z17\_cell}} \cdot \mathrm{o2}_{\mathrm{z17\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z17\_cell}}} \\[1ex]
v_{\mathrm{RET\_z17}} &= \frac{\mathrm{RET}_{\mathrm{f}} \cdot \mathrm{M17}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z17}} \cdot V_{\mathrm{cell\_z17}} \cdot \mathrm{SDH}_{\mathrm{k}} \cdot \mathrm{suc}_{\mathrm{z17\_cell}} \cdot \mathrm{o2}_{\mathrm{z17\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z17\_cell}}} \\[1ex]
v_{\mathrm{FAO\_z17}} &= \frac{\frac{\mathrm{M17}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z17}} \cdot V_{\mathrm{cell\_z17}} \cdot \mathrm{FAO}_{\mathrm{Vmax}} \cdot \mathrm{fa}_{\mathrm{z17\_cell}}}{\mathrm{FAO}_{\mathrm{Km\_fa}} + \mathrm{fa}_{\mathrm{z17\_cell}}} \cdot \mathrm{nad}_{\mathrm{z17\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z17\_cell}}} \\[1ex]
v_{\mathrm{DAMPR\_z17}} &= \mathrm{M17}_{\mathrm{\_f\_T}} \cdot V_{\mathrm{cell\_z17}} \cdot \mathrm{HMGB1X}_{\mathrm{k}} \cdot \mathrm{hmgb1c}_{\mathrm{z17\_cell}} \\[1ex]
v_{\mathrm{DAMPD\_z17}} &= v_{\mathrm{nec\_z17}} \cdot f_{\mathrm{alive\_z17}} \cdot \mathrm{DAMP}_{\mathrm{content}} \cdot V_{\mathrm{cell\_z17}} \\[1ex]
v_{\mathrm{HMGB1R\_z17}} &= \mathrm{M17}_{\mathrm{\_f\_T}} \cdot V_{\mathrm{cell\_z17}} \cdot \mathrm{HMGB1R}_{\mathrm{k}} \cdot \mathrm{hmgb1}_{\mathrm{z17\_cell}} \cdot \mathopen{}\left(1 - \mathopen{}\left(1 - s_{\mathrm{hyp\_z17}}\right) \cdot \mathopen{}\left(1 - \frac{\mathrm{ros}_{\mathrm{z17\_cell}}}{\mathrm{HMGB1R}_{\mathrm{Km\_ros}} + \mathrm{ros}_{\mathrm{z17\_cell}}}\right)\right) \\[1ex]
v_{\mathrm{HMGB1D\_z17}} &= v_{\mathrm{nec\_z17}} \cdot \mathrm{hmgb1}_{\mathrm{z17\_cell}} \cdot V_{\mathrm{cell\_z17}} \\[1ex]
v_{\mathrm{HMGB1CD\_z17}} &= v_{\mathrm{nec\_z17}} \cdot \mathrm{hmgb1c}_{\mathrm{z17\_cell}} \cdot V_{\mathrm{cell\_z17}} \\[1ex]
v_{\mathrm{BUF\_z18}} &= V_{\mathrm{vas\_z18}} \cdot k_{\mathrm{co2}} \cdot \mathopen{}\left(\frac{h_{\mathrm{vas\_z18}} \cdot \mathrm{hco3}_{\mathrm{vas\_z18}}}{\mathrm{Ka}_{\mathrm{hco3}}} - \mathrm{co2}_{\mathrm{vas\_z18}}\right) \\[1ex]
v_{\mathrm{GLCIM\_z18}} &= \frac{\frac{\mathrm{M18}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z18}} \cdot V_{\mathrm{cell\_z18}} \cdot \mathrm{GLCIM}_{\mathrm{Vmax}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}} \cdot \mathopen{}\left(\mathrm{glc}_{\mathrm{vas\_z18}} - \mathrm{glc}_{\mathrm{z18\_cell}}\right)}{1 + \frac{\mathrm{glc}_{\mathrm{vas\_z18}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}} + \frac{\mathrm{glc}_{\mathrm{z18\_cell}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}}} \\[1ex]
v_{\mathrm{O2IM\_z18}} &= V_{\mathrm{cell\_z18}} \cdot \mathrm{PS}_{\mathrm{O2}} \cdot f_{\mathrm{D\_o2}} \cdot \mathopen{}\left(K_{\mathrm{O2}} \cdot \mathrm{o2}_{\mathrm{vas\_z18}} - \mathrm{o2}_{\mathrm{z18\_cell}}\right) \\[1ex]
v_{\mathrm{LACEX\_z18}} &= \frac{\frac{\mathrm{M18}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z18}} \cdot V_{\mathrm{cell\_z18}} \cdot \mathrm{LACEX}_{\mathrm{Vmax}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}} \cdot \mathopen{}\left(\mathrm{lac}_{\mathrm{z18\_cell}} - \frac{\mathrm{lac}_{\mathrm{vas\_z18}} \cdot h_{\mathrm{vas\_z18}}}{\mathrm{LACEX}_{\mathrm{h\_cell}}}\right)}{1 + \frac{\mathrm{lac}_{\mathrm{z18\_cell}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}} + \frac{\mathrm{lac}_{\mathrm{vas\_z18}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}}} \\[1ex]
v_{\mathrm{GLGP\_z18}} &= \frac{\mathrm{M18}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z18}} \cdot V_{\mathrm{cell\_z18}} \cdot \mathrm{GLGP}_{\mathrm{Vmax}} \cdot \mathrm{glyc}_{\mathrm{z18\_cell}}}{\mathrm{GLGP}_{\mathrm{Km\_glyc}} + \mathrm{glyc}_{\mathrm{z18\_cell}}} \\[1ex]
v_{\mathrm{GLC2PYR\_z18}} &= \frac{\frac{\frac{\frac{\mathrm{M18}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z18}} \cdot V_{\mathrm{cell\_z18}} \cdot \mathrm{GLC2PYR}_{\mathrm{Vmax}} \cdot \mathrm{glc}_{\mathrm{z18\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_glc}} + \mathrm{glc}_{\mathrm{z18\_cell}}} \cdot \mathrm{adp}_{\mathrm{z18\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_adp}} + \mathrm{adp}_{\mathrm{z18\_cell}}} \cdot \mathrm{nad}_{\mathrm{z18\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z18\_cell}}} \cdot 1}{1 + \mathopen{}\left(\frac{\mathopen{}\left| \mathrm{atp}_{\mathrm{z18\_cell}} \right|}{\mathrm{GLC2PYR}_{\mathrm{Ki\_atp}}}\right)^{\mathrm{GLC2PYR}_{\mathrm{n\_atp}}}} \\[1ex]
v_{\mathrm{LDH\_z18}} &= \frac{\frac{\mathrm{M18}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z18}} \cdot V_{\mathrm{cell\_z18}} \cdot \mathrm{LDH}_{\mathrm{Vmax}}}{\mathrm{LDH}_{\mathrm{Km\_pyr}} \cdot \mathrm{LDH}_{\mathrm{Km\_nadh}}} \cdot \mathopen{}\left(\mathrm{pyr}_{\mathrm{z18\_cell}} \cdot \mathrm{nadh}_{\mathrm{z18\_cell}} - \frac{\mathrm{lac}_{\mathrm{z18\_cell}} \cdot \mathrm{nad}_{\mathrm{z18\_cell}}}{\mathrm{LDH}_{\mathrm{Keq}}}\right)}{\mathopen{}\left(1 + \frac{\mathrm{pyr}_{\mathrm{z18\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_pyr}}} + \frac{\mathrm{lac}_{\mathrm{z18\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_lac}}}\right) \cdot \mathopen{}\left(1 + \frac{\mathrm{nadh}_{\mathrm{z18\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_nadh}}} + \frac{\mathrm{nad}_{\mathrm{z18\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_nad}}}\right)} \\[1ex]
v_{\mathrm{ATPU\_z18}} &= \frac{\mathrm{M18}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z18}} \cdot V_{\mathrm{cell\_z18}} \cdot \mathrm{ATPU}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z18\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z18\_cell}}} \\[1ex]
v_{\mathrm{TCA\_z18}} &= \frac{\frac{\mathrm{M18}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z18}} \cdot V_{\mathrm{cell\_z18}} \cdot \mathrm{TCA}_{\mathrm{Vmax}} \cdot \mathrm{pyr}_{\mathrm{z18\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_pyr}} + \mathrm{pyr}_{\mathrm{z18\_cell}}} \cdot \mathrm{nad}_{\mathrm{z18\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z18\_cell}}} \cdot \mathopen{}\left(1 - \mathrm{WI}_{\mathrm{ox}} \cdot s_{\mathrm{wi}}\right) \\[1ex]
v_{\mathrm{OXPHOS\_z18}} &= \frac{\frac{\frac{\mathrm{M18}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z18}} \cdot V_{\mathrm{cell\_z18}} \cdot \mathrm{OXPHOS}_{\mathrm{Vmax}} \cdot \mathrm{nadh}_{\mathrm{z18\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_nadh}} + \mathrm{nadh}_{\mathrm{z18\_cell}}} \cdot \mathrm{o2}_{\mathrm{z18\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z18\_cell}}} \cdot \mathrm{adp}_{\mathrm{z18\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_adp}} + \mathrm{adp}_{\mathrm{z18\_cell}}} \cdot \mathopen{}\left(1 - \mathrm{WI}_{\mathrm{ox}} \cdot s_{\mathrm{wi}}\right) \\[1ex]
v_{\mathrm{ROSP\_z18}} &= \frac{\frac{\mathrm{M18}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z18}} \cdot V_{\mathrm{cell\_z18}} \cdot \mathrm{ROSP}_{\mathrm{Vmax}} \cdot \mathrm{nadh}_{\mathrm{z18\_cell}}}{\mathrm{ROSP}_{\mathrm{Km\_nadh}} + \mathrm{nadh}_{\mathrm{z18\_cell}}} \cdot \mathrm{o2}_{\mathrm{z18\_cell}}}{\mathrm{ROSP}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z18\_cell}}} \cdot s_{\mathrm{hyp\_z18}} \cdot s_{\mathrm{sig\_z18}} \\[1ex]
v_{\mathrm{ROSDETOX\_z18}} &= \frac{\mathrm{M18}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z18}} \cdot V_{\mathrm{cell\_z18}} \cdot \mathrm{ROSDETOX}_{\mathrm{k}} \cdot \mathrm{gsh}_{\mathrm{z18\_cell}} \cdot \mathrm{ros}_{\mathrm{z18\_cell}}}{\mathrm{ROSDETOX}_{\mathrm{Km\_ros}} + \mathrm{ros}_{\mathrm{z18\_cell}}} \\[1ex]
v_{\mathrm{GR\_z18}} &= \frac{\mathrm{M18}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z18}} \cdot V_{\mathrm{cell\_z18}} \cdot \mathrm{GR}_{\mathrm{k}} \cdot \mathrm{gssg}_{\mathrm{z18\_cell}} \cdot \mathrm{nadph}_{\mathrm{z18\_cell}}}{\mathrm{GR}_{\mathrm{Km\_nadph}} + \mathrm{nadph}_{\mathrm{z18\_cell}}} \\[1ex]
v_{\mathrm{PPP\_z18}} &= \frac{\frac{\mathrm{M18}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z18}} \cdot V_{\mathrm{cell\_z18}} \cdot \mathrm{PPP}_{\mathrm{Vmax}} \cdot \mathrm{glc}_{\mathrm{z18\_cell}}}{\mathrm{PPP}_{\mathrm{Km\_glc}} + \mathrm{glc}_{\mathrm{z18\_cell}}} \cdot \mathrm{nadp}_{\mathrm{z18\_cell}}}{\mathrm{PPP}_{\mathrm{Km\_nadp}} + \mathrm{nadp}_{\mathrm{z18\_cell}}} \\[1ex]
v_{\mathrm{ALTD\_z18}} &= v_{\mathrm{nec\_z18}} \cdot \mathrm{alt}_{\mathrm{z18\_cell}} \cdot V_{\mathrm{cell\_z18}} \\[1ex]
v_{\mathrm{ALTR\_z18}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{alt}_{\mathrm{z18\_dead}} \cdot V_{\mathrm{cell\_z18}} \\[1ex]
v_{\mathrm{ASTD\_z18}} &= v_{\mathrm{nec\_z18}} \cdot \mathrm{ast}_{\mathrm{z18\_cell}} \cdot V_{\mathrm{cell\_z18}} \\[1ex]
v_{\mathrm{ASTR\_z18}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{ast}_{\mathrm{z18\_dead}} \cdot V_{\mathrm{cell\_z18}} \\[1ex]
v_{\mathrm{LDHD\_z18}} &= v_{\mathrm{nec\_z18}} \cdot \mathrm{ldh}_{\mathrm{z18\_cell}} \cdot V_{\mathrm{cell\_z18}} \\[1ex]
v_{\mathrm{LDHR\_z18}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{ldh}_{\mathrm{z18\_dead}} \cdot V_{\mathrm{cell\_z18}} \\[1ex]
v_{\mathrm{KD\_z18}} &= v_{\mathrm{nec\_z18}} \cdot k_{\mathrm{z18\_cell}} \cdot V_{\mathrm{cell\_z18}} \\[1ex]
v_{\mathrm{KR\_z18}} &= \mathrm{KR}_{\mathrm{k}} \cdot k_{\mathrm{z18\_dead}} \cdot V_{\mathrm{cell\_z18}} \\[1ex]
v_{\mathrm{NTCP\_z18}} &= \frac{\mathrm{M18}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z18}} \cdot V_{\mathrm{cell\_z18}} \cdot \mathrm{NTCP}_{\mathrm{Vmax}} \cdot \mathrm{tca}_{\mathrm{vas\_z18}}}{\mathrm{NTCP}_{\mathrm{Km}} + \mathrm{tca}_{\mathrm{vas\_z18}}} \\[1ex]
v_{\mathrm{BSEP\_z18}} &= \frac{\frac{\mathrm{M18}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z18}} \cdot V_{\mathrm{cell\_z18}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z18\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z18\_cell}}} \cdot \mathrm{atp}_{\mathrm{z18\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z18\_cell}}} \\[1ex]
v_{\mathrm{REP\_z18}} &= \frac{f_{\mathrm{alive\_z18}} \cdot V_{\mathrm{cell\_z18}} \cdot \mathrm{M18}_{\mathrm{\_f\_T}} \cdot \mathrm{REP}_{\mathrm{Vmax}} \cdot \mathrm{rep}_{\mathrm{z18}} \cdot \mathrm{atp}_{\mathrm{z18\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z18\_cell}}} \\[1ex]
v_{\mathrm{SDH\_z18}} &= \frac{\mathrm{M18}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z18}} \cdot V_{\mathrm{cell\_z18}} \cdot \mathrm{SDH}_{\mathrm{k}} \cdot \mathrm{suc}_{\mathrm{z18\_cell}} \cdot \mathrm{o2}_{\mathrm{z18\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z18\_cell}}} \\[1ex]
v_{\mathrm{RET\_z18}} &= \frac{\mathrm{RET}_{\mathrm{f}} \cdot \mathrm{M18}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z18}} \cdot V_{\mathrm{cell\_z18}} \cdot \mathrm{SDH}_{\mathrm{k}} \cdot \mathrm{suc}_{\mathrm{z18\_cell}} \cdot \mathrm{o2}_{\mathrm{z18\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z18\_cell}}} \\[1ex]
v_{\mathrm{FAO\_z18}} &= \frac{\frac{\mathrm{M18}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z18}} \cdot V_{\mathrm{cell\_z18}} \cdot \mathrm{FAO}_{\mathrm{Vmax}} \cdot \mathrm{fa}_{\mathrm{z18\_cell}}}{\mathrm{FAO}_{\mathrm{Km\_fa}} + \mathrm{fa}_{\mathrm{z18\_cell}}} \cdot \mathrm{nad}_{\mathrm{z18\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z18\_cell}}} \\[1ex]
v_{\mathrm{DAMPR\_z18}} &= \mathrm{M18}_{\mathrm{\_f\_T}} \cdot V_{\mathrm{cell\_z18}} \cdot \mathrm{HMGB1X}_{\mathrm{k}} \cdot \mathrm{hmgb1c}_{\mathrm{z18\_cell}} \\[1ex]
v_{\mathrm{DAMPD\_z18}} &= v_{\mathrm{nec\_z18}} \cdot f_{\mathrm{alive\_z18}} \cdot \mathrm{DAMP}_{\mathrm{content}} \cdot V_{\mathrm{cell\_z18}} \\[1ex]
v_{\mathrm{HMGB1R\_z18}} &= \mathrm{M18}_{\mathrm{\_f\_T}} \cdot V_{\mathrm{cell\_z18}} \cdot \mathrm{HMGB1R}_{\mathrm{k}} \cdot \mathrm{hmgb1}_{\mathrm{z18\_cell}} \cdot \mathopen{}\left(1 - \mathopen{}\left(1 - s_{\mathrm{hyp\_z18}}\right) \cdot \mathopen{}\left(1 - \frac{\mathrm{ros}_{\mathrm{z18\_cell}}}{\mathrm{HMGB1R}_{\mathrm{Km\_ros}} + \mathrm{ros}_{\mathrm{z18\_cell}}}\right)\right) \\[1ex]
v_{\mathrm{HMGB1D\_z18}} &= v_{\mathrm{nec\_z18}} \cdot \mathrm{hmgb1}_{\mathrm{z18\_cell}} \cdot V_{\mathrm{cell\_z18}} \\[1ex]
v_{\mathrm{HMGB1CD\_z18}} &= v_{\mathrm{nec\_z18}} \cdot \mathrm{hmgb1c}_{\mathrm{z18\_cell}} \cdot V_{\mathrm{cell\_z18}} \\[1ex]
v_{\mathrm{BUF\_z19}} &= V_{\mathrm{vas\_z19}} \cdot k_{\mathrm{co2}} \cdot \mathopen{}\left(\frac{h_{\mathrm{vas\_z19}} \cdot \mathrm{hco3}_{\mathrm{vas\_z19}}}{\mathrm{Ka}_{\mathrm{hco3}}} - \mathrm{co2}_{\mathrm{vas\_z19}}\right) \\[1ex]
v_{\mathrm{GLCIM\_z19}} &= \frac{\frac{\mathrm{M19}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z19}} \cdot V_{\mathrm{cell\_z19}} \cdot \mathrm{GLCIM}_{\mathrm{Vmax}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}} \cdot \mathopen{}\left(\mathrm{glc}_{\mathrm{vas\_z19}} - \mathrm{glc}_{\mathrm{z19\_cell}}\right)}{1 + \frac{\mathrm{glc}_{\mathrm{vas\_z19}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}} + \frac{\mathrm{glc}_{\mathrm{z19\_cell}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}}} \\[1ex]
v_{\mathrm{O2IM\_z19}} &= V_{\mathrm{cell\_z19}} \cdot \mathrm{PS}_{\mathrm{O2}} \cdot f_{\mathrm{D\_o2}} \cdot \mathopen{}\left(K_{\mathrm{O2}} \cdot \mathrm{o2}_{\mathrm{vas\_z19}} - \mathrm{o2}_{\mathrm{z19\_cell}}\right) \\[1ex]
v_{\mathrm{LACEX\_z19}} &= \frac{\frac{\mathrm{M19}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z19}} \cdot V_{\mathrm{cell\_z19}} \cdot \mathrm{LACEX}_{\mathrm{Vmax}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}} \cdot \mathopen{}\left(\mathrm{lac}_{\mathrm{z19\_cell}} - \frac{\mathrm{lac}_{\mathrm{vas\_z19}} \cdot h_{\mathrm{vas\_z19}}}{\mathrm{LACEX}_{\mathrm{h\_cell}}}\right)}{1 + \frac{\mathrm{lac}_{\mathrm{z19\_cell}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}} + \frac{\mathrm{lac}_{\mathrm{vas\_z19}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}}} \\[1ex]
v_{\mathrm{GLGP\_z19}} &= \frac{\mathrm{M19}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z19}} \cdot V_{\mathrm{cell\_z19}} \cdot \mathrm{GLGP}_{\mathrm{Vmax}} \cdot \mathrm{glyc}_{\mathrm{z19\_cell}}}{\mathrm{GLGP}_{\mathrm{Km\_glyc}} + \mathrm{glyc}_{\mathrm{z19\_cell}}} \\[1ex]
v_{\mathrm{GLC2PYR\_z19}} &= \frac{\frac{\frac{\frac{\mathrm{M19}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z19}} \cdot V_{\mathrm{cell\_z19}} \cdot \mathrm{GLC2PYR}_{\mathrm{Vmax}} \cdot \mathrm{glc}_{\mathrm{z19\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_glc}} + \mathrm{glc}_{\mathrm{z19\_cell}}} \cdot \mathrm{adp}_{\mathrm{z19\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_adp}} + \mathrm{adp}_{\mathrm{z19\_cell}}} \cdot \mathrm{nad}_{\mathrm{z19\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z19\_cell}}} \cdot 1}{1 + \mathopen{}\left(\frac{\mathopen{}\left| \mathrm{atp}_{\mathrm{z19\_cell}} \right|}{\mathrm{GLC2PYR}_{\mathrm{Ki\_atp}}}\right)^{\mathrm{GLC2PYR}_{\mathrm{n\_atp}}}} \\[1ex]
v_{\mathrm{LDH\_z19}} &= \frac{\frac{\mathrm{M19}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z19}} \cdot V_{\mathrm{cell\_z19}} \cdot \mathrm{LDH}_{\mathrm{Vmax}}}{\mathrm{LDH}_{\mathrm{Km\_pyr}} \cdot \mathrm{LDH}_{\mathrm{Km\_nadh}}} \cdot \mathopen{}\left(\mathrm{pyr}_{\mathrm{z19\_cell}} \cdot \mathrm{nadh}_{\mathrm{z19\_cell}} - \frac{\mathrm{lac}_{\mathrm{z19\_cell}} \cdot \mathrm{nad}_{\mathrm{z19\_cell}}}{\mathrm{LDH}_{\mathrm{Keq}}}\right)}{\mathopen{}\left(1 + \frac{\mathrm{pyr}_{\mathrm{z19\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_pyr}}} + \frac{\mathrm{lac}_{\mathrm{z19\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_lac}}}\right) \cdot \mathopen{}\left(1 + \frac{\mathrm{nadh}_{\mathrm{z19\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_nadh}}} + \frac{\mathrm{nad}_{\mathrm{z19\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_nad}}}\right)} \\[1ex]
v_{\mathrm{ATPU\_z19}} &= \frac{\mathrm{M19}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z19}} \cdot V_{\mathrm{cell\_z19}} \cdot \mathrm{ATPU}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z19\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z19\_cell}}} \\[1ex]
v_{\mathrm{TCA\_z19}} &= \frac{\frac{\mathrm{M19}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z19}} \cdot V_{\mathrm{cell\_z19}} \cdot \mathrm{TCA}_{\mathrm{Vmax}} \cdot \mathrm{pyr}_{\mathrm{z19\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_pyr}} + \mathrm{pyr}_{\mathrm{z19\_cell}}} \cdot \mathrm{nad}_{\mathrm{z19\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z19\_cell}}} \cdot \mathopen{}\left(1 - \mathrm{WI}_{\mathrm{ox}} \cdot s_{\mathrm{wi}}\right) \\[1ex]
v_{\mathrm{OXPHOS\_z19}} &= \frac{\frac{\frac{\mathrm{M19}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z19}} \cdot V_{\mathrm{cell\_z19}} \cdot \mathrm{OXPHOS}_{\mathrm{Vmax}} \cdot \mathrm{nadh}_{\mathrm{z19\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_nadh}} + \mathrm{nadh}_{\mathrm{z19\_cell}}} \cdot \mathrm{o2}_{\mathrm{z19\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z19\_cell}}} \cdot \mathrm{adp}_{\mathrm{z19\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_adp}} + \mathrm{adp}_{\mathrm{z19\_cell}}} \cdot \mathopen{}\left(1 - \mathrm{WI}_{\mathrm{ox}} \cdot s_{\mathrm{wi}}\right) \\[1ex]
v_{\mathrm{ROSP\_z19}} &= \frac{\frac{\mathrm{M19}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z19}} \cdot V_{\mathrm{cell\_z19}} \cdot \mathrm{ROSP}_{\mathrm{Vmax}} \cdot \mathrm{nadh}_{\mathrm{z19\_cell}}}{\mathrm{ROSP}_{\mathrm{Km\_nadh}} + \mathrm{nadh}_{\mathrm{z19\_cell}}} \cdot \mathrm{o2}_{\mathrm{z19\_cell}}}{\mathrm{ROSP}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z19\_cell}}} \cdot s_{\mathrm{hyp\_z19}} \cdot s_{\mathrm{sig\_z19}} \\[1ex]
v_{\mathrm{ROSDETOX\_z19}} &= \frac{\mathrm{M19}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z19}} \cdot V_{\mathrm{cell\_z19}} \cdot \mathrm{ROSDETOX}_{\mathrm{k}} \cdot \mathrm{gsh}_{\mathrm{z19\_cell}} \cdot \mathrm{ros}_{\mathrm{z19\_cell}}}{\mathrm{ROSDETOX}_{\mathrm{Km\_ros}} + \mathrm{ros}_{\mathrm{z19\_cell}}} \\[1ex]
v_{\mathrm{GR\_z19}} &= \frac{\mathrm{M19}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z19}} \cdot V_{\mathrm{cell\_z19}} \cdot \mathrm{GR}_{\mathrm{k}} \cdot \mathrm{gssg}_{\mathrm{z19\_cell}} \cdot \mathrm{nadph}_{\mathrm{z19\_cell}}}{\mathrm{GR}_{\mathrm{Km\_nadph}} + \mathrm{nadph}_{\mathrm{z19\_cell}}} \\[1ex]
v_{\mathrm{PPP\_z19}} &= \frac{\frac{\mathrm{M19}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z19}} \cdot V_{\mathrm{cell\_z19}} \cdot \mathrm{PPP}_{\mathrm{Vmax}} \cdot \mathrm{glc}_{\mathrm{z19\_cell}}}{\mathrm{PPP}_{\mathrm{Km\_glc}} + \mathrm{glc}_{\mathrm{z19\_cell}}} \cdot \mathrm{nadp}_{\mathrm{z19\_cell}}}{\mathrm{PPP}_{\mathrm{Km\_nadp}} + \mathrm{nadp}_{\mathrm{z19\_cell}}} \\[1ex]
v_{\mathrm{ALTD\_z19}} &= v_{\mathrm{nec\_z19}} \cdot \mathrm{alt}_{\mathrm{z19\_cell}} \cdot V_{\mathrm{cell\_z19}} \\[1ex]
v_{\mathrm{ALTR\_z19}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{alt}_{\mathrm{z19\_dead}} \cdot V_{\mathrm{cell\_z19}} \\[1ex]
v_{\mathrm{ASTD\_z19}} &= v_{\mathrm{nec\_z19}} \cdot \mathrm{ast}_{\mathrm{z19\_cell}} \cdot V_{\mathrm{cell\_z19}} \\[1ex]
v_{\mathrm{ASTR\_z19}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{ast}_{\mathrm{z19\_dead}} \cdot V_{\mathrm{cell\_z19}} \\[1ex]
v_{\mathrm{LDHD\_z19}} &= v_{\mathrm{nec\_z19}} \cdot \mathrm{ldh}_{\mathrm{z19\_cell}} \cdot V_{\mathrm{cell\_z19}} \\[1ex]
v_{\mathrm{LDHR\_z19}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{ldh}_{\mathrm{z19\_dead}} \cdot V_{\mathrm{cell\_z19}} \\[1ex]
v_{\mathrm{KD\_z19}} &= v_{\mathrm{nec\_z19}} \cdot k_{\mathrm{z19\_cell}} \cdot V_{\mathrm{cell\_z19}} \\[1ex]
v_{\mathrm{KR\_z19}} &= \mathrm{KR}_{\mathrm{k}} \cdot k_{\mathrm{z19\_dead}} \cdot V_{\mathrm{cell\_z19}} \\[1ex]
v_{\mathrm{NTCP\_z19}} &= \frac{\mathrm{M19}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z19}} \cdot V_{\mathrm{cell\_z19}} \cdot \mathrm{NTCP}_{\mathrm{Vmax}} \cdot \mathrm{tca}_{\mathrm{vas\_z19}}}{\mathrm{NTCP}_{\mathrm{Km}} + \mathrm{tca}_{\mathrm{vas\_z19}}} \\[1ex]
v_{\mathrm{BSEP\_z19}} &= \frac{\frac{\mathrm{M19}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z19}} \cdot V_{\mathrm{cell\_z19}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z19\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z19\_cell}}} \cdot \mathrm{atp}_{\mathrm{z19\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z19\_cell}}} \\[1ex]
v_{\mathrm{REP\_z19}} &= \frac{f_{\mathrm{alive\_z19}} \cdot V_{\mathrm{cell\_z19}} \cdot \mathrm{M19}_{\mathrm{\_f\_T}} \cdot \mathrm{REP}_{\mathrm{Vmax}} \cdot \mathrm{rep}_{\mathrm{z19}} \cdot \mathrm{atp}_{\mathrm{z19\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z19\_cell}}} \\[1ex]
v_{\mathrm{SDH\_z19}} &= \frac{\mathrm{M19}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z19}} \cdot V_{\mathrm{cell\_z19}} \cdot \mathrm{SDH}_{\mathrm{k}} \cdot \mathrm{suc}_{\mathrm{z19\_cell}} \cdot \mathrm{o2}_{\mathrm{z19\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z19\_cell}}} \\[1ex]
v_{\mathrm{RET\_z19}} &= \frac{\mathrm{RET}_{\mathrm{f}} \cdot \mathrm{M19}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z19}} \cdot V_{\mathrm{cell\_z19}} \cdot \mathrm{SDH}_{\mathrm{k}} \cdot \mathrm{suc}_{\mathrm{z19\_cell}} \cdot \mathrm{o2}_{\mathrm{z19\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z19\_cell}}} \\[1ex]
v_{\mathrm{FAO\_z19}} &= \frac{\frac{\mathrm{M19}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z19}} \cdot V_{\mathrm{cell\_z19}} \cdot \mathrm{FAO}_{\mathrm{Vmax}} \cdot \mathrm{fa}_{\mathrm{z19\_cell}}}{\mathrm{FAO}_{\mathrm{Km\_fa}} + \mathrm{fa}_{\mathrm{z19\_cell}}} \cdot \mathrm{nad}_{\mathrm{z19\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z19\_cell}}} \\[1ex]
v_{\mathrm{DAMPR\_z19}} &= \mathrm{M19}_{\mathrm{\_f\_T}} \cdot V_{\mathrm{cell\_z19}} \cdot \mathrm{HMGB1X}_{\mathrm{k}} \cdot \mathrm{hmgb1c}_{\mathrm{z19\_cell}} \\[1ex]
v_{\mathrm{DAMPD\_z19}} &= v_{\mathrm{nec\_z19}} \cdot f_{\mathrm{alive\_z19}} \cdot \mathrm{DAMP}_{\mathrm{content}} \cdot V_{\mathrm{cell\_z19}} \\[1ex]
v_{\mathrm{HMGB1R\_z19}} &= \mathrm{M19}_{\mathrm{\_f\_T}} \cdot V_{\mathrm{cell\_z19}} \cdot \mathrm{HMGB1R}_{\mathrm{k}} \cdot \mathrm{hmgb1}_{\mathrm{z19\_cell}} \cdot \mathopen{}\left(1 - \mathopen{}\left(1 - s_{\mathrm{hyp\_z19}}\right) \cdot \mathopen{}\left(1 - \frac{\mathrm{ros}_{\mathrm{z19\_cell}}}{\mathrm{HMGB1R}_{\mathrm{Km\_ros}} + \mathrm{ros}_{\mathrm{z19\_cell}}}\right)\right) \\[1ex]
v_{\mathrm{HMGB1D\_z19}} &= v_{\mathrm{nec\_z19}} \cdot \mathrm{hmgb1}_{\mathrm{z19\_cell}} \cdot V_{\mathrm{cell\_z19}} \\[1ex]
v_{\mathrm{HMGB1CD\_z19}} &= v_{\mathrm{nec\_z19}} \cdot \mathrm{hmgb1c}_{\mathrm{z19\_cell}} \cdot V_{\mathrm{cell\_z19}} \\[1ex]
v_{\mathrm{BUF\_z20}} &= V_{\mathrm{vas\_z20}} \cdot k_{\mathrm{co2}} \cdot \mathopen{}\left(\frac{h_{\mathrm{vas\_z20}} \cdot \mathrm{hco3}_{\mathrm{vas\_z20}}}{\mathrm{Ka}_{\mathrm{hco3}}} - \mathrm{co2}_{\mathrm{vas\_z20}}\right) \\[1ex]
v_{\mathrm{GLCIM\_z20}} &= \frac{\frac{\mathrm{M20}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z20}} \cdot V_{\mathrm{cell\_z20}} \cdot \mathrm{GLCIM}_{\mathrm{Vmax}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}} \cdot \mathopen{}\left(\mathrm{glc}_{\mathrm{vas\_z20}} - \mathrm{glc}_{\mathrm{z20\_cell}}\right)}{1 + \frac{\mathrm{glc}_{\mathrm{vas\_z20}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}} + \frac{\mathrm{glc}_{\mathrm{z20\_cell}}}{\mathrm{GLCIM}_{\mathrm{Km\_glc}}}} \\[1ex]
v_{\mathrm{O2IM\_z20}} &= V_{\mathrm{cell\_z20}} \cdot \mathrm{PS}_{\mathrm{O2}} \cdot f_{\mathrm{D\_o2}} \cdot \mathopen{}\left(K_{\mathrm{O2}} \cdot \mathrm{o2}_{\mathrm{vas\_z20}} - \mathrm{o2}_{\mathrm{z20\_cell}}\right) \\[1ex]
v_{\mathrm{LACEX\_z20}} &= \frac{\frac{\mathrm{M20}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z20}} \cdot V_{\mathrm{cell\_z20}} \cdot \mathrm{LACEX}_{\mathrm{Vmax}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}} \cdot \mathopen{}\left(\mathrm{lac}_{\mathrm{z20\_cell}} - \frac{\mathrm{lac}_{\mathrm{vas\_z20}} \cdot h_{\mathrm{vas\_z20}}}{\mathrm{LACEX}_{\mathrm{h\_cell}}}\right)}{1 + \frac{\mathrm{lac}_{\mathrm{z20\_cell}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}} + \frac{\mathrm{lac}_{\mathrm{vas\_z20}}}{\mathrm{LACEX}_{\mathrm{Km\_lac}}}} \\[1ex]
v_{\mathrm{GLGP\_z20}} &= \frac{\mathrm{M20}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z20}} \cdot V_{\mathrm{cell\_z20}} \cdot \mathrm{GLGP}_{\mathrm{Vmax}} \cdot \mathrm{glyc}_{\mathrm{z20\_cell}}}{\mathrm{GLGP}_{\mathrm{Km\_glyc}} + \mathrm{glyc}_{\mathrm{z20\_cell}}} \\[1ex]
v_{\mathrm{GLC2PYR\_z20}} &= \frac{\frac{\frac{\frac{\mathrm{M20}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z20}} \cdot V_{\mathrm{cell\_z20}} \cdot \mathrm{GLC2PYR}_{\mathrm{Vmax}} \cdot \mathrm{glc}_{\mathrm{z20\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_glc}} + \mathrm{glc}_{\mathrm{z20\_cell}}} \cdot \mathrm{adp}_{\mathrm{z20\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_adp}} + \mathrm{adp}_{\mathrm{z20\_cell}}} \cdot \mathrm{nad}_{\mathrm{z20\_cell}}}{\mathrm{GLC2PYR}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z20\_cell}}} \cdot 1}{1 + \mathopen{}\left(\frac{\mathopen{}\left| \mathrm{atp}_{\mathrm{z20\_cell}} \right|}{\mathrm{GLC2PYR}_{\mathrm{Ki\_atp}}}\right)^{\mathrm{GLC2PYR}_{\mathrm{n\_atp}}}} \\[1ex]
v_{\mathrm{LDH\_z20}} &= \frac{\frac{\mathrm{M20}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z20}} \cdot V_{\mathrm{cell\_z20}} \cdot \mathrm{LDH}_{\mathrm{Vmax}}}{\mathrm{LDH}_{\mathrm{Km\_pyr}} \cdot \mathrm{LDH}_{\mathrm{Km\_nadh}}} \cdot \mathopen{}\left(\mathrm{pyr}_{\mathrm{z20\_cell}} \cdot \mathrm{nadh}_{\mathrm{z20\_cell}} - \frac{\mathrm{lac}_{\mathrm{z20\_cell}} \cdot \mathrm{nad}_{\mathrm{z20\_cell}}}{\mathrm{LDH}_{\mathrm{Keq}}}\right)}{\mathopen{}\left(1 + \frac{\mathrm{pyr}_{\mathrm{z20\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_pyr}}} + \frac{\mathrm{lac}_{\mathrm{z20\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_lac}}}\right) \cdot \mathopen{}\left(1 + \frac{\mathrm{nadh}_{\mathrm{z20\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_nadh}}} + \frac{\mathrm{nad}_{\mathrm{z20\_cell}}}{\mathrm{LDH}_{\mathrm{Km\_nad}}}\right)} \\[1ex]
v_{\mathrm{ATPU\_z20}} &= \frac{\mathrm{M20}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z20}} \cdot V_{\mathrm{cell\_z20}} \cdot \mathrm{ATPU}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z20\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z20\_cell}}} \\[1ex]
v_{\mathrm{TCA\_z20}} &= \frac{\frac{\mathrm{M20}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z20}} \cdot V_{\mathrm{cell\_z20}} \cdot \mathrm{TCA}_{\mathrm{Vmax}} \cdot \mathrm{pyr}_{\mathrm{z20\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_pyr}} + \mathrm{pyr}_{\mathrm{z20\_cell}}} \cdot \mathrm{nad}_{\mathrm{z20\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z20\_cell}}} \cdot \mathopen{}\left(1 - \mathrm{WI}_{\mathrm{ox}} \cdot s_{\mathrm{wi}}\right) \\[1ex]
v_{\mathrm{OXPHOS\_z20}} &= \frac{\frac{\frac{\mathrm{M20}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z20}} \cdot V_{\mathrm{cell\_z20}} \cdot \mathrm{OXPHOS}_{\mathrm{Vmax}} \cdot \mathrm{nadh}_{\mathrm{z20\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_nadh}} + \mathrm{nadh}_{\mathrm{z20\_cell}}} \cdot \mathrm{o2}_{\mathrm{z20\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z20\_cell}}} \cdot \mathrm{adp}_{\mathrm{z20\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_adp}} + \mathrm{adp}_{\mathrm{z20\_cell}}} \cdot \mathopen{}\left(1 - \mathrm{WI}_{\mathrm{ox}} \cdot s_{\mathrm{wi}}\right) \\[1ex]
v_{\mathrm{ROSP\_z20}} &= \frac{\frac{\mathrm{M20}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z20}} \cdot V_{\mathrm{cell\_z20}} \cdot \mathrm{ROSP}_{\mathrm{Vmax}} \cdot \mathrm{nadh}_{\mathrm{z20\_cell}}}{\mathrm{ROSP}_{\mathrm{Km\_nadh}} + \mathrm{nadh}_{\mathrm{z20\_cell}}} \cdot \mathrm{o2}_{\mathrm{z20\_cell}}}{\mathrm{ROSP}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z20\_cell}}} \cdot s_{\mathrm{hyp\_z20}} \cdot s_{\mathrm{sig\_z20}} \\[1ex]
v_{\mathrm{ROSDETOX\_z20}} &= \frac{\mathrm{M20}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z20}} \cdot V_{\mathrm{cell\_z20}} \cdot \mathrm{ROSDETOX}_{\mathrm{k}} \cdot \mathrm{gsh}_{\mathrm{z20\_cell}} \cdot \mathrm{ros}_{\mathrm{z20\_cell}}}{\mathrm{ROSDETOX}_{\mathrm{Km\_ros}} + \mathrm{ros}_{\mathrm{z20\_cell}}} \\[1ex]
v_{\mathrm{GR\_z20}} &= \frac{\mathrm{M20}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z20}} \cdot V_{\mathrm{cell\_z20}} \cdot \mathrm{GR}_{\mathrm{k}} \cdot \mathrm{gssg}_{\mathrm{z20\_cell}} \cdot \mathrm{nadph}_{\mathrm{z20\_cell}}}{\mathrm{GR}_{\mathrm{Km\_nadph}} + \mathrm{nadph}_{\mathrm{z20\_cell}}} \\[1ex]
v_{\mathrm{PPP\_z20}} &= \frac{\frac{\mathrm{M20}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z20}} \cdot V_{\mathrm{cell\_z20}} \cdot \mathrm{PPP}_{\mathrm{Vmax}} \cdot \mathrm{glc}_{\mathrm{z20\_cell}}}{\mathrm{PPP}_{\mathrm{Km\_glc}} + \mathrm{glc}_{\mathrm{z20\_cell}}} \cdot \mathrm{nadp}_{\mathrm{z20\_cell}}}{\mathrm{PPP}_{\mathrm{Km\_nadp}} + \mathrm{nadp}_{\mathrm{z20\_cell}}} \\[1ex]
v_{\mathrm{ALTD\_z20}} &= v_{\mathrm{nec\_z20}} \cdot \mathrm{alt}_{\mathrm{z20\_cell}} \cdot V_{\mathrm{cell\_z20}} \\[1ex]
v_{\mathrm{ALTR\_z20}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{alt}_{\mathrm{z20\_dead}} \cdot V_{\mathrm{cell\_z20}} \\[1ex]
v_{\mathrm{ASTD\_z20}} &= v_{\mathrm{nec\_z20}} \cdot \mathrm{ast}_{\mathrm{z20\_cell}} \cdot V_{\mathrm{cell\_z20}} \\[1ex]
v_{\mathrm{ASTR\_z20}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{ast}_{\mathrm{z20\_dead}} \cdot V_{\mathrm{cell\_z20}} \\[1ex]
v_{\mathrm{LDHD\_z20}} &= v_{\mathrm{nec\_z20}} \cdot \mathrm{ldh}_{\mathrm{z20\_cell}} \cdot V_{\mathrm{cell\_z20}} \\[1ex]
v_{\mathrm{LDHR\_z20}} &= \mathrm{PROTEINR}_{\mathrm{k}} \cdot \mathrm{ldh}_{\mathrm{z20\_dead}} \cdot V_{\mathrm{cell\_z20}} \\[1ex]
v_{\mathrm{KD\_z20}} &= v_{\mathrm{nec\_z20}} \cdot k_{\mathrm{z20\_cell}} \cdot V_{\mathrm{cell\_z20}} \\[1ex]
v_{\mathrm{KR\_z20}} &= \mathrm{KR}_{\mathrm{k}} \cdot k_{\mathrm{z20\_dead}} \cdot V_{\mathrm{cell\_z20}} \\[1ex]
v_{\mathrm{NTCP\_z20}} &= \frac{\mathrm{M20}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z20}} \cdot V_{\mathrm{cell\_z20}} \cdot \mathrm{NTCP}_{\mathrm{Vmax}} \cdot \mathrm{tca}_{\mathrm{vas\_z20}}}{\mathrm{NTCP}_{\mathrm{Km}} + \mathrm{tca}_{\mathrm{vas\_z20}}} \\[1ex]
v_{\mathrm{BSEP\_z20}} &= \frac{\frac{\mathrm{M20}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z20}} \cdot V_{\mathrm{cell\_z20}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z20\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z20\_cell}}} \cdot \mathrm{atp}_{\mathrm{z20\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z20\_cell}}} \\[1ex]
v_{\mathrm{REP\_z20}} &= \frac{f_{\mathrm{alive\_z20}} \cdot V_{\mathrm{cell\_z20}} \cdot \mathrm{M20}_{\mathrm{\_f\_T}} \cdot \mathrm{REP}_{\mathrm{Vmax}} \cdot \mathrm{rep}_{\mathrm{z20}} \cdot \mathrm{atp}_{\mathrm{z20\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z20\_cell}}} \\[1ex]
v_{\mathrm{SDH\_z20}} &= \frac{\mathrm{M20}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z20}} \cdot V_{\mathrm{cell\_z20}} \cdot \mathrm{SDH}_{\mathrm{k}} \cdot \mathrm{suc}_{\mathrm{z20\_cell}} \cdot \mathrm{o2}_{\mathrm{z20\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z20\_cell}}} \\[1ex]
v_{\mathrm{RET\_z20}} &= \frac{\mathrm{RET}_{\mathrm{f}} \cdot \mathrm{M20}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z20}} \cdot V_{\mathrm{cell\_z20}} \cdot \mathrm{SDH}_{\mathrm{k}} \cdot \mathrm{suc}_{\mathrm{z20\_cell}} \cdot \mathrm{o2}_{\mathrm{z20\_cell}}}{\mathrm{OXPHOS}_{\mathrm{Km\_o2}} + \mathrm{o2}_{\mathrm{z20\_cell}}} \\[1ex]
v_{\mathrm{FAO\_z20}} &= \frac{\frac{\mathrm{M20}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z20}} \cdot V_{\mathrm{cell\_z20}} \cdot \mathrm{FAO}_{\mathrm{Vmax}} \cdot \mathrm{fa}_{\mathrm{z20\_cell}}}{\mathrm{FAO}_{\mathrm{Km\_fa}} + \mathrm{fa}_{\mathrm{z20\_cell}}} \cdot \mathrm{nad}_{\mathrm{z20\_cell}}}{\mathrm{TCA}_{\mathrm{Km\_nad}} + \mathrm{nad}_{\mathrm{z20\_cell}}} \\[1ex]
v_{\mathrm{DAMPR\_z20}} &= \mathrm{M20}_{\mathrm{\_f\_T}} \cdot V_{\mathrm{cell\_z20}} \cdot \mathrm{HMGB1X}_{\mathrm{k}} \cdot \mathrm{hmgb1c}_{\mathrm{z20\_cell}} \\[1ex]
v_{\mathrm{DAMPD\_z20}} &= v_{\mathrm{nec\_z20}} \cdot f_{\mathrm{alive\_z20}} \cdot \mathrm{DAMP}_{\mathrm{content}} \cdot V_{\mathrm{cell\_z20}} \\[1ex]
v_{\mathrm{HMGB1R\_z20}} &= \mathrm{M20}_{\mathrm{\_f\_T}} \cdot V_{\mathrm{cell\_z20}} \cdot \mathrm{HMGB1R}_{\mathrm{k}} \cdot \mathrm{hmgb1}_{\mathrm{z20\_cell}} \cdot \mathopen{}\left(1 - \mathopen{}\left(1 - s_{\mathrm{hyp\_z20}}\right) \cdot \mathopen{}\left(1 - \frac{\mathrm{ros}_{\mathrm{z20\_cell}}}{\mathrm{HMGB1R}_{\mathrm{Km\_ros}} + \mathrm{ros}_{\mathrm{z20\_cell}}}\right)\right) \\[1ex]
v_{\mathrm{HMGB1D\_z20}} &= v_{\mathrm{nec\_z20}} \cdot \mathrm{hmgb1}_{\mathrm{z20\_cell}} \cdot V_{\mathrm{cell\_z20}} \\[1ex]
v_{\mathrm{HMGB1CD\_z20}} &= v_{\mathrm{nec\_z20}} \cdot \mathrm{hmgb1c}_{\mathrm{z20\_cell}} \cdot V_{\mathrm{cell\_z20}}
\end{aligned}
$$

## ODE system

The states change in time with the rates of the reactions and the rate rules:

$$
\begin{aligned}
\frac{\mathrm{d} \,\mathrm{glc}_{\mathrm{res}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{FLOW\_glc\_res\_in}} + v_{\mathrm{FLOW\_glc\_out\_res}}}{V_{\mathrm{res}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{o2}_{\mathrm{res}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{FLOW\_o2\_res\_in}} + v_{\mathrm{FLOW\_o2\_out\_res}} - v_{\mathrm{HBEX\_res}}}{V_{\mathrm{res}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{lac}_{\mathrm{res}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{FLOW\_lac\_res\_in}} + v_{\mathrm{FLOW\_lac\_out\_res}}}{V_{\mathrm{res}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{co2}_{\mathrm{res}}}{\mathrm{d} t} &= \frac{v_{\mathrm{BUF\_res}} - v_{\mathrm{FLOW\_co2\_res\_in}} + v_{\mathrm{FLOW\_co2\_out\_res}}}{V_{\mathrm{res}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hco3}_{\mathrm{res}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{BUF\_res}} - v_{\mathrm{FLOW\_hco3\_res\_in}} + v_{\mathrm{FLOW\_hco3\_out\_res}}}{V_{\mathrm{res}}} \\[1ex]
\frac{\mathrm{d} h_{\mathrm{res}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{BUF\_res}} - v_{\mathrm{FLOW\_h\_res\_in}} + v_{\mathrm{FLOW\_h\_out\_res}}}{V_{\mathrm{res}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{res}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{FLOW\_k\_res\_in}} + v_{\mathrm{FLOW\_k\_out\_res}}}{V_{\mathrm{res}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{res}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{FLOW\_alt\_res\_in}} + v_{\mathrm{FLOW\_alt\_out\_res}}}{V_{\mathrm{res}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{res}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{FLOW\_ast\_res\_in}} + v_{\mathrm{FLOW\_ast\_out\_res}}}{V_{\mathrm{res}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{res}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{FLOW\_ldh\_res\_in}} + v_{\mathrm{FLOW\_ldh\_out\_res}}}{V_{\mathrm{res}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{damp}_{\mathrm{res}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{FLOW\_damp\_res\_in}} + v_{\mathrm{FLOW\_damp\_out\_res}}}{V_{\mathrm{res}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hbo2}_{\mathrm{res}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{FLOW\_hbo2\_res\_in}} + v_{\mathrm{FLOW\_hbo2\_out\_res}} + v_{\mathrm{HBEX\_res}}}{V_{\mathrm{res}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{tca}_{\mathrm{res}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{FLOW\_tca\_res\_in}} + v_{\mathrm{FLOW\_tca\_out\_res}}}{V_{\mathrm{res}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glc}_{\mathrm{in}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_glc\_res\_in}} - v_{\mathrm{FLOW\_glc\_in\_vas\_z1}}}{V_{\mathrm{in}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{o2}_{\mathrm{in}}}{\mathrm{d} t} &= \frac{v_{\mathrm{OXY\_in}} + v_{\mathrm{FLOW\_o2\_res\_in}} - v_{\mathrm{FLOW\_o2\_in\_vas\_z1}} - v_{\mathrm{HBEX\_in}}}{V_{\mathrm{in}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{lac}_{\mathrm{in}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_lac\_res\_in}} - v_{\mathrm{FLOW\_lac\_in\_vas\_z1}}}{V_{\mathrm{in}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{co2}_{\mathrm{in}}}{\mathrm{d} t} &= \frac{v_{\mathrm{BUF\_in}} - v_{\mathrm{OXY\_co2\_in}} + v_{\mathrm{FLOW\_co2\_res\_in}} - v_{\mathrm{FLOW\_co2\_in\_vas\_z1}}}{V_{\mathrm{in}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hco3}_{\mathrm{in}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{BUF\_in}} + v_{\mathrm{FLOW\_hco3\_res\_in}} - v_{\mathrm{FLOW\_hco3\_in\_vas\_z1}}}{V_{\mathrm{in}}} \\[1ex]
\frac{\mathrm{d} h_{\mathrm{in}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{BUF\_in}} + v_{\mathrm{FLOW\_h\_res\_in}} - v_{\mathrm{FLOW\_h\_in\_vas\_z1}}}{V_{\mathrm{in}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{in}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_k\_res\_in}} - v_{\mathrm{FLOW\_k\_in\_vas\_z1}}}{V_{\mathrm{in}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{in}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_alt\_res\_in}} - v_{\mathrm{FLOW\_alt\_in\_vas\_z1}}}{V_{\mathrm{in}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{in}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_ast\_res\_in}} - v_{\mathrm{FLOW\_ast\_in\_vas\_z1}}}{V_{\mathrm{in}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{in}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_ldh\_res\_in}} - v_{\mathrm{FLOW\_ldh\_in\_vas\_z1}}}{V_{\mathrm{in}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{damp}_{\mathrm{in}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_damp\_res\_in}} - v_{\mathrm{FLOW\_damp\_in\_vas\_z1}}}{V_{\mathrm{in}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hbo2}_{\mathrm{in}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_hbo2\_res\_in}} - v_{\mathrm{FLOW\_hbo2\_in\_vas\_z1}} + v_{\mathrm{HBEX\_in}}}{V_{\mathrm{in}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{tca}_{\mathrm{in}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_tca\_res\_in}} - v_{\mathrm{FLOW\_tca\_in\_vas\_z1}}}{V_{\mathrm{in}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glc}_{\mathrm{out}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_glc\_vas\_z20\_out}} - v_{\mathrm{FLOW\_glc\_out\_res}}}{V_{\mathrm{out}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{o2}_{\mathrm{out}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_o2\_vas\_z20\_out}} - v_{\mathrm{FLOW\_o2\_out\_res}} - v_{\mathrm{HBEX\_out}}}{V_{\mathrm{out}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{lac}_{\mathrm{out}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_lac\_vas\_z20\_out}} - v_{\mathrm{FLOW\_lac\_out\_res}}}{V_{\mathrm{out}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{co2}_{\mathrm{out}}}{\mathrm{d} t} &= \frac{v_{\mathrm{BUF\_out}} + v_{\mathrm{FLOW\_co2\_vas\_z20\_out}} - v_{\mathrm{FLOW\_co2\_out\_res}}}{V_{\mathrm{out}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hco3}_{\mathrm{out}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{BUF\_out}} + v_{\mathrm{FLOW\_hco3\_vas\_z20\_out}} - v_{\mathrm{FLOW\_hco3\_out\_res}}}{V_{\mathrm{out}}} \\[1ex]
\frac{\mathrm{d} h_{\mathrm{out}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{BUF\_out}} + v_{\mathrm{FLOW\_h\_vas\_z20\_out}} - v_{\mathrm{FLOW\_h\_out\_res}}}{V_{\mathrm{out}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{out}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_k\_vas\_z20\_out}} - v_{\mathrm{FLOW\_k\_out\_res}}}{V_{\mathrm{out}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{out}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_alt\_vas\_z20\_out}} - v_{\mathrm{FLOW\_alt\_out\_res}}}{V_{\mathrm{out}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{out}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_ast\_vas\_z20\_out}} - v_{\mathrm{FLOW\_ast\_out\_res}}}{V_{\mathrm{out}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{out}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_ldh\_vas\_z20\_out}} - v_{\mathrm{FLOW\_ldh\_out\_res}}}{V_{\mathrm{out}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{damp}_{\mathrm{out}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_damp\_vas\_z20\_out}} - v_{\mathrm{FLOW\_damp\_out\_res}}}{V_{\mathrm{out}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hbo2}_{\mathrm{out}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_hbo2\_vas\_z20\_out}} - v_{\mathrm{FLOW\_hbo2\_out\_res}} + v_{\mathrm{HBEX\_out}}}{V_{\mathrm{out}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{tca}_{\mathrm{out}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_tca\_vas\_z20\_out}} - v_{\mathrm{FLOW\_tca\_out\_res}}}{V_{\mathrm{out}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glc}_{\mathrm{vas\_z1}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{FLOW\_glc\_vas\_z1\_vas\_z2}} + v_{\mathrm{FLOW\_glc\_in\_vas\_z1}} - v_{\mathrm{GLCIM\_z1}}}{V_{\mathrm{vas\_z1}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glc}_{\mathrm{vas\_z2}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_glc\_vas\_z1\_vas\_z2}} - v_{\mathrm{FLOW\_glc\_vas\_z2\_vas\_z3}} - v_{\mathrm{GLCIM\_z2}}}{V_{\mathrm{vas\_z2}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glc}_{\mathrm{vas\_z3}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_glc\_vas\_z2\_vas\_z3}} - v_{\mathrm{FLOW\_glc\_vas\_z3\_vas\_z4}} - v_{\mathrm{GLCIM\_z3}}}{V_{\mathrm{vas\_z3}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glc}_{\mathrm{vas\_z4}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_glc\_vas\_z3\_vas\_z4}} - v_{\mathrm{FLOW\_glc\_vas\_z4\_vas\_z5}} - v_{\mathrm{GLCIM\_z4}}}{V_{\mathrm{vas\_z4}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glc}_{\mathrm{vas\_z5}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_glc\_vas\_z4\_vas\_z5}} - v_{\mathrm{FLOW\_glc\_vas\_z5\_vas\_z6}} - v_{\mathrm{GLCIM\_z5}}}{V_{\mathrm{vas\_z5}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glc}_{\mathrm{vas\_z6}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_glc\_vas\_z5\_vas\_z6}} - v_{\mathrm{FLOW\_glc\_vas\_z6\_vas\_z7}} - v_{\mathrm{GLCIM\_z6}}}{V_{\mathrm{vas\_z6}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glc}_{\mathrm{vas\_z7}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_glc\_vas\_z6\_vas\_z7}} - v_{\mathrm{FLOW\_glc\_vas\_z7\_vas\_z8}} - v_{\mathrm{GLCIM\_z7}}}{V_{\mathrm{vas\_z7}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glc}_{\mathrm{vas\_z8}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_glc\_vas\_z7\_vas\_z8}} - v_{\mathrm{FLOW\_glc\_vas\_z8\_vas\_z9}} - v_{\mathrm{GLCIM\_z8}}}{V_{\mathrm{vas\_z8}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glc}_{\mathrm{vas\_z9}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_glc\_vas\_z8\_vas\_z9}} - v_{\mathrm{FLOW\_glc\_vas\_z9\_vas\_z10}} - v_{\mathrm{GLCIM\_z9}}}{V_{\mathrm{vas\_z9}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glc}_{\mathrm{vas\_z10}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_glc\_vas\_z9\_vas\_z10}} - v_{\mathrm{FLOW\_glc\_vas\_z10\_vas\_z11}} - v_{\mathrm{GLCIM\_z10}}}{V_{\mathrm{vas\_z10}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glc}_{\mathrm{vas\_z11}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_glc\_vas\_z10\_vas\_z11}} - v_{\mathrm{FLOW\_glc\_vas\_z11\_vas\_z12}} - v_{\mathrm{GLCIM\_z11}}}{V_{\mathrm{vas\_z11}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glc}_{\mathrm{vas\_z12}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_glc\_vas\_z11\_vas\_z12}} - v_{\mathrm{FLOW\_glc\_vas\_z12\_vas\_z13}} - v_{\mathrm{GLCIM\_z12}}}{V_{\mathrm{vas\_z12}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glc}_{\mathrm{vas\_z13}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_glc\_vas\_z12\_vas\_z13}} - v_{\mathrm{FLOW\_glc\_vas\_z13\_vas\_z14}} - v_{\mathrm{GLCIM\_z13}}}{V_{\mathrm{vas\_z13}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glc}_{\mathrm{vas\_z14}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_glc\_vas\_z13\_vas\_z14}} - v_{\mathrm{FLOW\_glc\_vas\_z14\_vas\_z15}} - v_{\mathrm{GLCIM\_z14}}}{V_{\mathrm{vas\_z14}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glc}_{\mathrm{vas\_z15}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_glc\_vas\_z14\_vas\_z15}} - v_{\mathrm{FLOW\_glc\_vas\_z15\_vas\_z16}} - v_{\mathrm{GLCIM\_z15}}}{V_{\mathrm{vas\_z15}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glc}_{\mathrm{vas\_z16}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_glc\_vas\_z15\_vas\_z16}} - v_{\mathrm{FLOW\_glc\_vas\_z16\_vas\_z17}} - v_{\mathrm{GLCIM\_z16}}}{V_{\mathrm{vas\_z16}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glc}_{\mathrm{vas\_z17}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_glc\_vas\_z16\_vas\_z17}} - v_{\mathrm{FLOW\_glc\_vas\_z17\_vas\_z18}} - v_{\mathrm{GLCIM\_z17}}}{V_{\mathrm{vas\_z17}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glc}_{\mathrm{vas\_z18}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_glc\_vas\_z17\_vas\_z18}} - v_{\mathrm{FLOW\_glc\_vas\_z18\_vas\_z19}} - v_{\mathrm{GLCIM\_z18}}}{V_{\mathrm{vas\_z18}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glc}_{\mathrm{vas\_z19}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_glc\_vas\_z18\_vas\_z19}} - v_{\mathrm{FLOW\_glc\_vas\_z19\_vas\_z20}} - v_{\mathrm{GLCIM\_z19}}}{V_{\mathrm{vas\_z19}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glc}_{\mathrm{vas\_z20}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_glc\_vas\_z19\_vas\_z20}} - v_{\mathrm{FLOW\_glc\_vas\_z20\_out}} - v_{\mathrm{GLCIM\_z20}}}{V_{\mathrm{vas\_z20}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{o2}_{\mathrm{vas\_z1}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{FLOW\_o2\_vas\_z1\_vas\_z2}} + v_{\mathrm{FLOW\_o2\_in\_vas\_z1}} - v_{\mathrm{HBEX\_vas\_z1}} - v_{\mathrm{O2IM\_z1}}}{V_{\mathrm{vas\_z1}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{o2}_{\mathrm{vas\_z2}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_o2\_vas\_z1\_vas\_z2}} - v_{\mathrm{FLOW\_o2\_vas\_z2\_vas\_z3}} - v_{\mathrm{HBEX\_vas\_z2}} - v_{\mathrm{O2IM\_z2}}}{V_{\mathrm{vas\_z2}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{o2}_{\mathrm{vas\_z3}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_o2\_vas\_z2\_vas\_z3}} - v_{\mathrm{FLOW\_o2\_vas\_z3\_vas\_z4}} - v_{\mathrm{HBEX\_vas\_z3}} - v_{\mathrm{O2IM\_z3}}}{V_{\mathrm{vas\_z3}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{o2}_{\mathrm{vas\_z4}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_o2\_vas\_z3\_vas\_z4}} - v_{\mathrm{FLOW\_o2\_vas\_z4\_vas\_z5}} - v_{\mathrm{HBEX\_vas\_z4}} - v_{\mathrm{O2IM\_z4}}}{V_{\mathrm{vas\_z4}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{o2}_{\mathrm{vas\_z5}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_o2\_vas\_z4\_vas\_z5}} - v_{\mathrm{FLOW\_o2\_vas\_z5\_vas\_z6}} - v_{\mathrm{HBEX\_vas\_z5}} - v_{\mathrm{O2IM\_z5}}}{V_{\mathrm{vas\_z5}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{o2}_{\mathrm{vas\_z6}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_o2\_vas\_z5\_vas\_z6}} - v_{\mathrm{FLOW\_o2\_vas\_z6\_vas\_z7}} - v_{\mathrm{HBEX\_vas\_z6}} - v_{\mathrm{O2IM\_z6}}}{V_{\mathrm{vas\_z6}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{o2}_{\mathrm{vas\_z7}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_o2\_vas\_z6\_vas\_z7}} - v_{\mathrm{FLOW\_o2\_vas\_z7\_vas\_z8}} - v_{\mathrm{HBEX\_vas\_z7}} - v_{\mathrm{O2IM\_z7}}}{V_{\mathrm{vas\_z7}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{o2}_{\mathrm{vas\_z8}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_o2\_vas\_z7\_vas\_z8}} - v_{\mathrm{FLOW\_o2\_vas\_z8\_vas\_z9}} - v_{\mathrm{HBEX\_vas\_z8}} - v_{\mathrm{O2IM\_z8}}}{V_{\mathrm{vas\_z8}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{o2}_{\mathrm{vas\_z9}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_o2\_vas\_z8\_vas\_z9}} - v_{\mathrm{FLOW\_o2\_vas\_z9\_vas\_z10}} - v_{\mathrm{HBEX\_vas\_z9}} - v_{\mathrm{O2IM\_z9}}}{V_{\mathrm{vas\_z9}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{o2}_{\mathrm{vas\_z10}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_o2\_vas\_z9\_vas\_z10}} - v_{\mathrm{FLOW\_o2\_vas\_z10\_vas\_z11}} - v_{\mathrm{HBEX\_vas\_z10}} - v_{\mathrm{O2IM\_z10}}}{V_{\mathrm{vas\_z10}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{o2}_{\mathrm{vas\_z11}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_o2\_vas\_z10\_vas\_z11}} - v_{\mathrm{FLOW\_o2\_vas\_z11\_vas\_z12}} - v_{\mathrm{HBEX\_vas\_z11}} - v_{\mathrm{O2IM\_z11}}}{V_{\mathrm{vas\_z11}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{o2}_{\mathrm{vas\_z12}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_o2\_vas\_z11\_vas\_z12}} - v_{\mathrm{FLOW\_o2\_vas\_z12\_vas\_z13}} - v_{\mathrm{HBEX\_vas\_z12}} - v_{\mathrm{O2IM\_z12}}}{V_{\mathrm{vas\_z12}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{o2}_{\mathrm{vas\_z13}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_o2\_vas\_z12\_vas\_z13}} - v_{\mathrm{FLOW\_o2\_vas\_z13\_vas\_z14}} - v_{\mathrm{HBEX\_vas\_z13}} - v_{\mathrm{O2IM\_z13}}}{V_{\mathrm{vas\_z13}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{o2}_{\mathrm{vas\_z14}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_o2\_vas\_z13\_vas\_z14}} - v_{\mathrm{FLOW\_o2\_vas\_z14\_vas\_z15}} - v_{\mathrm{HBEX\_vas\_z14}} - v_{\mathrm{O2IM\_z14}}}{V_{\mathrm{vas\_z14}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{o2}_{\mathrm{vas\_z15}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_o2\_vas\_z14\_vas\_z15}} - v_{\mathrm{FLOW\_o2\_vas\_z15\_vas\_z16}} - v_{\mathrm{HBEX\_vas\_z15}} - v_{\mathrm{O2IM\_z15}}}{V_{\mathrm{vas\_z15}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{o2}_{\mathrm{vas\_z16}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_o2\_vas\_z15\_vas\_z16}} - v_{\mathrm{FLOW\_o2\_vas\_z16\_vas\_z17}} - v_{\mathrm{HBEX\_vas\_z16}} - v_{\mathrm{O2IM\_z16}}}{V_{\mathrm{vas\_z16}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{o2}_{\mathrm{vas\_z17}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_o2\_vas\_z16\_vas\_z17}} - v_{\mathrm{FLOW\_o2\_vas\_z17\_vas\_z18}} - v_{\mathrm{HBEX\_vas\_z17}} - v_{\mathrm{O2IM\_z17}}}{V_{\mathrm{vas\_z17}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{o2}_{\mathrm{vas\_z18}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_o2\_vas\_z17\_vas\_z18}} - v_{\mathrm{FLOW\_o2\_vas\_z18\_vas\_z19}} - v_{\mathrm{HBEX\_vas\_z18}} - v_{\mathrm{O2IM\_z18}}}{V_{\mathrm{vas\_z18}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{o2}_{\mathrm{vas\_z19}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_o2\_vas\_z18\_vas\_z19}} - v_{\mathrm{FLOW\_o2\_vas\_z19\_vas\_z20}} - v_{\mathrm{HBEX\_vas\_z19}} - v_{\mathrm{O2IM\_z19}}}{V_{\mathrm{vas\_z19}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{o2}_{\mathrm{vas\_z20}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_o2\_vas\_z19\_vas\_z20}} - v_{\mathrm{FLOW\_o2\_vas\_z20\_out}} - v_{\mathrm{HBEX\_vas\_z20}} - v_{\mathrm{O2IM\_z20}}}{V_{\mathrm{vas\_z20}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{lac}_{\mathrm{vas\_z1}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{FLOW\_lac\_vas\_z1\_vas\_z2}} + v_{\mathrm{FLOW\_lac\_in\_vas\_z1}} + v_{\mathrm{LACEX\_z1}}}{V_{\mathrm{vas\_z1}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{lac}_{\mathrm{vas\_z2}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_lac\_vas\_z1\_vas\_z2}} - v_{\mathrm{FLOW\_lac\_vas\_z2\_vas\_z3}} + v_{\mathrm{LACEX\_z2}}}{V_{\mathrm{vas\_z2}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{lac}_{\mathrm{vas\_z3}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_lac\_vas\_z2\_vas\_z3}} - v_{\mathrm{FLOW\_lac\_vas\_z3\_vas\_z4}} + v_{\mathrm{LACEX\_z3}}}{V_{\mathrm{vas\_z3}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{lac}_{\mathrm{vas\_z4}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_lac\_vas\_z3\_vas\_z4}} - v_{\mathrm{FLOW\_lac\_vas\_z4\_vas\_z5}} + v_{\mathrm{LACEX\_z4}}}{V_{\mathrm{vas\_z4}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{lac}_{\mathrm{vas\_z5}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_lac\_vas\_z4\_vas\_z5}} - v_{\mathrm{FLOW\_lac\_vas\_z5\_vas\_z6}} + v_{\mathrm{LACEX\_z5}}}{V_{\mathrm{vas\_z5}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{lac}_{\mathrm{vas\_z6}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_lac\_vas\_z5\_vas\_z6}} - v_{\mathrm{FLOW\_lac\_vas\_z6\_vas\_z7}} + v_{\mathrm{LACEX\_z6}}}{V_{\mathrm{vas\_z6}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{lac}_{\mathrm{vas\_z7}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_lac\_vas\_z6\_vas\_z7}} - v_{\mathrm{FLOW\_lac\_vas\_z7\_vas\_z8}} + v_{\mathrm{LACEX\_z7}}}{V_{\mathrm{vas\_z7}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{lac}_{\mathrm{vas\_z8}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_lac\_vas\_z7\_vas\_z8}} - v_{\mathrm{FLOW\_lac\_vas\_z8\_vas\_z9}} + v_{\mathrm{LACEX\_z8}}}{V_{\mathrm{vas\_z8}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{lac}_{\mathrm{vas\_z9}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_lac\_vas\_z8\_vas\_z9}} - v_{\mathrm{FLOW\_lac\_vas\_z9\_vas\_z10}} + v_{\mathrm{LACEX\_z9}}}{V_{\mathrm{vas\_z9}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{lac}_{\mathrm{vas\_z10}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_lac\_vas\_z9\_vas\_z10}} - v_{\mathrm{FLOW\_lac\_vas\_z10\_vas\_z11}} + v_{\mathrm{LACEX\_z10}}}{V_{\mathrm{vas\_z10}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{lac}_{\mathrm{vas\_z11}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_lac\_vas\_z10\_vas\_z11}} - v_{\mathrm{FLOW\_lac\_vas\_z11\_vas\_z12}} + v_{\mathrm{LACEX\_z11}}}{V_{\mathrm{vas\_z11}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{lac}_{\mathrm{vas\_z12}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_lac\_vas\_z11\_vas\_z12}} - v_{\mathrm{FLOW\_lac\_vas\_z12\_vas\_z13}} + v_{\mathrm{LACEX\_z12}}}{V_{\mathrm{vas\_z12}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{lac}_{\mathrm{vas\_z13}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_lac\_vas\_z12\_vas\_z13}} - v_{\mathrm{FLOW\_lac\_vas\_z13\_vas\_z14}} + v_{\mathrm{LACEX\_z13}}}{V_{\mathrm{vas\_z13}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{lac}_{\mathrm{vas\_z14}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_lac\_vas\_z13\_vas\_z14}} - v_{\mathrm{FLOW\_lac\_vas\_z14\_vas\_z15}} + v_{\mathrm{LACEX\_z14}}}{V_{\mathrm{vas\_z14}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{lac}_{\mathrm{vas\_z15}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_lac\_vas\_z14\_vas\_z15}} - v_{\mathrm{FLOW\_lac\_vas\_z15\_vas\_z16}} + v_{\mathrm{LACEX\_z15}}}{V_{\mathrm{vas\_z15}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{lac}_{\mathrm{vas\_z16}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_lac\_vas\_z15\_vas\_z16}} - v_{\mathrm{FLOW\_lac\_vas\_z16\_vas\_z17}} + v_{\mathrm{LACEX\_z16}}}{V_{\mathrm{vas\_z16}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{lac}_{\mathrm{vas\_z17}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_lac\_vas\_z16\_vas\_z17}} - v_{\mathrm{FLOW\_lac\_vas\_z17\_vas\_z18}} + v_{\mathrm{LACEX\_z17}}}{V_{\mathrm{vas\_z17}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{lac}_{\mathrm{vas\_z18}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_lac\_vas\_z17\_vas\_z18}} - v_{\mathrm{FLOW\_lac\_vas\_z18\_vas\_z19}} + v_{\mathrm{LACEX\_z18}}}{V_{\mathrm{vas\_z18}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{lac}_{\mathrm{vas\_z19}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_lac\_vas\_z18\_vas\_z19}} - v_{\mathrm{FLOW\_lac\_vas\_z19\_vas\_z20}} + v_{\mathrm{LACEX\_z19}}}{V_{\mathrm{vas\_z19}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{lac}_{\mathrm{vas\_z20}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_lac\_vas\_z19\_vas\_z20}} - v_{\mathrm{FLOW\_lac\_vas\_z20\_out}} + v_{\mathrm{LACEX\_z20}}}{V_{\mathrm{vas\_z20}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{co2}_{\mathrm{vas\_z1}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z1}}} \Bigl( -v_{\mathrm{FLOW\_co2\_vas\_z1\_vas\_z2}} + v_{\mathrm{FLOW\_co2\_in\_vas\_z1}} + v_{\mathrm{BUF\_z1}} + 3 \cdot v_{\mathrm{TCA\_z1}} \\
&\quad {} + 6 \cdot v_{\mathrm{PPP\_z1}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{co2}_{\mathrm{vas\_z2}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z2}}} \Bigl( v_{\mathrm{FLOW\_co2\_vas\_z1\_vas\_z2}} - v_{\mathrm{FLOW\_co2\_vas\_z2\_vas\_z3}} + v_{\mathrm{BUF\_z2}} + 3 \cdot v_{\mathrm{TCA\_z2}} \\
&\quad {} + 6 \cdot v_{\mathrm{PPP\_z2}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{co2}_{\mathrm{vas\_z3}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z3}}} \Bigl( v_{\mathrm{FLOW\_co2\_vas\_z2\_vas\_z3}} - v_{\mathrm{FLOW\_co2\_vas\_z3\_vas\_z4}} + v_{\mathrm{BUF\_z3}} + 3 \cdot v_{\mathrm{TCA\_z3}} \\
&\quad {} + 6 \cdot v_{\mathrm{PPP\_z3}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{co2}_{\mathrm{vas\_z4}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z4}}} \Bigl( v_{\mathrm{FLOW\_co2\_vas\_z3\_vas\_z4}} - v_{\mathrm{FLOW\_co2\_vas\_z4\_vas\_z5}} + v_{\mathrm{BUF\_z4}} + 3 \cdot v_{\mathrm{TCA\_z4}} \\
&\quad {} + 6 \cdot v_{\mathrm{PPP\_z4}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{co2}_{\mathrm{vas\_z5}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z5}}} \Bigl( v_{\mathrm{FLOW\_co2\_vas\_z4\_vas\_z5}} - v_{\mathrm{FLOW\_co2\_vas\_z5\_vas\_z6}} + v_{\mathrm{BUF\_z5}} + 3 \cdot v_{\mathrm{TCA\_z5}} \\
&\quad {} + 6 \cdot v_{\mathrm{PPP\_z5}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{co2}_{\mathrm{vas\_z6}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z6}}} \Bigl( v_{\mathrm{FLOW\_co2\_vas\_z5\_vas\_z6}} - v_{\mathrm{FLOW\_co2\_vas\_z6\_vas\_z7}} + v_{\mathrm{BUF\_z6}} + 3 \cdot v_{\mathrm{TCA\_z6}} \\
&\quad {} + 6 \cdot v_{\mathrm{PPP\_z6}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{co2}_{\mathrm{vas\_z7}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z7}}} \Bigl( v_{\mathrm{FLOW\_co2\_vas\_z6\_vas\_z7}} - v_{\mathrm{FLOW\_co2\_vas\_z7\_vas\_z8}} + v_{\mathrm{BUF\_z7}} + 3 \cdot v_{\mathrm{TCA\_z7}} \\
&\quad {} + 6 \cdot v_{\mathrm{PPP\_z7}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{co2}_{\mathrm{vas\_z8}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z8}}} \Bigl( v_{\mathrm{FLOW\_co2\_vas\_z7\_vas\_z8}} - v_{\mathrm{FLOW\_co2\_vas\_z8\_vas\_z9}} + v_{\mathrm{BUF\_z8}} + 3 \cdot v_{\mathrm{TCA\_z8}} \\
&\quad {} + 6 \cdot v_{\mathrm{PPP\_z8}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{co2}_{\mathrm{vas\_z9}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z9}}} \Bigl( v_{\mathrm{FLOW\_co2\_vas\_z8\_vas\_z9}} - v_{\mathrm{FLOW\_co2\_vas\_z9\_vas\_z10}} + v_{\mathrm{BUF\_z9}} + 3 \cdot v_{\mathrm{TCA\_z9}} \\
&\quad {} + 6 \cdot v_{\mathrm{PPP\_z9}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{co2}_{\mathrm{vas\_z10}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z10}}} \Bigl( v_{\mathrm{FLOW\_co2\_vas\_z9\_vas\_z10}} - v_{\mathrm{FLOW\_co2\_vas\_z10\_vas\_z11}} + v_{\mathrm{BUF\_z10}} + 3 \cdot v_{\mathrm{TCA\_z10}} \\
&\quad {} + 6 \cdot v_{\mathrm{PPP\_z10}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{co2}_{\mathrm{vas\_z11}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z11}}} \Bigl( v_{\mathrm{FLOW\_co2\_vas\_z10\_vas\_z11}} - v_{\mathrm{FLOW\_co2\_vas\_z11\_vas\_z12}} + v_{\mathrm{BUF\_z11}} + 3 \cdot v_{\mathrm{TCA\_z11}} \\
&\quad {} + 6 \cdot v_{\mathrm{PPP\_z11}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{co2}_{\mathrm{vas\_z12}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z12}}} \Bigl( v_{\mathrm{FLOW\_co2\_vas\_z11\_vas\_z12}} - v_{\mathrm{FLOW\_co2\_vas\_z12\_vas\_z13}} + v_{\mathrm{BUF\_z12}} + 3 \cdot v_{\mathrm{TCA\_z12}} \\
&\quad {} + 6 \cdot v_{\mathrm{PPP\_z12}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{co2}_{\mathrm{vas\_z13}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z13}}} \Bigl( v_{\mathrm{FLOW\_co2\_vas\_z12\_vas\_z13}} - v_{\mathrm{FLOW\_co2\_vas\_z13\_vas\_z14}} + v_{\mathrm{BUF\_z13}} + 3 \cdot v_{\mathrm{TCA\_z13}} \\
&\quad {} + 6 \cdot v_{\mathrm{PPP\_z13}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{co2}_{\mathrm{vas\_z14}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z14}}} \Bigl( v_{\mathrm{FLOW\_co2\_vas\_z13\_vas\_z14}} - v_{\mathrm{FLOW\_co2\_vas\_z14\_vas\_z15}} + v_{\mathrm{BUF\_z14}} + 3 \cdot v_{\mathrm{TCA\_z14}} \\
&\quad {} + 6 \cdot v_{\mathrm{PPP\_z14}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{co2}_{\mathrm{vas\_z15}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z15}}} \Bigl( v_{\mathrm{FLOW\_co2\_vas\_z14\_vas\_z15}} - v_{\mathrm{FLOW\_co2\_vas\_z15\_vas\_z16}} + v_{\mathrm{BUF\_z15}} + 3 \cdot v_{\mathrm{TCA\_z15}} \\
&\quad {} + 6 \cdot v_{\mathrm{PPP\_z15}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{co2}_{\mathrm{vas\_z16}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z16}}} \Bigl( v_{\mathrm{FLOW\_co2\_vas\_z15\_vas\_z16}} - v_{\mathrm{FLOW\_co2\_vas\_z16\_vas\_z17}} + v_{\mathrm{BUF\_z16}} + 3 \cdot v_{\mathrm{TCA\_z16}} \\
&\quad {} + 6 \cdot v_{\mathrm{PPP\_z16}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{co2}_{\mathrm{vas\_z17}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z17}}} \Bigl( v_{\mathrm{FLOW\_co2\_vas\_z16\_vas\_z17}} - v_{\mathrm{FLOW\_co2\_vas\_z17\_vas\_z18}} + v_{\mathrm{BUF\_z17}} + 3 \cdot v_{\mathrm{TCA\_z17}} \\
&\quad {} + 6 \cdot v_{\mathrm{PPP\_z17}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{co2}_{\mathrm{vas\_z18}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z18}}} \Bigl( v_{\mathrm{FLOW\_co2\_vas\_z17\_vas\_z18}} - v_{\mathrm{FLOW\_co2\_vas\_z18\_vas\_z19}} + v_{\mathrm{BUF\_z18}} + 3 \cdot v_{\mathrm{TCA\_z18}} \\
&\quad {} + 6 \cdot v_{\mathrm{PPP\_z18}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{co2}_{\mathrm{vas\_z19}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z19}}} \Bigl( v_{\mathrm{FLOW\_co2\_vas\_z18\_vas\_z19}} - v_{\mathrm{FLOW\_co2\_vas\_z19\_vas\_z20}} + v_{\mathrm{BUF\_z19}} + 3 \cdot v_{\mathrm{TCA\_z19}} \\
&\quad {} + 6 \cdot v_{\mathrm{PPP\_z19}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{co2}_{\mathrm{vas\_z20}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z20}}} \Bigl( v_{\mathrm{FLOW\_co2\_vas\_z19\_vas\_z20}} - v_{\mathrm{FLOW\_co2\_vas\_z20\_out}} + v_{\mathrm{BUF\_z20}} + 3 \cdot v_{\mathrm{TCA\_z20}} \\
&\quad {} + 6 \cdot v_{\mathrm{PPP\_z20}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{hco3}_{\mathrm{vas\_z1}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{FLOW\_hco3\_vas\_z1\_vas\_z2}} + v_{\mathrm{FLOW\_hco3\_in\_vas\_z1}} - v_{\mathrm{BUF\_z1}}}{V_{\mathrm{vas\_z1}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hco3}_{\mathrm{vas\_z2}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_hco3\_vas\_z1\_vas\_z2}} - v_{\mathrm{FLOW\_hco3\_vas\_z2\_vas\_z3}} - v_{\mathrm{BUF\_z2}}}{V_{\mathrm{vas\_z2}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hco3}_{\mathrm{vas\_z3}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_hco3\_vas\_z2\_vas\_z3}} - v_{\mathrm{FLOW\_hco3\_vas\_z3\_vas\_z4}} - v_{\mathrm{BUF\_z3}}}{V_{\mathrm{vas\_z3}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hco3}_{\mathrm{vas\_z4}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_hco3\_vas\_z3\_vas\_z4}} - v_{\mathrm{FLOW\_hco3\_vas\_z4\_vas\_z5}} - v_{\mathrm{BUF\_z4}}}{V_{\mathrm{vas\_z4}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hco3}_{\mathrm{vas\_z5}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_hco3\_vas\_z4\_vas\_z5}} - v_{\mathrm{FLOW\_hco3\_vas\_z5\_vas\_z6}} - v_{\mathrm{BUF\_z5}}}{V_{\mathrm{vas\_z5}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hco3}_{\mathrm{vas\_z6}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_hco3\_vas\_z5\_vas\_z6}} - v_{\mathrm{FLOW\_hco3\_vas\_z6\_vas\_z7}} - v_{\mathrm{BUF\_z6}}}{V_{\mathrm{vas\_z6}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hco3}_{\mathrm{vas\_z7}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_hco3\_vas\_z6\_vas\_z7}} - v_{\mathrm{FLOW\_hco3\_vas\_z7\_vas\_z8}} - v_{\mathrm{BUF\_z7}}}{V_{\mathrm{vas\_z7}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hco3}_{\mathrm{vas\_z8}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_hco3\_vas\_z7\_vas\_z8}} - v_{\mathrm{FLOW\_hco3\_vas\_z8\_vas\_z9}} - v_{\mathrm{BUF\_z8}}}{V_{\mathrm{vas\_z8}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hco3}_{\mathrm{vas\_z9}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_hco3\_vas\_z8\_vas\_z9}} - v_{\mathrm{FLOW\_hco3\_vas\_z9\_vas\_z10}} - v_{\mathrm{BUF\_z9}}}{V_{\mathrm{vas\_z9}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hco3}_{\mathrm{vas\_z10}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_hco3\_vas\_z9\_vas\_z10}} - v_{\mathrm{FLOW\_hco3\_vas\_z10\_vas\_z11}} - v_{\mathrm{BUF\_z10}}}{V_{\mathrm{vas\_z10}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hco3}_{\mathrm{vas\_z11}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_hco3\_vas\_z10\_vas\_z11}} - v_{\mathrm{FLOW\_hco3\_vas\_z11\_vas\_z12}} - v_{\mathrm{BUF\_z11}}}{V_{\mathrm{vas\_z11}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hco3}_{\mathrm{vas\_z12}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_hco3\_vas\_z11\_vas\_z12}} - v_{\mathrm{FLOW\_hco3\_vas\_z12\_vas\_z13}} - v_{\mathrm{BUF\_z12}}}{V_{\mathrm{vas\_z12}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hco3}_{\mathrm{vas\_z13}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_hco3\_vas\_z12\_vas\_z13}} - v_{\mathrm{FLOW\_hco3\_vas\_z13\_vas\_z14}} - v_{\mathrm{BUF\_z13}}}{V_{\mathrm{vas\_z13}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hco3}_{\mathrm{vas\_z14}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_hco3\_vas\_z13\_vas\_z14}} - v_{\mathrm{FLOW\_hco3\_vas\_z14\_vas\_z15}} - v_{\mathrm{BUF\_z14}}}{V_{\mathrm{vas\_z14}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hco3}_{\mathrm{vas\_z15}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_hco3\_vas\_z14\_vas\_z15}} - v_{\mathrm{FLOW\_hco3\_vas\_z15\_vas\_z16}} - v_{\mathrm{BUF\_z15}}}{V_{\mathrm{vas\_z15}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hco3}_{\mathrm{vas\_z16}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_hco3\_vas\_z15\_vas\_z16}} - v_{\mathrm{FLOW\_hco3\_vas\_z16\_vas\_z17}} - v_{\mathrm{BUF\_z16}}}{V_{\mathrm{vas\_z16}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hco3}_{\mathrm{vas\_z17}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_hco3\_vas\_z16\_vas\_z17}} - v_{\mathrm{FLOW\_hco3\_vas\_z17\_vas\_z18}} - v_{\mathrm{BUF\_z17}}}{V_{\mathrm{vas\_z17}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hco3}_{\mathrm{vas\_z18}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_hco3\_vas\_z17\_vas\_z18}} - v_{\mathrm{FLOW\_hco3\_vas\_z18\_vas\_z19}} - v_{\mathrm{BUF\_z18}}}{V_{\mathrm{vas\_z18}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hco3}_{\mathrm{vas\_z19}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_hco3\_vas\_z18\_vas\_z19}} - v_{\mathrm{FLOW\_hco3\_vas\_z19\_vas\_z20}} - v_{\mathrm{BUF\_z19}}}{V_{\mathrm{vas\_z19}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hco3}_{\mathrm{vas\_z20}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_hco3\_vas\_z19\_vas\_z20}} - v_{\mathrm{FLOW\_hco3\_vas\_z20\_out}} - v_{\mathrm{BUF\_z20}}}{V_{\mathrm{vas\_z20}}} \\[1ex]
\frac{\mathrm{d} h_{\mathrm{vas\_z1}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z1}}} \Bigl( -v_{\mathrm{FLOW\_h\_vas\_z1\_vas\_z2}} + v_{\mathrm{FLOW\_h\_in\_vas\_z1}} - v_{\mathrm{BUF\_z1}} + v_{\mathrm{LACEX\_z1}} \\
&\quad {} + 4 \cdot v_{\mathrm{FAO\_z1}} \Bigr) \\[1ex]
\frac{\mathrm{d} h_{\mathrm{vas\_z2}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z2}}} \Bigl( v_{\mathrm{FLOW\_h\_vas\_z1\_vas\_z2}} - v_{\mathrm{FLOW\_h\_vas\_z2\_vas\_z3}} - v_{\mathrm{BUF\_z2}} + v_{\mathrm{LACEX\_z2}} \\
&\quad {} + 4 \cdot v_{\mathrm{FAO\_z2}} \Bigr) \\[1ex]
\frac{\mathrm{d} h_{\mathrm{vas\_z3}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z3}}} \Bigl( v_{\mathrm{FLOW\_h\_vas\_z2\_vas\_z3}} - v_{\mathrm{FLOW\_h\_vas\_z3\_vas\_z4}} - v_{\mathrm{BUF\_z3}} + v_{\mathrm{LACEX\_z3}} \\
&\quad {} + 4 \cdot v_{\mathrm{FAO\_z3}} \Bigr) \\[1ex]
\frac{\mathrm{d} h_{\mathrm{vas\_z4}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z4}}} \Bigl( v_{\mathrm{FLOW\_h\_vas\_z3\_vas\_z4}} - v_{\mathrm{FLOW\_h\_vas\_z4\_vas\_z5}} - v_{\mathrm{BUF\_z4}} + v_{\mathrm{LACEX\_z4}} \\
&\quad {} + 4 \cdot v_{\mathrm{FAO\_z4}} \Bigr) \\[1ex]
\frac{\mathrm{d} h_{\mathrm{vas\_z5}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z5}}} \Bigl( v_{\mathrm{FLOW\_h\_vas\_z4\_vas\_z5}} - v_{\mathrm{FLOW\_h\_vas\_z5\_vas\_z6}} - v_{\mathrm{BUF\_z5}} + v_{\mathrm{LACEX\_z5}} \\
&\quad {} + 4 \cdot v_{\mathrm{FAO\_z5}} \Bigr) \\[1ex]
\frac{\mathrm{d} h_{\mathrm{vas\_z6}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z6}}} \Bigl( v_{\mathrm{FLOW\_h\_vas\_z5\_vas\_z6}} - v_{\mathrm{FLOW\_h\_vas\_z6\_vas\_z7}} - v_{\mathrm{BUF\_z6}} + v_{\mathrm{LACEX\_z6}} \\
&\quad {} + 4 \cdot v_{\mathrm{FAO\_z6}} \Bigr) \\[1ex]
\frac{\mathrm{d} h_{\mathrm{vas\_z7}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z7}}} \Bigl( v_{\mathrm{FLOW\_h\_vas\_z6\_vas\_z7}} - v_{\mathrm{FLOW\_h\_vas\_z7\_vas\_z8}} - v_{\mathrm{BUF\_z7}} + v_{\mathrm{LACEX\_z7}} \\
&\quad {} + 4 \cdot v_{\mathrm{FAO\_z7}} \Bigr) \\[1ex]
\frac{\mathrm{d} h_{\mathrm{vas\_z8}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z8}}} \Bigl( v_{\mathrm{FLOW\_h\_vas\_z7\_vas\_z8}} - v_{\mathrm{FLOW\_h\_vas\_z8\_vas\_z9}} - v_{\mathrm{BUF\_z8}} + v_{\mathrm{LACEX\_z8}} \\
&\quad {} + 4 \cdot v_{\mathrm{FAO\_z8}} \Bigr) \\[1ex]
\frac{\mathrm{d} h_{\mathrm{vas\_z9}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z9}}} \Bigl( v_{\mathrm{FLOW\_h\_vas\_z8\_vas\_z9}} - v_{\mathrm{FLOW\_h\_vas\_z9\_vas\_z10}} - v_{\mathrm{BUF\_z9}} + v_{\mathrm{LACEX\_z9}} \\
&\quad {} + 4 \cdot v_{\mathrm{FAO\_z9}} \Bigr) \\[1ex]
\frac{\mathrm{d} h_{\mathrm{vas\_z10}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z10}}} \Bigl( v_{\mathrm{FLOW\_h\_vas\_z9\_vas\_z10}} - v_{\mathrm{FLOW\_h\_vas\_z10\_vas\_z11}} - v_{\mathrm{BUF\_z10}} + v_{\mathrm{LACEX\_z10}} \\
&\quad {} + 4 \cdot v_{\mathrm{FAO\_z10}} \Bigr) \\[1ex]
\frac{\mathrm{d} h_{\mathrm{vas\_z11}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z11}}} \Bigl( v_{\mathrm{FLOW\_h\_vas\_z10\_vas\_z11}} - v_{\mathrm{FLOW\_h\_vas\_z11\_vas\_z12}} - v_{\mathrm{BUF\_z11}} + v_{\mathrm{LACEX\_z11}} \\
&\quad {} + 4 \cdot v_{\mathrm{FAO\_z11}} \Bigr) \\[1ex]
\frac{\mathrm{d} h_{\mathrm{vas\_z12}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z12}}} \Bigl( v_{\mathrm{FLOW\_h\_vas\_z11\_vas\_z12}} - v_{\mathrm{FLOW\_h\_vas\_z12\_vas\_z13}} - v_{\mathrm{BUF\_z12}} + v_{\mathrm{LACEX\_z12}} \\
&\quad {} + 4 \cdot v_{\mathrm{FAO\_z12}} \Bigr) \\[1ex]
\frac{\mathrm{d} h_{\mathrm{vas\_z13}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z13}}} \Bigl( v_{\mathrm{FLOW\_h\_vas\_z12\_vas\_z13}} - v_{\mathrm{FLOW\_h\_vas\_z13\_vas\_z14}} - v_{\mathrm{BUF\_z13}} + v_{\mathrm{LACEX\_z13}} \\
&\quad {} + 4 \cdot v_{\mathrm{FAO\_z13}} \Bigr) \\[1ex]
\frac{\mathrm{d} h_{\mathrm{vas\_z14}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z14}}} \Bigl( v_{\mathrm{FLOW\_h\_vas\_z13\_vas\_z14}} - v_{\mathrm{FLOW\_h\_vas\_z14\_vas\_z15}} - v_{\mathrm{BUF\_z14}} + v_{\mathrm{LACEX\_z14}} \\
&\quad {} + 4 \cdot v_{\mathrm{FAO\_z14}} \Bigr) \\[1ex]
\frac{\mathrm{d} h_{\mathrm{vas\_z15}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z15}}} \Bigl( v_{\mathrm{FLOW\_h\_vas\_z14\_vas\_z15}} - v_{\mathrm{FLOW\_h\_vas\_z15\_vas\_z16}} - v_{\mathrm{BUF\_z15}} + v_{\mathrm{LACEX\_z15}} \\
&\quad {} + 4 \cdot v_{\mathrm{FAO\_z15}} \Bigr) \\[1ex]
\frac{\mathrm{d} h_{\mathrm{vas\_z16}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z16}}} \Bigl( v_{\mathrm{FLOW\_h\_vas\_z15\_vas\_z16}} - v_{\mathrm{FLOW\_h\_vas\_z16\_vas\_z17}} - v_{\mathrm{BUF\_z16}} + v_{\mathrm{LACEX\_z16}} \\
&\quad {} + 4 \cdot v_{\mathrm{FAO\_z16}} \Bigr) \\[1ex]
\frac{\mathrm{d} h_{\mathrm{vas\_z17}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z17}}} \Bigl( v_{\mathrm{FLOW\_h\_vas\_z16\_vas\_z17}} - v_{\mathrm{FLOW\_h\_vas\_z17\_vas\_z18}} - v_{\mathrm{BUF\_z17}} + v_{\mathrm{LACEX\_z17}} \\
&\quad {} + 4 \cdot v_{\mathrm{FAO\_z17}} \Bigr) \\[1ex]
\frac{\mathrm{d} h_{\mathrm{vas\_z18}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z18}}} \Bigl( v_{\mathrm{FLOW\_h\_vas\_z17\_vas\_z18}} - v_{\mathrm{FLOW\_h\_vas\_z18\_vas\_z19}} - v_{\mathrm{BUF\_z18}} + v_{\mathrm{LACEX\_z18}} \\
&\quad {} + 4 \cdot v_{\mathrm{FAO\_z18}} \Bigr) \\[1ex]
\frac{\mathrm{d} h_{\mathrm{vas\_z19}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z19}}} \Bigl( v_{\mathrm{FLOW\_h\_vas\_z18\_vas\_z19}} - v_{\mathrm{FLOW\_h\_vas\_z19\_vas\_z20}} - v_{\mathrm{BUF\_z19}} + v_{\mathrm{LACEX\_z19}} \\
&\quad {} + 4 \cdot v_{\mathrm{FAO\_z19}} \Bigr) \\[1ex]
\frac{\mathrm{d} h_{\mathrm{vas\_z20}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z20}}} \Bigl( v_{\mathrm{FLOW\_h\_vas\_z19\_vas\_z20}} - v_{\mathrm{FLOW\_h\_vas\_z20\_out}} - v_{\mathrm{BUF\_z20}} + v_{\mathrm{LACEX\_z20}} \\
&\quad {} + 4 \cdot v_{\mathrm{FAO\_z20}} \Bigr) \\[1ex]
\frac{\mathrm{d} k_{\mathrm{vas\_z1}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{FLOW\_k\_vas\_z1\_vas\_z2}} + v_{\mathrm{FLOW\_k\_in\_vas\_z1}} + v_{\mathrm{KR\_z1}}}{V_{\mathrm{vas\_z1}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{vas\_z2}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_k\_vas\_z1\_vas\_z2}} - v_{\mathrm{FLOW\_k\_vas\_z2\_vas\_z3}} + v_{\mathrm{KR\_z2}}}{V_{\mathrm{vas\_z2}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{vas\_z3}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_k\_vas\_z2\_vas\_z3}} - v_{\mathrm{FLOW\_k\_vas\_z3\_vas\_z4}} + v_{\mathrm{KR\_z3}}}{V_{\mathrm{vas\_z3}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{vas\_z4}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_k\_vas\_z3\_vas\_z4}} - v_{\mathrm{FLOW\_k\_vas\_z4\_vas\_z5}} + v_{\mathrm{KR\_z4}}}{V_{\mathrm{vas\_z4}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{vas\_z5}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_k\_vas\_z4\_vas\_z5}} - v_{\mathrm{FLOW\_k\_vas\_z5\_vas\_z6}} + v_{\mathrm{KR\_z5}}}{V_{\mathrm{vas\_z5}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{vas\_z6}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_k\_vas\_z5\_vas\_z6}} - v_{\mathrm{FLOW\_k\_vas\_z6\_vas\_z7}} + v_{\mathrm{KR\_z6}}}{V_{\mathrm{vas\_z6}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{vas\_z7}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_k\_vas\_z6\_vas\_z7}} - v_{\mathrm{FLOW\_k\_vas\_z7\_vas\_z8}} + v_{\mathrm{KR\_z7}}}{V_{\mathrm{vas\_z7}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{vas\_z8}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_k\_vas\_z7\_vas\_z8}} - v_{\mathrm{FLOW\_k\_vas\_z8\_vas\_z9}} + v_{\mathrm{KR\_z8}}}{V_{\mathrm{vas\_z8}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{vas\_z9}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_k\_vas\_z8\_vas\_z9}} - v_{\mathrm{FLOW\_k\_vas\_z9\_vas\_z10}} + v_{\mathrm{KR\_z9}}}{V_{\mathrm{vas\_z9}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{vas\_z10}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_k\_vas\_z9\_vas\_z10}} - v_{\mathrm{FLOW\_k\_vas\_z10\_vas\_z11}} + v_{\mathrm{KR\_z10}}}{V_{\mathrm{vas\_z10}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{vas\_z11}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_k\_vas\_z10\_vas\_z11}} - v_{\mathrm{FLOW\_k\_vas\_z11\_vas\_z12}} + v_{\mathrm{KR\_z11}}}{V_{\mathrm{vas\_z11}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{vas\_z12}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_k\_vas\_z11\_vas\_z12}} - v_{\mathrm{FLOW\_k\_vas\_z12\_vas\_z13}} + v_{\mathrm{KR\_z12}}}{V_{\mathrm{vas\_z12}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{vas\_z13}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_k\_vas\_z12\_vas\_z13}} - v_{\mathrm{FLOW\_k\_vas\_z13\_vas\_z14}} + v_{\mathrm{KR\_z13}}}{V_{\mathrm{vas\_z13}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{vas\_z14}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_k\_vas\_z13\_vas\_z14}} - v_{\mathrm{FLOW\_k\_vas\_z14\_vas\_z15}} + v_{\mathrm{KR\_z14}}}{V_{\mathrm{vas\_z14}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{vas\_z15}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_k\_vas\_z14\_vas\_z15}} - v_{\mathrm{FLOW\_k\_vas\_z15\_vas\_z16}} + v_{\mathrm{KR\_z15}}}{V_{\mathrm{vas\_z15}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{vas\_z16}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_k\_vas\_z15\_vas\_z16}} - v_{\mathrm{FLOW\_k\_vas\_z16\_vas\_z17}} + v_{\mathrm{KR\_z16}}}{V_{\mathrm{vas\_z16}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{vas\_z17}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_k\_vas\_z16\_vas\_z17}} - v_{\mathrm{FLOW\_k\_vas\_z17\_vas\_z18}} + v_{\mathrm{KR\_z17}}}{V_{\mathrm{vas\_z17}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{vas\_z18}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_k\_vas\_z17\_vas\_z18}} - v_{\mathrm{FLOW\_k\_vas\_z18\_vas\_z19}} + v_{\mathrm{KR\_z18}}}{V_{\mathrm{vas\_z18}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{vas\_z19}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_k\_vas\_z18\_vas\_z19}} - v_{\mathrm{FLOW\_k\_vas\_z19\_vas\_z20}} + v_{\mathrm{KR\_z19}}}{V_{\mathrm{vas\_z19}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{vas\_z20}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_k\_vas\_z19\_vas\_z20}} - v_{\mathrm{FLOW\_k\_vas\_z20\_out}} + v_{\mathrm{KR\_z20}}}{V_{\mathrm{vas\_z20}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{vas\_z1}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{FLOW\_alt\_vas\_z1\_vas\_z2}} + v_{\mathrm{FLOW\_alt\_in\_vas\_z1}} + v_{\mathrm{ALTR\_z1}}}{V_{\mathrm{vas\_z1}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{vas\_z2}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_alt\_vas\_z1\_vas\_z2}} - v_{\mathrm{FLOW\_alt\_vas\_z2\_vas\_z3}} + v_{\mathrm{ALTR\_z2}}}{V_{\mathrm{vas\_z2}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{vas\_z3}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_alt\_vas\_z2\_vas\_z3}} - v_{\mathrm{FLOW\_alt\_vas\_z3\_vas\_z4}} + v_{\mathrm{ALTR\_z3}}}{V_{\mathrm{vas\_z3}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{vas\_z4}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_alt\_vas\_z3\_vas\_z4}} - v_{\mathrm{FLOW\_alt\_vas\_z4\_vas\_z5}} + v_{\mathrm{ALTR\_z4}}}{V_{\mathrm{vas\_z4}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{vas\_z5}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_alt\_vas\_z4\_vas\_z5}} - v_{\mathrm{FLOW\_alt\_vas\_z5\_vas\_z6}} + v_{\mathrm{ALTR\_z5}}}{V_{\mathrm{vas\_z5}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{vas\_z6}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_alt\_vas\_z5\_vas\_z6}} - v_{\mathrm{FLOW\_alt\_vas\_z6\_vas\_z7}} + v_{\mathrm{ALTR\_z6}}}{V_{\mathrm{vas\_z6}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{vas\_z7}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_alt\_vas\_z6\_vas\_z7}} - v_{\mathrm{FLOW\_alt\_vas\_z7\_vas\_z8}} + v_{\mathrm{ALTR\_z7}}}{V_{\mathrm{vas\_z7}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{vas\_z8}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_alt\_vas\_z7\_vas\_z8}} - v_{\mathrm{FLOW\_alt\_vas\_z8\_vas\_z9}} + v_{\mathrm{ALTR\_z8}}}{V_{\mathrm{vas\_z8}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{vas\_z9}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_alt\_vas\_z8\_vas\_z9}} - v_{\mathrm{FLOW\_alt\_vas\_z9\_vas\_z10}} + v_{\mathrm{ALTR\_z9}}}{V_{\mathrm{vas\_z9}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{vas\_z10}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_alt\_vas\_z9\_vas\_z10}} - v_{\mathrm{FLOW\_alt\_vas\_z10\_vas\_z11}} + v_{\mathrm{ALTR\_z10}}}{V_{\mathrm{vas\_z10}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{vas\_z11}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_alt\_vas\_z10\_vas\_z11}} - v_{\mathrm{FLOW\_alt\_vas\_z11\_vas\_z12}} + v_{\mathrm{ALTR\_z11}}}{V_{\mathrm{vas\_z11}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{vas\_z12}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_alt\_vas\_z11\_vas\_z12}} - v_{\mathrm{FLOW\_alt\_vas\_z12\_vas\_z13}} + v_{\mathrm{ALTR\_z12}}}{V_{\mathrm{vas\_z12}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{vas\_z13}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_alt\_vas\_z12\_vas\_z13}} - v_{\mathrm{FLOW\_alt\_vas\_z13\_vas\_z14}} + v_{\mathrm{ALTR\_z13}}}{V_{\mathrm{vas\_z13}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{vas\_z14}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_alt\_vas\_z13\_vas\_z14}} - v_{\mathrm{FLOW\_alt\_vas\_z14\_vas\_z15}} + v_{\mathrm{ALTR\_z14}}}{V_{\mathrm{vas\_z14}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{vas\_z15}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_alt\_vas\_z14\_vas\_z15}} - v_{\mathrm{FLOW\_alt\_vas\_z15\_vas\_z16}} + v_{\mathrm{ALTR\_z15}}}{V_{\mathrm{vas\_z15}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{vas\_z16}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_alt\_vas\_z15\_vas\_z16}} - v_{\mathrm{FLOW\_alt\_vas\_z16\_vas\_z17}} + v_{\mathrm{ALTR\_z16}}}{V_{\mathrm{vas\_z16}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{vas\_z17}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_alt\_vas\_z16\_vas\_z17}} - v_{\mathrm{FLOW\_alt\_vas\_z17\_vas\_z18}} + v_{\mathrm{ALTR\_z17}}}{V_{\mathrm{vas\_z17}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{vas\_z18}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_alt\_vas\_z17\_vas\_z18}} - v_{\mathrm{FLOW\_alt\_vas\_z18\_vas\_z19}} + v_{\mathrm{ALTR\_z18}}}{V_{\mathrm{vas\_z18}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{vas\_z19}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_alt\_vas\_z18\_vas\_z19}} - v_{\mathrm{FLOW\_alt\_vas\_z19\_vas\_z20}} + v_{\mathrm{ALTR\_z19}}}{V_{\mathrm{vas\_z19}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{vas\_z20}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_alt\_vas\_z19\_vas\_z20}} - v_{\mathrm{FLOW\_alt\_vas\_z20\_out}} + v_{\mathrm{ALTR\_z20}}}{V_{\mathrm{vas\_z20}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{vas\_z1}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{FLOW\_ast\_vas\_z1\_vas\_z2}} + v_{\mathrm{FLOW\_ast\_in\_vas\_z1}} + v_{\mathrm{ASTR\_z1}}}{V_{\mathrm{vas\_z1}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{vas\_z2}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_ast\_vas\_z1\_vas\_z2}} - v_{\mathrm{FLOW\_ast\_vas\_z2\_vas\_z3}} + v_{\mathrm{ASTR\_z2}}}{V_{\mathrm{vas\_z2}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{vas\_z3}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_ast\_vas\_z2\_vas\_z3}} - v_{\mathrm{FLOW\_ast\_vas\_z3\_vas\_z4}} + v_{\mathrm{ASTR\_z3}}}{V_{\mathrm{vas\_z3}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{vas\_z4}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_ast\_vas\_z3\_vas\_z4}} - v_{\mathrm{FLOW\_ast\_vas\_z4\_vas\_z5}} + v_{\mathrm{ASTR\_z4}}}{V_{\mathrm{vas\_z4}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{vas\_z5}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_ast\_vas\_z4\_vas\_z5}} - v_{\mathrm{FLOW\_ast\_vas\_z5\_vas\_z6}} + v_{\mathrm{ASTR\_z5}}}{V_{\mathrm{vas\_z5}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{vas\_z6}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_ast\_vas\_z5\_vas\_z6}} - v_{\mathrm{FLOW\_ast\_vas\_z6\_vas\_z7}} + v_{\mathrm{ASTR\_z6}}}{V_{\mathrm{vas\_z6}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{vas\_z7}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_ast\_vas\_z6\_vas\_z7}} - v_{\mathrm{FLOW\_ast\_vas\_z7\_vas\_z8}} + v_{\mathrm{ASTR\_z7}}}{V_{\mathrm{vas\_z7}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{vas\_z8}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_ast\_vas\_z7\_vas\_z8}} - v_{\mathrm{FLOW\_ast\_vas\_z8\_vas\_z9}} + v_{\mathrm{ASTR\_z8}}}{V_{\mathrm{vas\_z8}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{vas\_z9}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_ast\_vas\_z8\_vas\_z9}} - v_{\mathrm{FLOW\_ast\_vas\_z9\_vas\_z10}} + v_{\mathrm{ASTR\_z9}}}{V_{\mathrm{vas\_z9}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{vas\_z10}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_ast\_vas\_z9\_vas\_z10}} - v_{\mathrm{FLOW\_ast\_vas\_z10\_vas\_z11}} + v_{\mathrm{ASTR\_z10}}}{V_{\mathrm{vas\_z10}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{vas\_z11}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_ast\_vas\_z10\_vas\_z11}} - v_{\mathrm{FLOW\_ast\_vas\_z11\_vas\_z12}} + v_{\mathrm{ASTR\_z11}}}{V_{\mathrm{vas\_z11}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{vas\_z12}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_ast\_vas\_z11\_vas\_z12}} - v_{\mathrm{FLOW\_ast\_vas\_z12\_vas\_z13}} + v_{\mathrm{ASTR\_z12}}}{V_{\mathrm{vas\_z12}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{vas\_z13}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_ast\_vas\_z12\_vas\_z13}} - v_{\mathrm{FLOW\_ast\_vas\_z13\_vas\_z14}} + v_{\mathrm{ASTR\_z13}}}{V_{\mathrm{vas\_z13}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{vas\_z14}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_ast\_vas\_z13\_vas\_z14}} - v_{\mathrm{FLOW\_ast\_vas\_z14\_vas\_z15}} + v_{\mathrm{ASTR\_z14}}}{V_{\mathrm{vas\_z14}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{vas\_z15}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_ast\_vas\_z14\_vas\_z15}} - v_{\mathrm{FLOW\_ast\_vas\_z15\_vas\_z16}} + v_{\mathrm{ASTR\_z15}}}{V_{\mathrm{vas\_z15}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{vas\_z16}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_ast\_vas\_z15\_vas\_z16}} - v_{\mathrm{FLOW\_ast\_vas\_z16\_vas\_z17}} + v_{\mathrm{ASTR\_z16}}}{V_{\mathrm{vas\_z16}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{vas\_z17}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_ast\_vas\_z16\_vas\_z17}} - v_{\mathrm{FLOW\_ast\_vas\_z17\_vas\_z18}} + v_{\mathrm{ASTR\_z17}}}{V_{\mathrm{vas\_z17}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{vas\_z18}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_ast\_vas\_z17\_vas\_z18}} - v_{\mathrm{FLOW\_ast\_vas\_z18\_vas\_z19}} + v_{\mathrm{ASTR\_z18}}}{V_{\mathrm{vas\_z18}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{vas\_z19}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_ast\_vas\_z18\_vas\_z19}} - v_{\mathrm{FLOW\_ast\_vas\_z19\_vas\_z20}} + v_{\mathrm{ASTR\_z19}}}{V_{\mathrm{vas\_z19}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{vas\_z20}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_ast\_vas\_z19\_vas\_z20}} - v_{\mathrm{FLOW\_ast\_vas\_z20\_out}} + v_{\mathrm{ASTR\_z20}}}{V_{\mathrm{vas\_z20}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{vas\_z1}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{FLOW\_ldh\_vas\_z1\_vas\_z2}} + v_{\mathrm{FLOW\_ldh\_in\_vas\_z1}} + v_{\mathrm{LDHR\_z1}}}{V_{\mathrm{vas\_z1}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{vas\_z2}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_ldh\_vas\_z1\_vas\_z2}} - v_{\mathrm{FLOW\_ldh\_vas\_z2\_vas\_z3}} + v_{\mathrm{LDHR\_z2}}}{V_{\mathrm{vas\_z2}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{vas\_z3}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_ldh\_vas\_z2\_vas\_z3}} - v_{\mathrm{FLOW\_ldh\_vas\_z3\_vas\_z4}} + v_{\mathrm{LDHR\_z3}}}{V_{\mathrm{vas\_z3}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{vas\_z4}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_ldh\_vas\_z3\_vas\_z4}} - v_{\mathrm{FLOW\_ldh\_vas\_z4\_vas\_z5}} + v_{\mathrm{LDHR\_z4}}}{V_{\mathrm{vas\_z4}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{vas\_z5}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_ldh\_vas\_z4\_vas\_z5}} - v_{\mathrm{FLOW\_ldh\_vas\_z5\_vas\_z6}} + v_{\mathrm{LDHR\_z5}}}{V_{\mathrm{vas\_z5}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{vas\_z6}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_ldh\_vas\_z5\_vas\_z6}} - v_{\mathrm{FLOW\_ldh\_vas\_z6\_vas\_z7}} + v_{\mathrm{LDHR\_z6}}}{V_{\mathrm{vas\_z6}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{vas\_z7}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_ldh\_vas\_z6\_vas\_z7}} - v_{\mathrm{FLOW\_ldh\_vas\_z7\_vas\_z8}} + v_{\mathrm{LDHR\_z7}}}{V_{\mathrm{vas\_z7}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{vas\_z8}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_ldh\_vas\_z7\_vas\_z8}} - v_{\mathrm{FLOW\_ldh\_vas\_z8\_vas\_z9}} + v_{\mathrm{LDHR\_z8}}}{V_{\mathrm{vas\_z8}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{vas\_z9}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_ldh\_vas\_z8\_vas\_z9}} - v_{\mathrm{FLOW\_ldh\_vas\_z9\_vas\_z10}} + v_{\mathrm{LDHR\_z9}}}{V_{\mathrm{vas\_z9}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{vas\_z10}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_ldh\_vas\_z9\_vas\_z10}} - v_{\mathrm{FLOW\_ldh\_vas\_z10\_vas\_z11}} + v_{\mathrm{LDHR\_z10}}}{V_{\mathrm{vas\_z10}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{vas\_z11}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_ldh\_vas\_z10\_vas\_z11}} - v_{\mathrm{FLOW\_ldh\_vas\_z11\_vas\_z12}} + v_{\mathrm{LDHR\_z11}}}{V_{\mathrm{vas\_z11}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{vas\_z12}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_ldh\_vas\_z11\_vas\_z12}} - v_{\mathrm{FLOW\_ldh\_vas\_z12\_vas\_z13}} + v_{\mathrm{LDHR\_z12}}}{V_{\mathrm{vas\_z12}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{vas\_z13}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_ldh\_vas\_z12\_vas\_z13}} - v_{\mathrm{FLOW\_ldh\_vas\_z13\_vas\_z14}} + v_{\mathrm{LDHR\_z13}}}{V_{\mathrm{vas\_z13}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{vas\_z14}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_ldh\_vas\_z13\_vas\_z14}} - v_{\mathrm{FLOW\_ldh\_vas\_z14\_vas\_z15}} + v_{\mathrm{LDHR\_z14}}}{V_{\mathrm{vas\_z14}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{vas\_z15}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_ldh\_vas\_z14\_vas\_z15}} - v_{\mathrm{FLOW\_ldh\_vas\_z15\_vas\_z16}} + v_{\mathrm{LDHR\_z15}}}{V_{\mathrm{vas\_z15}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{vas\_z16}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_ldh\_vas\_z15\_vas\_z16}} - v_{\mathrm{FLOW\_ldh\_vas\_z16\_vas\_z17}} + v_{\mathrm{LDHR\_z16}}}{V_{\mathrm{vas\_z16}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{vas\_z17}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_ldh\_vas\_z16\_vas\_z17}} - v_{\mathrm{FLOW\_ldh\_vas\_z17\_vas\_z18}} + v_{\mathrm{LDHR\_z17}}}{V_{\mathrm{vas\_z17}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{vas\_z18}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_ldh\_vas\_z17\_vas\_z18}} - v_{\mathrm{FLOW\_ldh\_vas\_z18\_vas\_z19}} + v_{\mathrm{LDHR\_z18}}}{V_{\mathrm{vas\_z18}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{vas\_z19}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_ldh\_vas\_z18\_vas\_z19}} - v_{\mathrm{FLOW\_ldh\_vas\_z19\_vas\_z20}} + v_{\mathrm{LDHR\_z19}}}{V_{\mathrm{vas\_z19}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{vas\_z20}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_ldh\_vas\_z19\_vas\_z20}} - v_{\mathrm{FLOW\_ldh\_vas\_z20\_out}} + v_{\mathrm{LDHR\_z20}}}{V_{\mathrm{vas\_z20}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{damp}_{\mathrm{vas\_z1}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z1}}} \Bigl( -v_{\mathrm{FLOW\_damp\_vas\_z1\_vas\_z2}} + v_{\mathrm{FLOW\_damp\_in\_vas\_z1}} + v_{\mathrm{DAMPR\_z1}} + v_{\mathrm{DAMPD\_z1}} \\
&\quad {} + v_{\mathrm{HMGB1D\_z1}} + v_{\mathrm{HMGB1CD\_z1}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{damp}_{\mathrm{vas\_z2}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z2}}} \Bigl( v_{\mathrm{FLOW\_damp\_vas\_z1\_vas\_z2}} - v_{\mathrm{FLOW\_damp\_vas\_z2\_vas\_z3}} + v_{\mathrm{DAMPR\_z2}} + v_{\mathrm{DAMPD\_z2}} \\
&\quad {} + v_{\mathrm{HMGB1D\_z2}} + v_{\mathrm{HMGB1CD\_z2}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{damp}_{\mathrm{vas\_z3}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z3}}} \Bigl( v_{\mathrm{FLOW\_damp\_vas\_z2\_vas\_z3}} - v_{\mathrm{FLOW\_damp\_vas\_z3\_vas\_z4}} + v_{\mathrm{DAMPR\_z3}} + v_{\mathrm{DAMPD\_z3}} \\
&\quad {} + v_{\mathrm{HMGB1D\_z3}} + v_{\mathrm{HMGB1CD\_z3}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{damp}_{\mathrm{vas\_z4}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z4}}} \Bigl( v_{\mathrm{FLOW\_damp\_vas\_z3\_vas\_z4}} - v_{\mathrm{FLOW\_damp\_vas\_z4\_vas\_z5}} + v_{\mathrm{DAMPR\_z4}} + v_{\mathrm{DAMPD\_z4}} \\
&\quad {} + v_{\mathrm{HMGB1D\_z4}} + v_{\mathrm{HMGB1CD\_z4}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{damp}_{\mathrm{vas\_z5}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z5}}} \Bigl( v_{\mathrm{FLOW\_damp\_vas\_z4\_vas\_z5}} - v_{\mathrm{FLOW\_damp\_vas\_z5\_vas\_z6}} + v_{\mathrm{DAMPR\_z5}} + v_{\mathrm{DAMPD\_z5}} \\
&\quad {} + v_{\mathrm{HMGB1D\_z5}} + v_{\mathrm{HMGB1CD\_z5}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{damp}_{\mathrm{vas\_z6}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z6}}} \Bigl( v_{\mathrm{FLOW\_damp\_vas\_z5\_vas\_z6}} - v_{\mathrm{FLOW\_damp\_vas\_z6\_vas\_z7}} + v_{\mathrm{DAMPR\_z6}} + v_{\mathrm{DAMPD\_z6}} \\
&\quad {} + v_{\mathrm{HMGB1D\_z6}} + v_{\mathrm{HMGB1CD\_z6}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{damp}_{\mathrm{vas\_z7}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z7}}} \Bigl( v_{\mathrm{FLOW\_damp\_vas\_z6\_vas\_z7}} - v_{\mathrm{FLOW\_damp\_vas\_z7\_vas\_z8}} + v_{\mathrm{DAMPR\_z7}} + v_{\mathrm{DAMPD\_z7}} \\
&\quad {} + v_{\mathrm{HMGB1D\_z7}} + v_{\mathrm{HMGB1CD\_z7}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{damp}_{\mathrm{vas\_z8}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z8}}} \Bigl( v_{\mathrm{FLOW\_damp\_vas\_z7\_vas\_z8}} - v_{\mathrm{FLOW\_damp\_vas\_z8\_vas\_z9}} + v_{\mathrm{DAMPR\_z8}} + v_{\mathrm{DAMPD\_z8}} \\
&\quad {} + v_{\mathrm{HMGB1D\_z8}} + v_{\mathrm{HMGB1CD\_z8}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{damp}_{\mathrm{vas\_z9}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z9}}} \Bigl( v_{\mathrm{FLOW\_damp\_vas\_z8\_vas\_z9}} - v_{\mathrm{FLOW\_damp\_vas\_z9\_vas\_z10}} + v_{\mathrm{DAMPR\_z9}} + v_{\mathrm{DAMPD\_z9}} \\
&\quad {} + v_{\mathrm{HMGB1D\_z9}} + v_{\mathrm{HMGB1CD\_z9}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{damp}_{\mathrm{vas\_z10}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z10}}} \Bigl( v_{\mathrm{FLOW\_damp\_vas\_z9\_vas\_z10}} - v_{\mathrm{FLOW\_damp\_vas\_z10\_vas\_z11}} + v_{\mathrm{DAMPR\_z10}} + v_{\mathrm{DAMPD\_z10}} \\
&\quad {} + v_{\mathrm{HMGB1D\_z10}} + v_{\mathrm{HMGB1CD\_z10}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{damp}_{\mathrm{vas\_z11}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z11}}} \Bigl( v_{\mathrm{FLOW\_damp\_vas\_z10\_vas\_z11}} - v_{\mathrm{FLOW\_damp\_vas\_z11\_vas\_z12}} + v_{\mathrm{DAMPR\_z11}} + v_{\mathrm{DAMPD\_z11}} \\
&\quad {} + v_{\mathrm{HMGB1D\_z11}} + v_{\mathrm{HMGB1CD\_z11}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{damp}_{\mathrm{vas\_z12}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z12}}} \Bigl( v_{\mathrm{FLOW\_damp\_vas\_z11\_vas\_z12}} - v_{\mathrm{FLOW\_damp\_vas\_z12\_vas\_z13}} + v_{\mathrm{DAMPR\_z12}} + v_{\mathrm{DAMPD\_z12}} \\
&\quad {} + v_{\mathrm{HMGB1D\_z12}} + v_{\mathrm{HMGB1CD\_z12}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{damp}_{\mathrm{vas\_z13}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z13}}} \Bigl( v_{\mathrm{FLOW\_damp\_vas\_z12\_vas\_z13}} - v_{\mathrm{FLOW\_damp\_vas\_z13\_vas\_z14}} + v_{\mathrm{DAMPR\_z13}} + v_{\mathrm{DAMPD\_z13}} \\
&\quad {} + v_{\mathrm{HMGB1D\_z13}} + v_{\mathrm{HMGB1CD\_z13}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{damp}_{\mathrm{vas\_z14}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z14}}} \Bigl( v_{\mathrm{FLOW\_damp\_vas\_z13\_vas\_z14}} - v_{\mathrm{FLOW\_damp\_vas\_z14\_vas\_z15}} + v_{\mathrm{DAMPR\_z14}} + v_{\mathrm{DAMPD\_z14}} \\
&\quad {} + v_{\mathrm{HMGB1D\_z14}} + v_{\mathrm{HMGB1CD\_z14}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{damp}_{\mathrm{vas\_z15}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z15}}} \Bigl( v_{\mathrm{FLOW\_damp\_vas\_z14\_vas\_z15}} - v_{\mathrm{FLOW\_damp\_vas\_z15\_vas\_z16}} + v_{\mathrm{DAMPR\_z15}} + v_{\mathrm{DAMPD\_z15}} \\
&\quad {} + v_{\mathrm{HMGB1D\_z15}} + v_{\mathrm{HMGB1CD\_z15}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{damp}_{\mathrm{vas\_z16}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z16}}} \Bigl( v_{\mathrm{FLOW\_damp\_vas\_z15\_vas\_z16}} - v_{\mathrm{FLOW\_damp\_vas\_z16\_vas\_z17}} + v_{\mathrm{DAMPR\_z16}} + v_{\mathrm{DAMPD\_z16}} \\
&\quad {} + v_{\mathrm{HMGB1D\_z16}} + v_{\mathrm{HMGB1CD\_z16}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{damp}_{\mathrm{vas\_z17}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z17}}} \Bigl( v_{\mathrm{FLOW\_damp\_vas\_z16\_vas\_z17}} - v_{\mathrm{FLOW\_damp\_vas\_z17\_vas\_z18}} + v_{\mathrm{DAMPR\_z17}} + v_{\mathrm{DAMPD\_z17}} \\
&\quad {} + v_{\mathrm{HMGB1D\_z17}} + v_{\mathrm{HMGB1CD\_z17}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{damp}_{\mathrm{vas\_z18}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z18}}} \Bigl( v_{\mathrm{FLOW\_damp\_vas\_z17\_vas\_z18}} - v_{\mathrm{FLOW\_damp\_vas\_z18\_vas\_z19}} + v_{\mathrm{DAMPR\_z18}} + v_{\mathrm{DAMPD\_z18}} \\
&\quad {} + v_{\mathrm{HMGB1D\_z18}} + v_{\mathrm{HMGB1CD\_z18}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{damp}_{\mathrm{vas\_z19}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z19}}} \Bigl( v_{\mathrm{FLOW\_damp\_vas\_z18\_vas\_z19}} - v_{\mathrm{FLOW\_damp\_vas\_z19\_vas\_z20}} + v_{\mathrm{DAMPR\_z19}} + v_{\mathrm{DAMPD\_z19}} \\
&\quad {} + v_{\mathrm{HMGB1D\_z19}} + v_{\mathrm{HMGB1CD\_z19}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{damp}_{\mathrm{vas\_z20}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{vas\_z20}}} \Bigl( v_{\mathrm{FLOW\_damp\_vas\_z19\_vas\_z20}} - v_{\mathrm{FLOW\_damp\_vas\_z20\_out}} + v_{\mathrm{DAMPR\_z20}} + v_{\mathrm{DAMPD\_z20}} \\
&\quad {} + v_{\mathrm{HMGB1D\_z20}} + v_{\mathrm{HMGB1CD\_z20}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{hbo2}_{\mathrm{vas\_z1}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{FLOW\_hbo2\_vas\_z1\_vas\_z2}} + v_{\mathrm{FLOW\_hbo2\_in\_vas\_z1}} + v_{\mathrm{HBEX\_vas\_z1}} - v_{\mathrm{HBUP\_z1}}}{V_{\mathrm{vas\_z1}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hbo2}_{\mathrm{vas\_z2}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_hbo2\_vas\_z1\_vas\_z2}} - v_{\mathrm{FLOW\_hbo2\_vas\_z2\_vas\_z3}} + v_{\mathrm{HBEX\_vas\_z2}} - v_{\mathrm{HBUP\_z2}}}{V_{\mathrm{vas\_z2}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hbo2}_{\mathrm{vas\_z3}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_hbo2\_vas\_z2\_vas\_z3}} - v_{\mathrm{FLOW\_hbo2\_vas\_z3\_vas\_z4}} + v_{\mathrm{HBEX\_vas\_z3}} - v_{\mathrm{HBUP\_z3}}}{V_{\mathrm{vas\_z3}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hbo2}_{\mathrm{vas\_z4}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_hbo2\_vas\_z3\_vas\_z4}} - v_{\mathrm{FLOW\_hbo2\_vas\_z4\_vas\_z5}} + v_{\mathrm{HBEX\_vas\_z4}} - v_{\mathrm{HBUP\_z4}}}{V_{\mathrm{vas\_z4}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hbo2}_{\mathrm{vas\_z5}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_hbo2\_vas\_z4\_vas\_z5}} - v_{\mathrm{FLOW\_hbo2\_vas\_z5\_vas\_z6}} + v_{\mathrm{HBEX\_vas\_z5}} - v_{\mathrm{HBUP\_z5}}}{V_{\mathrm{vas\_z5}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hbo2}_{\mathrm{vas\_z6}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_hbo2\_vas\_z5\_vas\_z6}} - v_{\mathrm{FLOW\_hbo2\_vas\_z6\_vas\_z7}} + v_{\mathrm{HBEX\_vas\_z6}} - v_{\mathrm{HBUP\_z6}}}{V_{\mathrm{vas\_z6}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hbo2}_{\mathrm{vas\_z7}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_hbo2\_vas\_z6\_vas\_z7}} - v_{\mathrm{FLOW\_hbo2\_vas\_z7\_vas\_z8}} + v_{\mathrm{HBEX\_vas\_z7}} - v_{\mathrm{HBUP\_z7}}}{V_{\mathrm{vas\_z7}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hbo2}_{\mathrm{vas\_z8}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_hbo2\_vas\_z7\_vas\_z8}} - v_{\mathrm{FLOW\_hbo2\_vas\_z8\_vas\_z9}} + v_{\mathrm{HBEX\_vas\_z8}} - v_{\mathrm{HBUP\_z8}}}{V_{\mathrm{vas\_z8}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hbo2}_{\mathrm{vas\_z9}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_hbo2\_vas\_z8\_vas\_z9}} - v_{\mathrm{FLOW\_hbo2\_vas\_z9\_vas\_z10}} + v_{\mathrm{HBEX\_vas\_z9}} - v_{\mathrm{HBUP\_z9}}}{V_{\mathrm{vas\_z9}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hbo2}_{\mathrm{vas\_z10}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_hbo2\_vas\_z9\_vas\_z10}} - v_{\mathrm{FLOW\_hbo2\_vas\_z10\_vas\_z11}} + v_{\mathrm{HBEX\_vas\_z10}} - v_{\mathrm{HBUP\_z10}}}{V_{\mathrm{vas\_z10}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hbo2}_{\mathrm{vas\_z11}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_hbo2\_vas\_z10\_vas\_z11}} - v_{\mathrm{FLOW\_hbo2\_vas\_z11\_vas\_z12}} + v_{\mathrm{HBEX\_vas\_z11}} - v_{\mathrm{HBUP\_z11}}}{V_{\mathrm{vas\_z11}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hbo2}_{\mathrm{vas\_z12}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_hbo2\_vas\_z11\_vas\_z12}} - v_{\mathrm{FLOW\_hbo2\_vas\_z12\_vas\_z13}} + v_{\mathrm{HBEX\_vas\_z12}} - v_{\mathrm{HBUP\_z12}}}{V_{\mathrm{vas\_z12}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hbo2}_{\mathrm{vas\_z13}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_hbo2\_vas\_z12\_vas\_z13}} - v_{\mathrm{FLOW\_hbo2\_vas\_z13\_vas\_z14}} + v_{\mathrm{HBEX\_vas\_z13}} - v_{\mathrm{HBUP\_z13}}}{V_{\mathrm{vas\_z13}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hbo2}_{\mathrm{vas\_z14}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_hbo2\_vas\_z13\_vas\_z14}} - v_{\mathrm{FLOW\_hbo2\_vas\_z14\_vas\_z15}} + v_{\mathrm{HBEX\_vas\_z14}} - v_{\mathrm{HBUP\_z14}}}{V_{\mathrm{vas\_z14}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hbo2}_{\mathrm{vas\_z15}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_hbo2\_vas\_z14\_vas\_z15}} - v_{\mathrm{FLOW\_hbo2\_vas\_z15\_vas\_z16}} + v_{\mathrm{HBEX\_vas\_z15}} - v_{\mathrm{HBUP\_z15}}}{V_{\mathrm{vas\_z15}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hbo2}_{\mathrm{vas\_z16}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_hbo2\_vas\_z15\_vas\_z16}} - v_{\mathrm{FLOW\_hbo2\_vas\_z16\_vas\_z17}} + v_{\mathrm{HBEX\_vas\_z16}} - v_{\mathrm{HBUP\_z16}}}{V_{\mathrm{vas\_z16}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hbo2}_{\mathrm{vas\_z17}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_hbo2\_vas\_z16\_vas\_z17}} - v_{\mathrm{FLOW\_hbo2\_vas\_z17\_vas\_z18}} + v_{\mathrm{HBEX\_vas\_z17}} - v_{\mathrm{HBUP\_z17}}}{V_{\mathrm{vas\_z17}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hbo2}_{\mathrm{vas\_z18}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_hbo2\_vas\_z17\_vas\_z18}} - v_{\mathrm{FLOW\_hbo2\_vas\_z18\_vas\_z19}} + v_{\mathrm{HBEX\_vas\_z18}} - v_{\mathrm{HBUP\_z18}}}{V_{\mathrm{vas\_z18}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hbo2}_{\mathrm{vas\_z19}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_hbo2\_vas\_z18\_vas\_z19}} - v_{\mathrm{FLOW\_hbo2\_vas\_z19\_vas\_z20}} + v_{\mathrm{HBEX\_vas\_z19}} - v_{\mathrm{HBUP\_z19}}}{V_{\mathrm{vas\_z19}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hbo2}_{\mathrm{vas\_z20}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_hbo2\_vas\_z19\_vas\_z20}} - v_{\mathrm{FLOW\_hbo2\_vas\_z20\_out}} + v_{\mathrm{HBEX\_vas\_z20}} - v_{\mathrm{HBUP\_z20}}}{V_{\mathrm{vas\_z20}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{tca}_{\mathrm{vas\_z1}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{FLOW\_tca\_vas\_z1\_vas\_z2}} + v_{\mathrm{FLOW\_tca\_in\_vas\_z1}} - v_{\mathrm{NTCP\_z1}}}{V_{\mathrm{vas\_z1}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{tca}_{\mathrm{vas\_z2}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_tca\_vas\_z1\_vas\_z2}} - v_{\mathrm{FLOW\_tca\_vas\_z2\_vas\_z3}} - v_{\mathrm{NTCP\_z2}}}{V_{\mathrm{vas\_z2}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{tca}_{\mathrm{vas\_z3}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_tca\_vas\_z2\_vas\_z3}} - v_{\mathrm{FLOW\_tca\_vas\_z3\_vas\_z4}} - v_{\mathrm{NTCP\_z3}}}{V_{\mathrm{vas\_z3}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{tca}_{\mathrm{vas\_z4}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_tca\_vas\_z3\_vas\_z4}} - v_{\mathrm{FLOW\_tca\_vas\_z4\_vas\_z5}} - v_{\mathrm{NTCP\_z4}}}{V_{\mathrm{vas\_z4}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{tca}_{\mathrm{vas\_z5}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_tca\_vas\_z4\_vas\_z5}} - v_{\mathrm{FLOW\_tca\_vas\_z5\_vas\_z6}} - v_{\mathrm{NTCP\_z5}}}{V_{\mathrm{vas\_z5}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{tca}_{\mathrm{vas\_z6}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_tca\_vas\_z5\_vas\_z6}} - v_{\mathrm{FLOW\_tca\_vas\_z6\_vas\_z7}} - v_{\mathrm{NTCP\_z6}}}{V_{\mathrm{vas\_z6}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{tca}_{\mathrm{vas\_z7}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_tca\_vas\_z6\_vas\_z7}} - v_{\mathrm{FLOW\_tca\_vas\_z7\_vas\_z8}} - v_{\mathrm{NTCP\_z7}}}{V_{\mathrm{vas\_z7}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{tca}_{\mathrm{vas\_z8}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_tca\_vas\_z7\_vas\_z8}} - v_{\mathrm{FLOW\_tca\_vas\_z8\_vas\_z9}} - v_{\mathrm{NTCP\_z8}}}{V_{\mathrm{vas\_z8}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{tca}_{\mathrm{vas\_z9}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_tca\_vas\_z8\_vas\_z9}} - v_{\mathrm{FLOW\_tca\_vas\_z9\_vas\_z10}} - v_{\mathrm{NTCP\_z9}}}{V_{\mathrm{vas\_z9}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{tca}_{\mathrm{vas\_z10}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_tca\_vas\_z9\_vas\_z10}} - v_{\mathrm{FLOW\_tca\_vas\_z10\_vas\_z11}} - v_{\mathrm{NTCP\_z10}}}{V_{\mathrm{vas\_z10}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{tca}_{\mathrm{vas\_z11}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_tca\_vas\_z10\_vas\_z11}} - v_{\mathrm{FLOW\_tca\_vas\_z11\_vas\_z12}} - v_{\mathrm{NTCP\_z11}}}{V_{\mathrm{vas\_z11}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{tca}_{\mathrm{vas\_z12}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_tca\_vas\_z11\_vas\_z12}} - v_{\mathrm{FLOW\_tca\_vas\_z12\_vas\_z13}} - v_{\mathrm{NTCP\_z12}}}{V_{\mathrm{vas\_z12}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{tca}_{\mathrm{vas\_z13}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_tca\_vas\_z12\_vas\_z13}} - v_{\mathrm{FLOW\_tca\_vas\_z13\_vas\_z14}} - v_{\mathrm{NTCP\_z13}}}{V_{\mathrm{vas\_z13}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{tca}_{\mathrm{vas\_z14}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_tca\_vas\_z13\_vas\_z14}} - v_{\mathrm{FLOW\_tca\_vas\_z14\_vas\_z15}} - v_{\mathrm{NTCP\_z14}}}{V_{\mathrm{vas\_z14}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{tca}_{\mathrm{vas\_z15}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_tca\_vas\_z14\_vas\_z15}} - v_{\mathrm{FLOW\_tca\_vas\_z15\_vas\_z16}} - v_{\mathrm{NTCP\_z15}}}{V_{\mathrm{vas\_z15}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{tca}_{\mathrm{vas\_z16}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_tca\_vas\_z15\_vas\_z16}} - v_{\mathrm{FLOW\_tca\_vas\_z16\_vas\_z17}} - v_{\mathrm{NTCP\_z16}}}{V_{\mathrm{vas\_z16}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{tca}_{\mathrm{vas\_z17}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_tca\_vas\_z16\_vas\_z17}} - v_{\mathrm{FLOW\_tca\_vas\_z17\_vas\_z18}} - v_{\mathrm{NTCP\_z17}}}{V_{\mathrm{vas\_z17}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{tca}_{\mathrm{vas\_z18}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_tca\_vas\_z17\_vas\_z18}} - v_{\mathrm{FLOW\_tca\_vas\_z18\_vas\_z19}} - v_{\mathrm{NTCP\_z18}}}{V_{\mathrm{vas\_z18}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{tca}_{\mathrm{vas\_z19}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_tca\_vas\_z18\_vas\_z19}} - v_{\mathrm{FLOW\_tca\_vas\_z19\_vas\_z20}} - v_{\mathrm{NTCP\_z19}}}{V_{\mathrm{vas\_z19}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{tca}_{\mathrm{vas\_z20}}}{\mathrm{d} t} &= \frac{v_{\mathrm{FLOW\_tca\_vas\_z19\_vas\_z20}} - v_{\mathrm{FLOW\_tca\_vas\_z20\_out}} - v_{\mathrm{NTCP\_z20}}}{V_{\mathrm{vas\_z20}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glc}_{\mathrm{z1\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GLCIM\_z1}} + v_{\mathrm{GLGP\_z1}} - v_{\mathrm{GLC2PYR\_z1}} - v_{\mathrm{PPP\_z1}}}{V_{\mathrm{cell\_z1}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glyc}_{\mathrm{z1\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{GLGP\_z1}}}{V_{\mathrm{cell\_z1}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{o2}_{\mathrm{z1\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z1}}} \Bigl( v_{\mathrm{HBUP\_z1}} + v_{\mathrm{O2IM\_z1}} - 0.5 \cdot v_{\mathrm{OXPHOS\_z1}} - v_{\mathrm{ROSP\_z1}} \\
&\quad {} - 0.5 \cdot v_{\mathrm{SDH\_z1}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{pyr}_{\mathrm{z1\_cell}}}{\mathrm{d} t} &= \frac{2 \cdot v_{\mathrm{GLC2PYR\_z1}} - v_{\mathrm{LDH\_z1}} - v_{\mathrm{TCA\_z1}}}{V_{\mathrm{cell\_z1}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{lac}_{\mathrm{z1\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{LACEX\_z1}} + v_{\mathrm{LDH\_z1}}}{V_{\mathrm{cell\_z1}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{atp}_{\mathrm{z1\_cell}}}{\mathrm{d} t} &= \frac{2 \cdot v_{\mathrm{GLC2PYR\_z1}} - v_{\mathrm{ATPU\_z1}} + 3 \cdot v_{\mathrm{OXPHOS\_z1}} - v_{\mathrm{REP\_z1}}}{V_{\mathrm{cell\_z1}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{adp}_{\mathrm{z1\_cell}}}{\mathrm{d} t} &= \frac{-2 \cdot v_{\mathrm{GLC2PYR\_z1}} + v_{\mathrm{ATPU\_z1}} - 3 \cdot v_{\mathrm{OXPHOS\_z1}} + v_{\mathrm{REP\_z1}}}{V_{\mathrm{cell\_z1}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{nad}_{\mathrm{z1\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z1}}} \Bigl( -2 \cdot v_{\mathrm{GLC2PYR\_z1}} + v_{\mathrm{LDH\_z1}} - 5 \cdot v_{\mathrm{TCA\_z1}} + v_{\mathrm{OXPHOS\_z1}} \\
&\quad {} + v_{\mathrm{ROSP\_z1}} - 14 \cdot v_{\mathrm{FAO\_z1}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadh}_{\mathrm{z1\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z1}}} \Bigl( 2 \cdot v_{\mathrm{GLC2PYR\_z1}} - v_{\mathrm{LDH\_z1}} + 5 \cdot v_{\mathrm{TCA\_z1}} - v_{\mathrm{OXPHOS\_z1}} \\
&\quad {} - v_{\mathrm{ROSP\_z1}} + 14 \cdot v_{\mathrm{FAO\_z1}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadp}_{\mathrm{z1\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GR\_z1}} - 12 \cdot v_{\mathrm{PPP\_z1}}}{V_{\mathrm{cell\_z1}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadph}_{\mathrm{z1\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{GR\_z1}} + 12 \cdot v_{\mathrm{PPP\_z1}}}{V_{\mathrm{cell\_z1}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ros}_{\mathrm{z1\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ROSP\_z1}} - v_{\mathrm{ROSDETOX\_z1}} + v_{\mathrm{RET\_z1}}}{V_{\mathrm{cell\_z1}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{gsh}_{\mathrm{z1\_cell}}}{\mathrm{d} t} &= \frac{-2 \cdot v_{\mathrm{ROSDETOX\_z1}} + 2 \cdot v_{\mathrm{GR\_z1}}}{V_{\mathrm{cell\_z1}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{gssg}_{\mathrm{z1\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ROSDETOX\_z1}} - v_{\mathrm{GR\_z1}}}{V_{\mathrm{cell\_z1}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{z1\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{KD\_z1}}}{V_{\mathrm{cell\_z1}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{z1\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{ALTD\_z1}}}{V_{\mathrm{cell\_z1}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{z1\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{ASTD\_z1}}}{V_{\mathrm{cell\_z1}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{z1\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{LDHD\_z1}}}{V_{\mathrm{cell\_z1}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{z1\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ALTD\_z1}} - v_{\mathrm{ALTR\_z1}}}{V_{\mathrm{cell\_z1}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{z1\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ASTD\_z1}} - v_{\mathrm{ASTR\_z1}}}{V_{\mathrm{cell\_z1}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{z1\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{LDHD\_z1}} - v_{\mathrm{LDHR\_z1}}}{V_{\mathrm{cell\_z1}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{z1\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{KD\_z1}} - v_{\mathrm{KR\_z1}}}{V_{\mathrm{cell\_z1}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hmgb1}_{\mathrm{z1\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{HMGB1R\_z1}} - v_{\mathrm{HMGB1D\_z1}}}{V_{\mathrm{cell\_z1}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hmgb1c}_{\mathrm{z1\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{DAMPR\_z1}} + v_{\mathrm{HMGB1R\_z1}} - v_{\mathrm{HMGB1CD\_z1}}}{V_{\mathrm{cell\_z1}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{bsc}_{\mathrm{z1\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{NTCP\_z1}} - v_{\mathrm{BSEP\_z1}}}{V_{\mathrm{cell\_z1}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{suc}_{\mathrm{z1\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{SDH\_z1}}}{V_{\mathrm{cell\_z1}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{fa}_{\mathrm{z1\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{FAO\_z1}}}{V_{\mathrm{cell\_z1}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glc}_{\mathrm{z2\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GLCIM\_z2}} + v_{\mathrm{GLGP\_z2}} - v_{\mathrm{GLC2PYR\_z2}} - v_{\mathrm{PPP\_z2}}}{V_{\mathrm{cell\_z2}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glyc}_{\mathrm{z2\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{GLGP\_z2}}}{V_{\mathrm{cell\_z2}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{o2}_{\mathrm{z2\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z2}}} \Bigl( v_{\mathrm{HBUP\_z2}} + v_{\mathrm{O2IM\_z2}} - 0.5 \cdot v_{\mathrm{OXPHOS\_z2}} - v_{\mathrm{ROSP\_z2}} \\
&\quad {} - 0.5 \cdot v_{\mathrm{SDH\_z2}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{pyr}_{\mathrm{z2\_cell}}}{\mathrm{d} t} &= \frac{2 \cdot v_{\mathrm{GLC2PYR\_z2}} - v_{\mathrm{LDH\_z2}} - v_{\mathrm{TCA\_z2}}}{V_{\mathrm{cell\_z2}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{lac}_{\mathrm{z2\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{LACEX\_z2}} + v_{\mathrm{LDH\_z2}}}{V_{\mathrm{cell\_z2}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{atp}_{\mathrm{z2\_cell}}}{\mathrm{d} t} &= \frac{2 \cdot v_{\mathrm{GLC2PYR\_z2}} - v_{\mathrm{ATPU\_z2}} + 3 \cdot v_{\mathrm{OXPHOS\_z2}} - v_{\mathrm{REP\_z2}}}{V_{\mathrm{cell\_z2}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{adp}_{\mathrm{z2\_cell}}}{\mathrm{d} t} &= \frac{-2 \cdot v_{\mathrm{GLC2PYR\_z2}} + v_{\mathrm{ATPU\_z2}} - 3 \cdot v_{\mathrm{OXPHOS\_z2}} + v_{\mathrm{REP\_z2}}}{V_{\mathrm{cell\_z2}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{nad}_{\mathrm{z2\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z2}}} \Bigl( -2 \cdot v_{\mathrm{GLC2PYR\_z2}} + v_{\mathrm{LDH\_z2}} - 5 \cdot v_{\mathrm{TCA\_z2}} + v_{\mathrm{OXPHOS\_z2}} \\
&\quad {} + v_{\mathrm{ROSP\_z2}} - 14 \cdot v_{\mathrm{FAO\_z2}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadh}_{\mathrm{z2\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z2}}} \Bigl( 2 \cdot v_{\mathrm{GLC2PYR\_z2}} - v_{\mathrm{LDH\_z2}} + 5 \cdot v_{\mathrm{TCA\_z2}} - v_{\mathrm{OXPHOS\_z2}} \\
&\quad {} - v_{\mathrm{ROSP\_z2}} + 14 \cdot v_{\mathrm{FAO\_z2}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadp}_{\mathrm{z2\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GR\_z2}} - 12 \cdot v_{\mathrm{PPP\_z2}}}{V_{\mathrm{cell\_z2}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadph}_{\mathrm{z2\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{GR\_z2}} + 12 \cdot v_{\mathrm{PPP\_z2}}}{V_{\mathrm{cell\_z2}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ros}_{\mathrm{z2\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ROSP\_z2}} - v_{\mathrm{ROSDETOX\_z2}} + v_{\mathrm{RET\_z2}}}{V_{\mathrm{cell\_z2}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{gsh}_{\mathrm{z2\_cell}}}{\mathrm{d} t} &= \frac{-2 \cdot v_{\mathrm{ROSDETOX\_z2}} + 2 \cdot v_{\mathrm{GR\_z2}}}{V_{\mathrm{cell\_z2}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{gssg}_{\mathrm{z2\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ROSDETOX\_z2}} - v_{\mathrm{GR\_z2}}}{V_{\mathrm{cell\_z2}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{z2\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{KD\_z2}}}{V_{\mathrm{cell\_z2}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{z2\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{ALTD\_z2}}}{V_{\mathrm{cell\_z2}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{z2\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{ASTD\_z2}}}{V_{\mathrm{cell\_z2}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{z2\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{LDHD\_z2}}}{V_{\mathrm{cell\_z2}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{z2\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ALTD\_z2}} - v_{\mathrm{ALTR\_z2}}}{V_{\mathrm{cell\_z2}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{z2\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ASTD\_z2}} - v_{\mathrm{ASTR\_z2}}}{V_{\mathrm{cell\_z2}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{z2\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{LDHD\_z2}} - v_{\mathrm{LDHR\_z2}}}{V_{\mathrm{cell\_z2}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{z2\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{KD\_z2}} - v_{\mathrm{KR\_z2}}}{V_{\mathrm{cell\_z2}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hmgb1}_{\mathrm{z2\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{HMGB1R\_z2}} - v_{\mathrm{HMGB1D\_z2}}}{V_{\mathrm{cell\_z2}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hmgb1c}_{\mathrm{z2\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{DAMPR\_z2}} + v_{\mathrm{HMGB1R\_z2}} - v_{\mathrm{HMGB1CD\_z2}}}{V_{\mathrm{cell\_z2}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{bsc}_{\mathrm{z2\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{NTCP\_z2}} - v_{\mathrm{BSEP\_z2}}}{V_{\mathrm{cell\_z2}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{suc}_{\mathrm{z2\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{SDH\_z2}}}{V_{\mathrm{cell\_z2}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{fa}_{\mathrm{z2\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{FAO\_z2}}}{V_{\mathrm{cell\_z2}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glc}_{\mathrm{z3\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GLCIM\_z3}} + v_{\mathrm{GLGP\_z3}} - v_{\mathrm{GLC2PYR\_z3}} - v_{\mathrm{PPP\_z3}}}{V_{\mathrm{cell\_z3}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glyc}_{\mathrm{z3\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{GLGP\_z3}}}{V_{\mathrm{cell\_z3}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{o2}_{\mathrm{z3\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z3}}} \Bigl( v_{\mathrm{HBUP\_z3}} + v_{\mathrm{O2IM\_z3}} - 0.5 \cdot v_{\mathrm{OXPHOS\_z3}} - v_{\mathrm{ROSP\_z3}} \\
&\quad {} - 0.5 \cdot v_{\mathrm{SDH\_z3}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{pyr}_{\mathrm{z3\_cell}}}{\mathrm{d} t} &= \frac{2 \cdot v_{\mathrm{GLC2PYR\_z3}} - v_{\mathrm{LDH\_z3}} - v_{\mathrm{TCA\_z3}}}{V_{\mathrm{cell\_z3}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{lac}_{\mathrm{z3\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{LACEX\_z3}} + v_{\mathrm{LDH\_z3}}}{V_{\mathrm{cell\_z3}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{atp}_{\mathrm{z3\_cell}}}{\mathrm{d} t} &= \frac{2 \cdot v_{\mathrm{GLC2PYR\_z3}} - v_{\mathrm{ATPU\_z3}} + 3 \cdot v_{\mathrm{OXPHOS\_z3}} - v_{\mathrm{REP\_z3}}}{V_{\mathrm{cell\_z3}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{adp}_{\mathrm{z3\_cell}}}{\mathrm{d} t} &= \frac{-2 \cdot v_{\mathrm{GLC2PYR\_z3}} + v_{\mathrm{ATPU\_z3}} - 3 \cdot v_{\mathrm{OXPHOS\_z3}} + v_{\mathrm{REP\_z3}}}{V_{\mathrm{cell\_z3}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{nad}_{\mathrm{z3\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z3}}} \Bigl( -2 \cdot v_{\mathrm{GLC2PYR\_z3}} + v_{\mathrm{LDH\_z3}} - 5 \cdot v_{\mathrm{TCA\_z3}} + v_{\mathrm{OXPHOS\_z3}} \\
&\quad {} + v_{\mathrm{ROSP\_z3}} - 14 \cdot v_{\mathrm{FAO\_z3}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadh}_{\mathrm{z3\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z3}}} \Bigl( 2 \cdot v_{\mathrm{GLC2PYR\_z3}} - v_{\mathrm{LDH\_z3}} + 5 \cdot v_{\mathrm{TCA\_z3}} - v_{\mathrm{OXPHOS\_z3}} \\
&\quad {} - v_{\mathrm{ROSP\_z3}} + 14 \cdot v_{\mathrm{FAO\_z3}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadp}_{\mathrm{z3\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GR\_z3}} - 12 \cdot v_{\mathrm{PPP\_z3}}}{V_{\mathrm{cell\_z3}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadph}_{\mathrm{z3\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{GR\_z3}} + 12 \cdot v_{\mathrm{PPP\_z3}}}{V_{\mathrm{cell\_z3}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ros}_{\mathrm{z3\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ROSP\_z3}} - v_{\mathrm{ROSDETOX\_z3}} + v_{\mathrm{RET\_z3}}}{V_{\mathrm{cell\_z3}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{gsh}_{\mathrm{z3\_cell}}}{\mathrm{d} t} &= \frac{-2 \cdot v_{\mathrm{ROSDETOX\_z3}} + 2 \cdot v_{\mathrm{GR\_z3}}}{V_{\mathrm{cell\_z3}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{gssg}_{\mathrm{z3\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ROSDETOX\_z3}} - v_{\mathrm{GR\_z3}}}{V_{\mathrm{cell\_z3}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{z3\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{KD\_z3}}}{V_{\mathrm{cell\_z3}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{z3\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{ALTD\_z3}}}{V_{\mathrm{cell\_z3}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{z3\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{ASTD\_z3}}}{V_{\mathrm{cell\_z3}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{z3\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{LDHD\_z3}}}{V_{\mathrm{cell\_z3}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{z3\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ALTD\_z3}} - v_{\mathrm{ALTR\_z3}}}{V_{\mathrm{cell\_z3}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{z3\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ASTD\_z3}} - v_{\mathrm{ASTR\_z3}}}{V_{\mathrm{cell\_z3}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{z3\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{LDHD\_z3}} - v_{\mathrm{LDHR\_z3}}}{V_{\mathrm{cell\_z3}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{z3\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{KD\_z3}} - v_{\mathrm{KR\_z3}}}{V_{\mathrm{cell\_z3}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hmgb1}_{\mathrm{z3\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{HMGB1R\_z3}} - v_{\mathrm{HMGB1D\_z3}}}{V_{\mathrm{cell\_z3}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hmgb1c}_{\mathrm{z3\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{DAMPR\_z3}} + v_{\mathrm{HMGB1R\_z3}} - v_{\mathrm{HMGB1CD\_z3}}}{V_{\mathrm{cell\_z3}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{bsc}_{\mathrm{z3\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{NTCP\_z3}} - v_{\mathrm{BSEP\_z3}}}{V_{\mathrm{cell\_z3}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{suc}_{\mathrm{z3\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{SDH\_z3}}}{V_{\mathrm{cell\_z3}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{fa}_{\mathrm{z3\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{FAO\_z3}}}{V_{\mathrm{cell\_z3}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glc}_{\mathrm{z4\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GLCIM\_z4}} + v_{\mathrm{GLGP\_z4}} - v_{\mathrm{GLC2PYR\_z4}} - v_{\mathrm{PPP\_z4}}}{V_{\mathrm{cell\_z4}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glyc}_{\mathrm{z4\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{GLGP\_z4}}}{V_{\mathrm{cell\_z4}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{o2}_{\mathrm{z4\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z4}}} \Bigl( v_{\mathrm{HBUP\_z4}} + v_{\mathrm{O2IM\_z4}} - 0.5 \cdot v_{\mathrm{OXPHOS\_z4}} - v_{\mathrm{ROSP\_z4}} \\
&\quad {} - 0.5 \cdot v_{\mathrm{SDH\_z4}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{pyr}_{\mathrm{z4\_cell}}}{\mathrm{d} t} &= \frac{2 \cdot v_{\mathrm{GLC2PYR\_z4}} - v_{\mathrm{LDH\_z4}} - v_{\mathrm{TCA\_z4}}}{V_{\mathrm{cell\_z4}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{lac}_{\mathrm{z4\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{LACEX\_z4}} + v_{\mathrm{LDH\_z4}}}{V_{\mathrm{cell\_z4}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{atp}_{\mathrm{z4\_cell}}}{\mathrm{d} t} &= \frac{2 \cdot v_{\mathrm{GLC2PYR\_z4}} - v_{\mathrm{ATPU\_z4}} + 3 \cdot v_{\mathrm{OXPHOS\_z4}} - v_{\mathrm{REP\_z4}}}{V_{\mathrm{cell\_z4}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{adp}_{\mathrm{z4\_cell}}}{\mathrm{d} t} &= \frac{-2 \cdot v_{\mathrm{GLC2PYR\_z4}} + v_{\mathrm{ATPU\_z4}} - 3 \cdot v_{\mathrm{OXPHOS\_z4}} + v_{\mathrm{REP\_z4}}}{V_{\mathrm{cell\_z4}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{nad}_{\mathrm{z4\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z4}}} \Bigl( -2 \cdot v_{\mathrm{GLC2PYR\_z4}} + v_{\mathrm{LDH\_z4}} - 5 \cdot v_{\mathrm{TCA\_z4}} + v_{\mathrm{OXPHOS\_z4}} \\
&\quad {} + v_{\mathrm{ROSP\_z4}} - 14 \cdot v_{\mathrm{FAO\_z4}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadh}_{\mathrm{z4\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z4}}} \Bigl( 2 \cdot v_{\mathrm{GLC2PYR\_z4}} - v_{\mathrm{LDH\_z4}} + 5 \cdot v_{\mathrm{TCA\_z4}} - v_{\mathrm{OXPHOS\_z4}} \\
&\quad {} - v_{\mathrm{ROSP\_z4}} + 14 \cdot v_{\mathrm{FAO\_z4}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadp}_{\mathrm{z4\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GR\_z4}} - 12 \cdot v_{\mathrm{PPP\_z4}}}{V_{\mathrm{cell\_z4}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadph}_{\mathrm{z4\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{GR\_z4}} + 12 \cdot v_{\mathrm{PPP\_z4}}}{V_{\mathrm{cell\_z4}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ros}_{\mathrm{z4\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ROSP\_z4}} - v_{\mathrm{ROSDETOX\_z4}} + v_{\mathrm{RET\_z4}}}{V_{\mathrm{cell\_z4}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{gsh}_{\mathrm{z4\_cell}}}{\mathrm{d} t} &= \frac{-2 \cdot v_{\mathrm{ROSDETOX\_z4}} + 2 \cdot v_{\mathrm{GR\_z4}}}{V_{\mathrm{cell\_z4}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{gssg}_{\mathrm{z4\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ROSDETOX\_z4}} - v_{\mathrm{GR\_z4}}}{V_{\mathrm{cell\_z4}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{z4\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{KD\_z4}}}{V_{\mathrm{cell\_z4}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{z4\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{ALTD\_z4}}}{V_{\mathrm{cell\_z4}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{z4\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{ASTD\_z4}}}{V_{\mathrm{cell\_z4}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{z4\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{LDHD\_z4}}}{V_{\mathrm{cell\_z4}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{z4\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ALTD\_z4}} - v_{\mathrm{ALTR\_z4}}}{V_{\mathrm{cell\_z4}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{z4\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ASTD\_z4}} - v_{\mathrm{ASTR\_z4}}}{V_{\mathrm{cell\_z4}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{z4\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{LDHD\_z4}} - v_{\mathrm{LDHR\_z4}}}{V_{\mathrm{cell\_z4}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{z4\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{KD\_z4}} - v_{\mathrm{KR\_z4}}}{V_{\mathrm{cell\_z4}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hmgb1}_{\mathrm{z4\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{HMGB1R\_z4}} - v_{\mathrm{HMGB1D\_z4}}}{V_{\mathrm{cell\_z4}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hmgb1c}_{\mathrm{z4\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{DAMPR\_z4}} + v_{\mathrm{HMGB1R\_z4}} - v_{\mathrm{HMGB1CD\_z4}}}{V_{\mathrm{cell\_z4}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{bsc}_{\mathrm{z4\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{NTCP\_z4}} - v_{\mathrm{BSEP\_z4}}}{V_{\mathrm{cell\_z4}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{suc}_{\mathrm{z4\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{SDH\_z4}}}{V_{\mathrm{cell\_z4}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{fa}_{\mathrm{z4\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{FAO\_z4}}}{V_{\mathrm{cell\_z4}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glc}_{\mathrm{z5\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GLCIM\_z5}} + v_{\mathrm{GLGP\_z5}} - v_{\mathrm{GLC2PYR\_z5}} - v_{\mathrm{PPP\_z5}}}{V_{\mathrm{cell\_z5}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glyc}_{\mathrm{z5\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{GLGP\_z5}}}{V_{\mathrm{cell\_z5}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{o2}_{\mathrm{z5\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z5}}} \Bigl( v_{\mathrm{HBUP\_z5}} + v_{\mathrm{O2IM\_z5}} - 0.5 \cdot v_{\mathrm{OXPHOS\_z5}} - v_{\mathrm{ROSP\_z5}} \\
&\quad {} - 0.5 \cdot v_{\mathrm{SDH\_z5}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{pyr}_{\mathrm{z5\_cell}}}{\mathrm{d} t} &= \frac{2 \cdot v_{\mathrm{GLC2PYR\_z5}} - v_{\mathrm{LDH\_z5}} - v_{\mathrm{TCA\_z5}}}{V_{\mathrm{cell\_z5}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{lac}_{\mathrm{z5\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{LACEX\_z5}} + v_{\mathrm{LDH\_z5}}}{V_{\mathrm{cell\_z5}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{atp}_{\mathrm{z5\_cell}}}{\mathrm{d} t} &= \frac{2 \cdot v_{\mathrm{GLC2PYR\_z5}} - v_{\mathrm{ATPU\_z5}} + 3 \cdot v_{\mathrm{OXPHOS\_z5}} - v_{\mathrm{REP\_z5}}}{V_{\mathrm{cell\_z5}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{adp}_{\mathrm{z5\_cell}}}{\mathrm{d} t} &= \frac{-2 \cdot v_{\mathrm{GLC2PYR\_z5}} + v_{\mathrm{ATPU\_z5}} - 3 \cdot v_{\mathrm{OXPHOS\_z5}} + v_{\mathrm{REP\_z5}}}{V_{\mathrm{cell\_z5}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{nad}_{\mathrm{z5\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z5}}} \Bigl( -2 \cdot v_{\mathrm{GLC2PYR\_z5}} + v_{\mathrm{LDH\_z5}} - 5 \cdot v_{\mathrm{TCA\_z5}} + v_{\mathrm{OXPHOS\_z5}} \\
&\quad {} + v_{\mathrm{ROSP\_z5}} - 14 \cdot v_{\mathrm{FAO\_z5}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadh}_{\mathrm{z5\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z5}}} \Bigl( 2 \cdot v_{\mathrm{GLC2PYR\_z5}} - v_{\mathrm{LDH\_z5}} + 5 \cdot v_{\mathrm{TCA\_z5}} - v_{\mathrm{OXPHOS\_z5}} \\
&\quad {} - v_{\mathrm{ROSP\_z5}} + 14 \cdot v_{\mathrm{FAO\_z5}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadp}_{\mathrm{z5\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GR\_z5}} - 12 \cdot v_{\mathrm{PPP\_z5}}}{V_{\mathrm{cell\_z5}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadph}_{\mathrm{z5\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{GR\_z5}} + 12 \cdot v_{\mathrm{PPP\_z5}}}{V_{\mathrm{cell\_z5}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ros}_{\mathrm{z5\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ROSP\_z5}} - v_{\mathrm{ROSDETOX\_z5}} + v_{\mathrm{RET\_z5}}}{V_{\mathrm{cell\_z5}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{gsh}_{\mathrm{z5\_cell}}}{\mathrm{d} t} &= \frac{-2 \cdot v_{\mathrm{ROSDETOX\_z5}} + 2 \cdot v_{\mathrm{GR\_z5}}}{V_{\mathrm{cell\_z5}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{gssg}_{\mathrm{z5\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ROSDETOX\_z5}} - v_{\mathrm{GR\_z5}}}{V_{\mathrm{cell\_z5}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{z5\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{KD\_z5}}}{V_{\mathrm{cell\_z5}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{z5\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{ALTD\_z5}}}{V_{\mathrm{cell\_z5}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{z5\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{ASTD\_z5}}}{V_{\mathrm{cell\_z5}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{z5\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{LDHD\_z5}}}{V_{\mathrm{cell\_z5}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{z5\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ALTD\_z5}} - v_{\mathrm{ALTR\_z5}}}{V_{\mathrm{cell\_z5}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{z5\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ASTD\_z5}} - v_{\mathrm{ASTR\_z5}}}{V_{\mathrm{cell\_z5}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{z5\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{LDHD\_z5}} - v_{\mathrm{LDHR\_z5}}}{V_{\mathrm{cell\_z5}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{z5\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{KD\_z5}} - v_{\mathrm{KR\_z5}}}{V_{\mathrm{cell\_z5}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hmgb1}_{\mathrm{z5\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{HMGB1R\_z5}} - v_{\mathrm{HMGB1D\_z5}}}{V_{\mathrm{cell\_z5}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hmgb1c}_{\mathrm{z5\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{DAMPR\_z5}} + v_{\mathrm{HMGB1R\_z5}} - v_{\mathrm{HMGB1CD\_z5}}}{V_{\mathrm{cell\_z5}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{bsc}_{\mathrm{z5\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{NTCP\_z5}} - v_{\mathrm{BSEP\_z5}}}{V_{\mathrm{cell\_z5}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{suc}_{\mathrm{z5\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{SDH\_z5}}}{V_{\mathrm{cell\_z5}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{fa}_{\mathrm{z5\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{FAO\_z5}}}{V_{\mathrm{cell\_z5}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glc}_{\mathrm{z6\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GLCIM\_z6}} + v_{\mathrm{GLGP\_z6}} - v_{\mathrm{GLC2PYR\_z6}} - v_{\mathrm{PPP\_z6}}}{V_{\mathrm{cell\_z6}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glyc}_{\mathrm{z6\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{GLGP\_z6}}}{V_{\mathrm{cell\_z6}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{o2}_{\mathrm{z6\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z6}}} \Bigl( v_{\mathrm{HBUP\_z6}} + v_{\mathrm{O2IM\_z6}} - 0.5 \cdot v_{\mathrm{OXPHOS\_z6}} - v_{\mathrm{ROSP\_z6}} \\
&\quad {} - 0.5 \cdot v_{\mathrm{SDH\_z6}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{pyr}_{\mathrm{z6\_cell}}}{\mathrm{d} t} &= \frac{2 \cdot v_{\mathrm{GLC2PYR\_z6}} - v_{\mathrm{LDH\_z6}} - v_{\mathrm{TCA\_z6}}}{V_{\mathrm{cell\_z6}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{lac}_{\mathrm{z6\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{LACEX\_z6}} + v_{\mathrm{LDH\_z6}}}{V_{\mathrm{cell\_z6}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{atp}_{\mathrm{z6\_cell}}}{\mathrm{d} t} &= \frac{2 \cdot v_{\mathrm{GLC2PYR\_z6}} - v_{\mathrm{ATPU\_z6}} + 3 \cdot v_{\mathrm{OXPHOS\_z6}} - v_{\mathrm{REP\_z6}}}{V_{\mathrm{cell\_z6}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{adp}_{\mathrm{z6\_cell}}}{\mathrm{d} t} &= \frac{-2 \cdot v_{\mathrm{GLC2PYR\_z6}} + v_{\mathrm{ATPU\_z6}} - 3 \cdot v_{\mathrm{OXPHOS\_z6}} + v_{\mathrm{REP\_z6}}}{V_{\mathrm{cell\_z6}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{nad}_{\mathrm{z6\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z6}}} \Bigl( -2 \cdot v_{\mathrm{GLC2PYR\_z6}} + v_{\mathrm{LDH\_z6}} - 5 \cdot v_{\mathrm{TCA\_z6}} + v_{\mathrm{OXPHOS\_z6}} \\
&\quad {} + v_{\mathrm{ROSP\_z6}} - 14 \cdot v_{\mathrm{FAO\_z6}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadh}_{\mathrm{z6\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z6}}} \Bigl( 2 \cdot v_{\mathrm{GLC2PYR\_z6}} - v_{\mathrm{LDH\_z6}} + 5 \cdot v_{\mathrm{TCA\_z6}} - v_{\mathrm{OXPHOS\_z6}} \\
&\quad {} - v_{\mathrm{ROSP\_z6}} + 14 \cdot v_{\mathrm{FAO\_z6}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadp}_{\mathrm{z6\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GR\_z6}} - 12 \cdot v_{\mathrm{PPP\_z6}}}{V_{\mathrm{cell\_z6}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadph}_{\mathrm{z6\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{GR\_z6}} + 12 \cdot v_{\mathrm{PPP\_z6}}}{V_{\mathrm{cell\_z6}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ros}_{\mathrm{z6\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ROSP\_z6}} - v_{\mathrm{ROSDETOX\_z6}} + v_{\mathrm{RET\_z6}}}{V_{\mathrm{cell\_z6}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{gsh}_{\mathrm{z6\_cell}}}{\mathrm{d} t} &= \frac{-2 \cdot v_{\mathrm{ROSDETOX\_z6}} + 2 \cdot v_{\mathrm{GR\_z6}}}{V_{\mathrm{cell\_z6}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{gssg}_{\mathrm{z6\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ROSDETOX\_z6}} - v_{\mathrm{GR\_z6}}}{V_{\mathrm{cell\_z6}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{z6\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{KD\_z6}}}{V_{\mathrm{cell\_z6}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{z6\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{ALTD\_z6}}}{V_{\mathrm{cell\_z6}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{z6\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{ASTD\_z6}}}{V_{\mathrm{cell\_z6}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{z6\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{LDHD\_z6}}}{V_{\mathrm{cell\_z6}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{z6\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ALTD\_z6}} - v_{\mathrm{ALTR\_z6}}}{V_{\mathrm{cell\_z6}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{z6\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ASTD\_z6}} - v_{\mathrm{ASTR\_z6}}}{V_{\mathrm{cell\_z6}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{z6\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{LDHD\_z6}} - v_{\mathrm{LDHR\_z6}}}{V_{\mathrm{cell\_z6}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{z6\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{KD\_z6}} - v_{\mathrm{KR\_z6}}}{V_{\mathrm{cell\_z6}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hmgb1}_{\mathrm{z6\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{HMGB1R\_z6}} - v_{\mathrm{HMGB1D\_z6}}}{V_{\mathrm{cell\_z6}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hmgb1c}_{\mathrm{z6\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{DAMPR\_z6}} + v_{\mathrm{HMGB1R\_z6}} - v_{\mathrm{HMGB1CD\_z6}}}{V_{\mathrm{cell\_z6}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{bsc}_{\mathrm{z6\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{NTCP\_z6}} - v_{\mathrm{BSEP\_z6}}}{V_{\mathrm{cell\_z6}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{suc}_{\mathrm{z6\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{SDH\_z6}}}{V_{\mathrm{cell\_z6}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{fa}_{\mathrm{z6\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{FAO\_z6}}}{V_{\mathrm{cell\_z6}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glc}_{\mathrm{z7\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GLCIM\_z7}} + v_{\mathrm{GLGP\_z7}} - v_{\mathrm{GLC2PYR\_z7}} - v_{\mathrm{PPP\_z7}}}{V_{\mathrm{cell\_z7}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glyc}_{\mathrm{z7\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{GLGP\_z7}}}{V_{\mathrm{cell\_z7}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{o2}_{\mathrm{z7\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z7}}} \Bigl( v_{\mathrm{HBUP\_z7}} + v_{\mathrm{O2IM\_z7}} - 0.5 \cdot v_{\mathrm{OXPHOS\_z7}} - v_{\mathrm{ROSP\_z7}} \\
&\quad {} - 0.5 \cdot v_{\mathrm{SDH\_z7}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{pyr}_{\mathrm{z7\_cell}}}{\mathrm{d} t} &= \frac{2 \cdot v_{\mathrm{GLC2PYR\_z7}} - v_{\mathrm{LDH\_z7}} - v_{\mathrm{TCA\_z7}}}{V_{\mathrm{cell\_z7}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{lac}_{\mathrm{z7\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{LACEX\_z7}} + v_{\mathrm{LDH\_z7}}}{V_{\mathrm{cell\_z7}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{atp}_{\mathrm{z7\_cell}}}{\mathrm{d} t} &= \frac{2 \cdot v_{\mathrm{GLC2PYR\_z7}} - v_{\mathrm{ATPU\_z7}} + 3 \cdot v_{\mathrm{OXPHOS\_z7}} - v_{\mathrm{REP\_z7}}}{V_{\mathrm{cell\_z7}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{adp}_{\mathrm{z7\_cell}}}{\mathrm{d} t} &= \frac{-2 \cdot v_{\mathrm{GLC2PYR\_z7}} + v_{\mathrm{ATPU\_z7}} - 3 \cdot v_{\mathrm{OXPHOS\_z7}} + v_{\mathrm{REP\_z7}}}{V_{\mathrm{cell\_z7}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{nad}_{\mathrm{z7\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z7}}} \Bigl( -2 \cdot v_{\mathrm{GLC2PYR\_z7}} + v_{\mathrm{LDH\_z7}} - 5 \cdot v_{\mathrm{TCA\_z7}} + v_{\mathrm{OXPHOS\_z7}} \\
&\quad {} + v_{\mathrm{ROSP\_z7}} - 14 \cdot v_{\mathrm{FAO\_z7}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadh}_{\mathrm{z7\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z7}}} \Bigl( 2 \cdot v_{\mathrm{GLC2PYR\_z7}} - v_{\mathrm{LDH\_z7}} + 5 \cdot v_{\mathrm{TCA\_z7}} - v_{\mathrm{OXPHOS\_z7}} \\
&\quad {} - v_{\mathrm{ROSP\_z7}} + 14 \cdot v_{\mathrm{FAO\_z7}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadp}_{\mathrm{z7\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GR\_z7}} - 12 \cdot v_{\mathrm{PPP\_z7}}}{V_{\mathrm{cell\_z7}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadph}_{\mathrm{z7\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{GR\_z7}} + 12 \cdot v_{\mathrm{PPP\_z7}}}{V_{\mathrm{cell\_z7}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ros}_{\mathrm{z7\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ROSP\_z7}} - v_{\mathrm{ROSDETOX\_z7}} + v_{\mathrm{RET\_z7}}}{V_{\mathrm{cell\_z7}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{gsh}_{\mathrm{z7\_cell}}}{\mathrm{d} t} &= \frac{-2 \cdot v_{\mathrm{ROSDETOX\_z7}} + 2 \cdot v_{\mathrm{GR\_z7}}}{V_{\mathrm{cell\_z7}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{gssg}_{\mathrm{z7\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ROSDETOX\_z7}} - v_{\mathrm{GR\_z7}}}{V_{\mathrm{cell\_z7}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{z7\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{KD\_z7}}}{V_{\mathrm{cell\_z7}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{z7\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{ALTD\_z7}}}{V_{\mathrm{cell\_z7}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{z7\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{ASTD\_z7}}}{V_{\mathrm{cell\_z7}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{z7\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{LDHD\_z7}}}{V_{\mathrm{cell\_z7}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{z7\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ALTD\_z7}} - v_{\mathrm{ALTR\_z7}}}{V_{\mathrm{cell\_z7}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{z7\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ASTD\_z7}} - v_{\mathrm{ASTR\_z7}}}{V_{\mathrm{cell\_z7}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{z7\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{LDHD\_z7}} - v_{\mathrm{LDHR\_z7}}}{V_{\mathrm{cell\_z7}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{z7\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{KD\_z7}} - v_{\mathrm{KR\_z7}}}{V_{\mathrm{cell\_z7}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hmgb1}_{\mathrm{z7\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{HMGB1R\_z7}} - v_{\mathrm{HMGB1D\_z7}}}{V_{\mathrm{cell\_z7}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hmgb1c}_{\mathrm{z7\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{DAMPR\_z7}} + v_{\mathrm{HMGB1R\_z7}} - v_{\mathrm{HMGB1CD\_z7}}}{V_{\mathrm{cell\_z7}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{bsc}_{\mathrm{z7\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{NTCP\_z7}} - v_{\mathrm{BSEP\_z7}}}{V_{\mathrm{cell\_z7}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{suc}_{\mathrm{z7\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{SDH\_z7}}}{V_{\mathrm{cell\_z7}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{fa}_{\mathrm{z7\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{FAO\_z7}}}{V_{\mathrm{cell\_z7}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glc}_{\mathrm{z8\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GLCIM\_z8}} + v_{\mathrm{GLGP\_z8}} - v_{\mathrm{GLC2PYR\_z8}} - v_{\mathrm{PPP\_z8}}}{V_{\mathrm{cell\_z8}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glyc}_{\mathrm{z8\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{GLGP\_z8}}}{V_{\mathrm{cell\_z8}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{o2}_{\mathrm{z8\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z8}}} \Bigl( v_{\mathrm{HBUP\_z8}} + v_{\mathrm{O2IM\_z8}} - 0.5 \cdot v_{\mathrm{OXPHOS\_z8}} - v_{\mathrm{ROSP\_z8}} \\
&\quad {} - 0.5 \cdot v_{\mathrm{SDH\_z8}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{pyr}_{\mathrm{z8\_cell}}}{\mathrm{d} t} &= \frac{2 \cdot v_{\mathrm{GLC2PYR\_z8}} - v_{\mathrm{LDH\_z8}} - v_{\mathrm{TCA\_z8}}}{V_{\mathrm{cell\_z8}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{lac}_{\mathrm{z8\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{LACEX\_z8}} + v_{\mathrm{LDH\_z8}}}{V_{\mathrm{cell\_z8}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{atp}_{\mathrm{z8\_cell}}}{\mathrm{d} t} &= \frac{2 \cdot v_{\mathrm{GLC2PYR\_z8}} - v_{\mathrm{ATPU\_z8}} + 3 \cdot v_{\mathrm{OXPHOS\_z8}} - v_{\mathrm{REP\_z8}}}{V_{\mathrm{cell\_z8}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{adp}_{\mathrm{z8\_cell}}}{\mathrm{d} t} &= \frac{-2 \cdot v_{\mathrm{GLC2PYR\_z8}} + v_{\mathrm{ATPU\_z8}} - 3 \cdot v_{\mathrm{OXPHOS\_z8}} + v_{\mathrm{REP\_z8}}}{V_{\mathrm{cell\_z8}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{nad}_{\mathrm{z8\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z8}}} \Bigl( -2 \cdot v_{\mathrm{GLC2PYR\_z8}} + v_{\mathrm{LDH\_z8}} - 5 \cdot v_{\mathrm{TCA\_z8}} + v_{\mathrm{OXPHOS\_z8}} \\
&\quad {} + v_{\mathrm{ROSP\_z8}} - 14 \cdot v_{\mathrm{FAO\_z8}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadh}_{\mathrm{z8\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z8}}} \Bigl( 2 \cdot v_{\mathrm{GLC2PYR\_z8}} - v_{\mathrm{LDH\_z8}} + 5 \cdot v_{\mathrm{TCA\_z8}} - v_{\mathrm{OXPHOS\_z8}} \\
&\quad {} - v_{\mathrm{ROSP\_z8}} + 14 \cdot v_{\mathrm{FAO\_z8}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadp}_{\mathrm{z8\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GR\_z8}} - 12 \cdot v_{\mathrm{PPP\_z8}}}{V_{\mathrm{cell\_z8}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadph}_{\mathrm{z8\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{GR\_z8}} + 12 \cdot v_{\mathrm{PPP\_z8}}}{V_{\mathrm{cell\_z8}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ros}_{\mathrm{z8\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ROSP\_z8}} - v_{\mathrm{ROSDETOX\_z8}} + v_{\mathrm{RET\_z8}}}{V_{\mathrm{cell\_z8}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{gsh}_{\mathrm{z8\_cell}}}{\mathrm{d} t} &= \frac{-2 \cdot v_{\mathrm{ROSDETOX\_z8}} + 2 \cdot v_{\mathrm{GR\_z8}}}{V_{\mathrm{cell\_z8}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{gssg}_{\mathrm{z8\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ROSDETOX\_z8}} - v_{\mathrm{GR\_z8}}}{V_{\mathrm{cell\_z8}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{z8\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{KD\_z8}}}{V_{\mathrm{cell\_z8}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{z8\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{ALTD\_z8}}}{V_{\mathrm{cell\_z8}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{z8\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{ASTD\_z8}}}{V_{\mathrm{cell\_z8}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{z8\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{LDHD\_z8}}}{V_{\mathrm{cell\_z8}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{z8\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ALTD\_z8}} - v_{\mathrm{ALTR\_z8}}}{V_{\mathrm{cell\_z8}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{z8\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ASTD\_z8}} - v_{\mathrm{ASTR\_z8}}}{V_{\mathrm{cell\_z8}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{z8\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{LDHD\_z8}} - v_{\mathrm{LDHR\_z8}}}{V_{\mathrm{cell\_z8}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{z8\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{KD\_z8}} - v_{\mathrm{KR\_z8}}}{V_{\mathrm{cell\_z8}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hmgb1}_{\mathrm{z8\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{HMGB1R\_z8}} - v_{\mathrm{HMGB1D\_z8}}}{V_{\mathrm{cell\_z8}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hmgb1c}_{\mathrm{z8\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{DAMPR\_z8}} + v_{\mathrm{HMGB1R\_z8}} - v_{\mathrm{HMGB1CD\_z8}}}{V_{\mathrm{cell\_z8}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{bsc}_{\mathrm{z8\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{NTCP\_z8}} - v_{\mathrm{BSEP\_z8}}}{V_{\mathrm{cell\_z8}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{suc}_{\mathrm{z8\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{SDH\_z8}}}{V_{\mathrm{cell\_z8}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{fa}_{\mathrm{z8\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{FAO\_z8}}}{V_{\mathrm{cell\_z8}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glc}_{\mathrm{z9\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GLCIM\_z9}} + v_{\mathrm{GLGP\_z9}} - v_{\mathrm{GLC2PYR\_z9}} - v_{\mathrm{PPP\_z9}}}{V_{\mathrm{cell\_z9}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glyc}_{\mathrm{z9\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{GLGP\_z9}}}{V_{\mathrm{cell\_z9}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{o2}_{\mathrm{z9\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z9}}} \Bigl( v_{\mathrm{HBUP\_z9}} + v_{\mathrm{O2IM\_z9}} - 0.5 \cdot v_{\mathrm{OXPHOS\_z9}} - v_{\mathrm{ROSP\_z9}} \\
&\quad {} - 0.5 \cdot v_{\mathrm{SDH\_z9}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{pyr}_{\mathrm{z9\_cell}}}{\mathrm{d} t} &= \frac{2 \cdot v_{\mathrm{GLC2PYR\_z9}} - v_{\mathrm{LDH\_z9}} - v_{\mathrm{TCA\_z9}}}{V_{\mathrm{cell\_z9}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{lac}_{\mathrm{z9\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{LACEX\_z9}} + v_{\mathrm{LDH\_z9}}}{V_{\mathrm{cell\_z9}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{atp}_{\mathrm{z9\_cell}}}{\mathrm{d} t} &= \frac{2 \cdot v_{\mathrm{GLC2PYR\_z9}} - v_{\mathrm{ATPU\_z9}} + 3 \cdot v_{\mathrm{OXPHOS\_z9}} - v_{\mathrm{REP\_z9}}}{V_{\mathrm{cell\_z9}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{adp}_{\mathrm{z9\_cell}}}{\mathrm{d} t} &= \frac{-2 \cdot v_{\mathrm{GLC2PYR\_z9}} + v_{\mathrm{ATPU\_z9}} - 3 \cdot v_{\mathrm{OXPHOS\_z9}} + v_{\mathrm{REP\_z9}}}{V_{\mathrm{cell\_z9}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{nad}_{\mathrm{z9\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z9}}} \Bigl( -2 \cdot v_{\mathrm{GLC2PYR\_z9}} + v_{\mathrm{LDH\_z9}} - 5 \cdot v_{\mathrm{TCA\_z9}} + v_{\mathrm{OXPHOS\_z9}} \\
&\quad {} + v_{\mathrm{ROSP\_z9}} - 14 \cdot v_{\mathrm{FAO\_z9}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadh}_{\mathrm{z9\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z9}}} \Bigl( 2 \cdot v_{\mathrm{GLC2PYR\_z9}} - v_{\mathrm{LDH\_z9}} + 5 \cdot v_{\mathrm{TCA\_z9}} - v_{\mathrm{OXPHOS\_z9}} \\
&\quad {} - v_{\mathrm{ROSP\_z9}} + 14 \cdot v_{\mathrm{FAO\_z9}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadp}_{\mathrm{z9\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GR\_z9}} - 12 \cdot v_{\mathrm{PPP\_z9}}}{V_{\mathrm{cell\_z9}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadph}_{\mathrm{z9\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{GR\_z9}} + 12 \cdot v_{\mathrm{PPP\_z9}}}{V_{\mathrm{cell\_z9}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ros}_{\mathrm{z9\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ROSP\_z9}} - v_{\mathrm{ROSDETOX\_z9}} + v_{\mathrm{RET\_z9}}}{V_{\mathrm{cell\_z9}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{gsh}_{\mathrm{z9\_cell}}}{\mathrm{d} t} &= \frac{-2 \cdot v_{\mathrm{ROSDETOX\_z9}} + 2 \cdot v_{\mathrm{GR\_z9}}}{V_{\mathrm{cell\_z9}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{gssg}_{\mathrm{z9\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ROSDETOX\_z9}} - v_{\mathrm{GR\_z9}}}{V_{\mathrm{cell\_z9}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{z9\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{KD\_z9}}}{V_{\mathrm{cell\_z9}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{z9\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{ALTD\_z9}}}{V_{\mathrm{cell\_z9}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{z9\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{ASTD\_z9}}}{V_{\mathrm{cell\_z9}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{z9\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{LDHD\_z9}}}{V_{\mathrm{cell\_z9}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{z9\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ALTD\_z9}} - v_{\mathrm{ALTR\_z9}}}{V_{\mathrm{cell\_z9}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{z9\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ASTD\_z9}} - v_{\mathrm{ASTR\_z9}}}{V_{\mathrm{cell\_z9}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{z9\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{LDHD\_z9}} - v_{\mathrm{LDHR\_z9}}}{V_{\mathrm{cell\_z9}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{z9\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{KD\_z9}} - v_{\mathrm{KR\_z9}}}{V_{\mathrm{cell\_z9}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hmgb1}_{\mathrm{z9\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{HMGB1R\_z9}} - v_{\mathrm{HMGB1D\_z9}}}{V_{\mathrm{cell\_z9}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hmgb1c}_{\mathrm{z9\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{DAMPR\_z9}} + v_{\mathrm{HMGB1R\_z9}} - v_{\mathrm{HMGB1CD\_z9}}}{V_{\mathrm{cell\_z9}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{bsc}_{\mathrm{z9\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{NTCP\_z9}} - v_{\mathrm{BSEP\_z9}}}{V_{\mathrm{cell\_z9}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{suc}_{\mathrm{z9\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{SDH\_z9}}}{V_{\mathrm{cell\_z9}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{fa}_{\mathrm{z9\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{FAO\_z9}}}{V_{\mathrm{cell\_z9}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glc}_{\mathrm{z10\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GLCIM\_z10}} + v_{\mathrm{GLGP\_z10}} - v_{\mathrm{GLC2PYR\_z10}} - v_{\mathrm{PPP\_z10}}}{V_{\mathrm{cell\_z10}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glyc}_{\mathrm{z10\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{GLGP\_z10}}}{V_{\mathrm{cell\_z10}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{o2}_{\mathrm{z10\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z10}}} \Bigl( v_{\mathrm{HBUP\_z10}} + v_{\mathrm{O2IM\_z10}} - 0.5 \cdot v_{\mathrm{OXPHOS\_z10}} - v_{\mathrm{ROSP\_z10}} \\
&\quad {} - 0.5 \cdot v_{\mathrm{SDH\_z10}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{pyr}_{\mathrm{z10\_cell}}}{\mathrm{d} t} &= \frac{2 \cdot v_{\mathrm{GLC2PYR\_z10}} - v_{\mathrm{LDH\_z10}} - v_{\mathrm{TCA\_z10}}}{V_{\mathrm{cell\_z10}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{lac}_{\mathrm{z10\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{LACEX\_z10}} + v_{\mathrm{LDH\_z10}}}{V_{\mathrm{cell\_z10}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{atp}_{\mathrm{z10\_cell}}}{\mathrm{d} t} &= \frac{2 \cdot v_{\mathrm{GLC2PYR\_z10}} - v_{\mathrm{ATPU\_z10}} + 3 \cdot v_{\mathrm{OXPHOS\_z10}} - v_{\mathrm{REP\_z10}}}{V_{\mathrm{cell\_z10}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{adp}_{\mathrm{z10\_cell}}}{\mathrm{d} t} &= \frac{-2 \cdot v_{\mathrm{GLC2PYR\_z10}} + v_{\mathrm{ATPU\_z10}} - 3 \cdot v_{\mathrm{OXPHOS\_z10}} + v_{\mathrm{REP\_z10}}}{V_{\mathrm{cell\_z10}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{nad}_{\mathrm{z10\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z10}}} \Bigl( -2 \cdot v_{\mathrm{GLC2PYR\_z10}} + v_{\mathrm{LDH\_z10}} - 5 \cdot v_{\mathrm{TCA\_z10}} + v_{\mathrm{OXPHOS\_z10}} \\
&\quad {} + v_{\mathrm{ROSP\_z10}} - 14 \cdot v_{\mathrm{FAO\_z10}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadh}_{\mathrm{z10\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z10}}} \Bigl( 2 \cdot v_{\mathrm{GLC2PYR\_z10}} - v_{\mathrm{LDH\_z10}} + 5 \cdot v_{\mathrm{TCA\_z10}} - v_{\mathrm{OXPHOS\_z10}} \\
&\quad {} - v_{\mathrm{ROSP\_z10}} + 14 \cdot v_{\mathrm{FAO\_z10}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadp}_{\mathrm{z10\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GR\_z10}} - 12 \cdot v_{\mathrm{PPP\_z10}}}{V_{\mathrm{cell\_z10}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadph}_{\mathrm{z10\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{GR\_z10}} + 12 \cdot v_{\mathrm{PPP\_z10}}}{V_{\mathrm{cell\_z10}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ros}_{\mathrm{z10\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ROSP\_z10}} - v_{\mathrm{ROSDETOX\_z10}} + v_{\mathrm{RET\_z10}}}{V_{\mathrm{cell\_z10}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{gsh}_{\mathrm{z10\_cell}}}{\mathrm{d} t} &= \frac{-2 \cdot v_{\mathrm{ROSDETOX\_z10}} + 2 \cdot v_{\mathrm{GR\_z10}}}{V_{\mathrm{cell\_z10}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{gssg}_{\mathrm{z10\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ROSDETOX\_z10}} - v_{\mathrm{GR\_z10}}}{V_{\mathrm{cell\_z10}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{z10\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{KD\_z10}}}{V_{\mathrm{cell\_z10}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{z10\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{ALTD\_z10}}}{V_{\mathrm{cell\_z10}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{z10\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{ASTD\_z10}}}{V_{\mathrm{cell\_z10}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{z10\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{LDHD\_z10}}}{V_{\mathrm{cell\_z10}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{z10\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ALTD\_z10}} - v_{\mathrm{ALTR\_z10}}}{V_{\mathrm{cell\_z10}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{z10\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ASTD\_z10}} - v_{\mathrm{ASTR\_z10}}}{V_{\mathrm{cell\_z10}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{z10\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{LDHD\_z10}} - v_{\mathrm{LDHR\_z10}}}{V_{\mathrm{cell\_z10}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{z10\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{KD\_z10}} - v_{\mathrm{KR\_z10}}}{V_{\mathrm{cell\_z10}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hmgb1}_{\mathrm{z10\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{HMGB1R\_z10}} - v_{\mathrm{HMGB1D\_z10}}}{V_{\mathrm{cell\_z10}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hmgb1c}_{\mathrm{z10\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{DAMPR\_z10}} + v_{\mathrm{HMGB1R\_z10}} - v_{\mathrm{HMGB1CD\_z10}}}{V_{\mathrm{cell\_z10}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{bsc}_{\mathrm{z10\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{NTCP\_z10}} - v_{\mathrm{BSEP\_z10}}}{V_{\mathrm{cell\_z10}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{suc}_{\mathrm{z10\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{SDH\_z10}}}{V_{\mathrm{cell\_z10}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{fa}_{\mathrm{z10\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{FAO\_z10}}}{V_{\mathrm{cell\_z10}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glc}_{\mathrm{z11\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GLCIM\_z11}} + v_{\mathrm{GLGP\_z11}} - v_{\mathrm{GLC2PYR\_z11}} - v_{\mathrm{PPP\_z11}}}{V_{\mathrm{cell\_z11}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glyc}_{\mathrm{z11\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{GLGP\_z11}}}{V_{\mathrm{cell\_z11}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{o2}_{\mathrm{z11\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z11}}} \Bigl( v_{\mathrm{HBUP\_z11}} + v_{\mathrm{O2IM\_z11}} - 0.5 \cdot v_{\mathrm{OXPHOS\_z11}} - v_{\mathrm{ROSP\_z11}} \\
&\quad {} - 0.5 \cdot v_{\mathrm{SDH\_z11}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{pyr}_{\mathrm{z11\_cell}}}{\mathrm{d} t} &= \frac{2 \cdot v_{\mathrm{GLC2PYR\_z11}} - v_{\mathrm{LDH\_z11}} - v_{\mathrm{TCA\_z11}}}{V_{\mathrm{cell\_z11}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{lac}_{\mathrm{z11\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{LACEX\_z11}} + v_{\mathrm{LDH\_z11}}}{V_{\mathrm{cell\_z11}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{atp}_{\mathrm{z11\_cell}}}{\mathrm{d} t} &= \frac{2 \cdot v_{\mathrm{GLC2PYR\_z11}} - v_{\mathrm{ATPU\_z11}} + 3 \cdot v_{\mathrm{OXPHOS\_z11}} - v_{\mathrm{REP\_z11}}}{V_{\mathrm{cell\_z11}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{adp}_{\mathrm{z11\_cell}}}{\mathrm{d} t} &= \frac{-2 \cdot v_{\mathrm{GLC2PYR\_z11}} + v_{\mathrm{ATPU\_z11}} - 3 \cdot v_{\mathrm{OXPHOS\_z11}} + v_{\mathrm{REP\_z11}}}{V_{\mathrm{cell\_z11}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{nad}_{\mathrm{z11\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z11}}} \Bigl( -2 \cdot v_{\mathrm{GLC2PYR\_z11}} + v_{\mathrm{LDH\_z11}} - 5 \cdot v_{\mathrm{TCA\_z11}} + v_{\mathrm{OXPHOS\_z11}} \\
&\quad {} + v_{\mathrm{ROSP\_z11}} - 14 \cdot v_{\mathrm{FAO\_z11}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadh}_{\mathrm{z11\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z11}}} \Bigl( 2 \cdot v_{\mathrm{GLC2PYR\_z11}} - v_{\mathrm{LDH\_z11}} + 5 \cdot v_{\mathrm{TCA\_z11}} - v_{\mathrm{OXPHOS\_z11}} \\
&\quad {} - v_{\mathrm{ROSP\_z11}} + 14 \cdot v_{\mathrm{FAO\_z11}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadp}_{\mathrm{z11\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GR\_z11}} - 12 \cdot v_{\mathrm{PPP\_z11}}}{V_{\mathrm{cell\_z11}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadph}_{\mathrm{z11\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{GR\_z11}} + 12 \cdot v_{\mathrm{PPP\_z11}}}{V_{\mathrm{cell\_z11}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ros}_{\mathrm{z11\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ROSP\_z11}} - v_{\mathrm{ROSDETOX\_z11}} + v_{\mathrm{RET\_z11}}}{V_{\mathrm{cell\_z11}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{gsh}_{\mathrm{z11\_cell}}}{\mathrm{d} t} &= \frac{-2 \cdot v_{\mathrm{ROSDETOX\_z11}} + 2 \cdot v_{\mathrm{GR\_z11}}}{V_{\mathrm{cell\_z11}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{gssg}_{\mathrm{z11\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ROSDETOX\_z11}} - v_{\mathrm{GR\_z11}}}{V_{\mathrm{cell\_z11}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{z11\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{KD\_z11}}}{V_{\mathrm{cell\_z11}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{z11\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{ALTD\_z11}}}{V_{\mathrm{cell\_z11}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{z11\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{ASTD\_z11}}}{V_{\mathrm{cell\_z11}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{z11\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{LDHD\_z11}}}{V_{\mathrm{cell\_z11}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{z11\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ALTD\_z11}} - v_{\mathrm{ALTR\_z11}}}{V_{\mathrm{cell\_z11}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{z11\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ASTD\_z11}} - v_{\mathrm{ASTR\_z11}}}{V_{\mathrm{cell\_z11}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{z11\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{LDHD\_z11}} - v_{\mathrm{LDHR\_z11}}}{V_{\mathrm{cell\_z11}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{z11\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{KD\_z11}} - v_{\mathrm{KR\_z11}}}{V_{\mathrm{cell\_z11}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hmgb1}_{\mathrm{z11\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{HMGB1R\_z11}} - v_{\mathrm{HMGB1D\_z11}}}{V_{\mathrm{cell\_z11}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hmgb1c}_{\mathrm{z11\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{DAMPR\_z11}} + v_{\mathrm{HMGB1R\_z11}} - v_{\mathrm{HMGB1CD\_z11}}}{V_{\mathrm{cell\_z11}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{bsc}_{\mathrm{z11\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{NTCP\_z11}} - v_{\mathrm{BSEP\_z11}}}{V_{\mathrm{cell\_z11}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{suc}_{\mathrm{z11\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{SDH\_z11}}}{V_{\mathrm{cell\_z11}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{fa}_{\mathrm{z11\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{FAO\_z11}}}{V_{\mathrm{cell\_z11}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glc}_{\mathrm{z12\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GLCIM\_z12}} + v_{\mathrm{GLGP\_z12}} - v_{\mathrm{GLC2PYR\_z12}} - v_{\mathrm{PPP\_z12}}}{V_{\mathrm{cell\_z12}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glyc}_{\mathrm{z12\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{GLGP\_z12}}}{V_{\mathrm{cell\_z12}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{o2}_{\mathrm{z12\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z12}}} \Bigl( v_{\mathrm{HBUP\_z12}} + v_{\mathrm{O2IM\_z12}} - 0.5 \cdot v_{\mathrm{OXPHOS\_z12}} - v_{\mathrm{ROSP\_z12}} \\
&\quad {} - 0.5 \cdot v_{\mathrm{SDH\_z12}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{pyr}_{\mathrm{z12\_cell}}}{\mathrm{d} t} &= \frac{2 \cdot v_{\mathrm{GLC2PYR\_z12}} - v_{\mathrm{LDH\_z12}} - v_{\mathrm{TCA\_z12}}}{V_{\mathrm{cell\_z12}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{lac}_{\mathrm{z12\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{LACEX\_z12}} + v_{\mathrm{LDH\_z12}}}{V_{\mathrm{cell\_z12}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{atp}_{\mathrm{z12\_cell}}}{\mathrm{d} t} &= \frac{2 \cdot v_{\mathrm{GLC2PYR\_z12}} - v_{\mathrm{ATPU\_z12}} + 3 \cdot v_{\mathrm{OXPHOS\_z12}} - v_{\mathrm{REP\_z12}}}{V_{\mathrm{cell\_z12}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{adp}_{\mathrm{z12\_cell}}}{\mathrm{d} t} &= \frac{-2 \cdot v_{\mathrm{GLC2PYR\_z12}} + v_{\mathrm{ATPU\_z12}} - 3 \cdot v_{\mathrm{OXPHOS\_z12}} + v_{\mathrm{REP\_z12}}}{V_{\mathrm{cell\_z12}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{nad}_{\mathrm{z12\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z12}}} \Bigl( -2 \cdot v_{\mathrm{GLC2PYR\_z12}} + v_{\mathrm{LDH\_z12}} - 5 \cdot v_{\mathrm{TCA\_z12}} + v_{\mathrm{OXPHOS\_z12}} \\
&\quad {} + v_{\mathrm{ROSP\_z12}} - 14 \cdot v_{\mathrm{FAO\_z12}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadh}_{\mathrm{z12\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z12}}} \Bigl( 2 \cdot v_{\mathrm{GLC2PYR\_z12}} - v_{\mathrm{LDH\_z12}} + 5 \cdot v_{\mathrm{TCA\_z12}} - v_{\mathrm{OXPHOS\_z12}} \\
&\quad {} - v_{\mathrm{ROSP\_z12}} + 14 \cdot v_{\mathrm{FAO\_z12}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadp}_{\mathrm{z12\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GR\_z12}} - 12 \cdot v_{\mathrm{PPP\_z12}}}{V_{\mathrm{cell\_z12}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadph}_{\mathrm{z12\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{GR\_z12}} + 12 \cdot v_{\mathrm{PPP\_z12}}}{V_{\mathrm{cell\_z12}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ros}_{\mathrm{z12\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ROSP\_z12}} - v_{\mathrm{ROSDETOX\_z12}} + v_{\mathrm{RET\_z12}}}{V_{\mathrm{cell\_z12}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{gsh}_{\mathrm{z12\_cell}}}{\mathrm{d} t} &= \frac{-2 \cdot v_{\mathrm{ROSDETOX\_z12}} + 2 \cdot v_{\mathrm{GR\_z12}}}{V_{\mathrm{cell\_z12}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{gssg}_{\mathrm{z12\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ROSDETOX\_z12}} - v_{\mathrm{GR\_z12}}}{V_{\mathrm{cell\_z12}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{z12\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{KD\_z12}}}{V_{\mathrm{cell\_z12}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{z12\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{ALTD\_z12}}}{V_{\mathrm{cell\_z12}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{z12\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{ASTD\_z12}}}{V_{\mathrm{cell\_z12}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{z12\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{LDHD\_z12}}}{V_{\mathrm{cell\_z12}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{z12\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ALTD\_z12}} - v_{\mathrm{ALTR\_z12}}}{V_{\mathrm{cell\_z12}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{z12\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ASTD\_z12}} - v_{\mathrm{ASTR\_z12}}}{V_{\mathrm{cell\_z12}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{z12\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{LDHD\_z12}} - v_{\mathrm{LDHR\_z12}}}{V_{\mathrm{cell\_z12}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{z12\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{KD\_z12}} - v_{\mathrm{KR\_z12}}}{V_{\mathrm{cell\_z12}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hmgb1}_{\mathrm{z12\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{HMGB1R\_z12}} - v_{\mathrm{HMGB1D\_z12}}}{V_{\mathrm{cell\_z12}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hmgb1c}_{\mathrm{z12\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{DAMPR\_z12}} + v_{\mathrm{HMGB1R\_z12}} - v_{\mathrm{HMGB1CD\_z12}}}{V_{\mathrm{cell\_z12}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{bsc}_{\mathrm{z12\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{NTCP\_z12}} - v_{\mathrm{BSEP\_z12}}}{V_{\mathrm{cell\_z12}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{suc}_{\mathrm{z12\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{SDH\_z12}}}{V_{\mathrm{cell\_z12}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{fa}_{\mathrm{z12\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{FAO\_z12}}}{V_{\mathrm{cell\_z12}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glc}_{\mathrm{z13\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GLCIM\_z13}} + v_{\mathrm{GLGP\_z13}} - v_{\mathrm{GLC2PYR\_z13}} - v_{\mathrm{PPP\_z13}}}{V_{\mathrm{cell\_z13}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glyc}_{\mathrm{z13\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{GLGP\_z13}}}{V_{\mathrm{cell\_z13}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{o2}_{\mathrm{z13\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z13}}} \Bigl( v_{\mathrm{HBUP\_z13}} + v_{\mathrm{O2IM\_z13}} - 0.5 \cdot v_{\mathrm{OXPHOS\_z13}} - v_{\mathrm{ROSP\_z13}} \\
&\quad {} - 0.5 \cdot v_{\mathrm{SDH\_z13}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{pyr}_{\mathrm{z13\_cell}}}{\mathrm{d} t} &= \frac{2 \cdot v_{\mathrm{GLC2PYR\_z13}} - v_{\mathrm{LDH\_z13}} - v_{\mathrm{TCA\_z13}}}{V_{\mathrm{cell\_z13}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{lac}_{\mathrm{z13\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{LACEX\_z13}} + v_{\mathrm{LDH\_z13}}}{V_{\mathrm{cell\_z13}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{atp}_{\mathrm{z13\_cell}}}{\mathrm{d} t} &= \frac{2 \cdot v_{\mathrm{GLC2PYR\_z13}} - v_{\mathrm{ATPU\_z13}} + 3 \cdot v_{\mathrm{OXPHOS\_z13}} - v_{\mathrm{REP\_z13}}}{V_{\mathrm{cell\_z13}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{adp}_{\mathrm{z13\_cell}}}{\mathrm{d} t} &= \frac{-2 \cdot v_{\mathrm{GLC2PYR\_z13}} + v_{\mathrm{ATPU\_z13}} - 3 \cdot v_{\mathrm{OXPHOS\_z13}} + v_{\mathrm{REP\_z13}}}{V_{\mathrm{cell\_z13}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{nad}_{\mathrm{z13\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z13}}} \Bigl( -2 \cdot v_{\mathrm{GLC2PYR\_z13}} + v_{\mathrm{LDH\_z13}} - 5 \cdot v_{\mathrm{TCA\_z13}} + v_{\mathrm{OXPHOS\_z13}} \\
&\quad {} + v_{\mathrm{ROSP\_z13}} - 14 \cdot v_{\mathrm{FAO\_z13}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadh}_{\mathrm{z13\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z13}}} \Bigl( 2 \cdot v_{\mathrm{GLC2PYR\_z13}} - v_{\mathrm{LDH\_z13}} + 5 \cdot v_{\mathrm{TCA\_z13}} - v_{\mathrm{OXPHOS\_z13}} \\
&\quad {} - v_{\mathrm{ROSP\_z13}} + 14 \cdot v_{\mathrm{FAO\_z13}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadp}_{\mathrm{z13\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GR\_z13}} - 12 \cdot v_{\mathrm{PPP\_z13}}}{V_{\mathrm{cell\_z13}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadph}_{\mathrm{z13\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{GR\_z13}} + 12 \cdot v_{\mathrm{PPP\_z13}}}{V_{\mathrm{cell\_z13}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ros}_{\mathrm{z13\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ROSP\_z13}} - v_{\mathrm{ROSDETOX\_z13}} + v_{\mathrm{RET\_z13}}}{V_{\mathrm{cell\_z13}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{gsh}_{\mathrm{z13\_cell}}}{\mathrm{d} t} &= \frac{-2 \cdot v_{\mathrm{ROSDETOX\_z13}} + 2 \cdot v_{\mathrm{GR\_z13}}}{V_{\mathrm{cell\_z13}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{gssg}_{\mathrm{z13\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ROSDETOX\_z13}} - v_{\mathrm{GR\_z13}}}{V_{\mathrm{cell\_z13}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{z13\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{KD\_z13}}}{V_{\mathrm{cell\_z13}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{z13\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{ALTD\_z13}}}{V_{\mathrm{cell\_z13}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{z13\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{ASTD\_z13}}}{V_{\mathrm{cell\_z13}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{z13\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{LDHD\_z13}}}{V_{\mathrm{cell\_z13}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{z13\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ALTD\_z13}} - v_{\mathrm{ALTR\_z13}}}{V_{\mathrm{cell\_z13}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{z13\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ASTD\_z13}} - v_{\mathrm{ASTR\_z13}}}{V_{\mathrm{cell\_z13}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{z13\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{LDHD\_z13}} - v_{\mathrm{LDHR\_z13}}}{V_{\mathrm{cell\_z13}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{z13\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{KD\_z13}} - v_{\mathrm{KR\_z13}}}{V_{\mathrm{cell\_z13}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hmgb1}_{\mathrm{z13\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{HMGB1R\_z13}} - v_{\mathrm{HMGB1D\_z13}}}{V_{\mathrm{cell\_z13}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hmgb1c}_{\mathrm{z13\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{DAMPR\_z13}} + v_{\mathrm{HMGB1R\_z13}} - v_{\mathrm{HMGB1CD\_z13}}}{V_{\mathrm{cell\_z13}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{bsc}_{\mathrm{z13\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{NTCP\_z13}} - v_{\mathrm{BSEP\_z13}}}{V_{\mathrm{cell\_z13}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{suc}_{\mathrm{z13\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{SDH\_z13}}}{V_{\mathrm{cell\_z13}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{fa}_{\mathrm{z13\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{FAO\_z13}}}{V_{\mathrm{cell\_z13}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glc}_{\mathrm{z14\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GLCIM\_z14}} + v_{\mathrm{GLGP\_z14}} - v_{\mathrm{GLC2PYR\_z14}} - v_{\mathrm{PPP\_z14}}}{V_{\mathrm{cell\_z14}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glyc}_{\mathrm{z14\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{GLGP\_z14}}}{V_{\mathrm{cell\_z14}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{o2}_{\mathrm{z14\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z14}}} \Bigl( v_{\mathrm{HBUP\_z14}} + v_{\mathrm{O2IM\_z14}} - 0.5 \cdot v_{\mathrm{OXPHOS\_z14}} - v_{\mathrm{ROSP\_z14}} \\
&\quad {} - 0.5 \cdot v_{\mathrm{SDH\_z14}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{pyr}_{\mathrm{z14\_cell}}}{\mathrm{d} t} &= \frac{2 \cdot v_{\mathrm{GLC2PYR\_z14}} - v_{\mathrm{LDH\_z14}} - v_{\mathrm{TCA\_z14}}}{V_{\mathrm{cell\_z14}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{lac}_{\mathrm{z14\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{LACEX\_z14}} + v_{\mathrm{LDH\_z14}}}{V_{\mathrm{cell\_z14}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{atp}_{\mathrm{z14\_cell}}}{\mathrm{d} t} &= \frac{2 \cdot v_{\mathrm{GLC2PYR\_z14}} - v_{\mathrm{ATPU\_z14}} + 3 \cdot v_{\mathrm{OXPHOS\_z14}} - v_{\mathrm{REP\_z14}}}{V_{\mathrm{cell\_z14}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{adp}_{\mathrm{z14\_cell}}}{\mathrm{d} t} &= \frac{-2 \cdot v_{\mathrm{GLC2PYR\_z14}} + v_{\mathrm{ATPU\_z14}} - 3 \cdot v_{\mathrm{OXPHOS\_z14}} + v_{\mathrm{REP\_z14}}}{V_{\mathrm{cell\_z14}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{nad}_{\mathrm{z14\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z14}}} \Bigl( -2 \cdot v_{\mathrm{GLC2PYR\_z14}} + v_{\mathrm{LDH\_z14}} - 5 \cdot v_{\mathrm{TCA\_z14}} + v_{\mathrm{OXPHOS\_z14}} \\
&\quad {} + v_{\mathrm{ROSP\_z14}} - 14 \cdot v_{\mathrm{FAO\_z14}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadh}_{\mathrm{z14\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z14}}} \Bigl( 2 \cdot v_{\mathrm{GLC2PYR\_z14}} - v_{\mathrm{LDH\_z14}} + 5 \cdot v_{\mathrm{TCA\_z14}} - v_{\mathrm{OXPHOS\_z14}} \\
&\quad {} - v_{\mathrm{ROSP\_z14}} + 14 \cdot v_{\mathrm{FAO\_z14}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadp}_{\mathrm{z14\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GR\_z14}} - 12 \cdot v_{\mathrm{PPP\_z14}}}{V_{\mathrm{cell\_z14}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadph}_{\mathrm{z14\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{GR\_z14}} + 12 \cdot v_{\mathrm{PPP\_z14}}}{V_{\mathrm{cell\_z14}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ros}_{\mathrm{z14\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ROSP\_z14}} - v_{\mathrm{ROSDETOX\_z14}} + v_{\mathrm{RET\_z14}}}{V_{\mathrm{cell\_z14}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{gsh}_{\mathrm{z14\_cell}}}{\mathrm{d} t} &= \frac{-2 \cdot v_{\mathrm{ROSDETOX\_z14}} + 2 \cdot v_{\mathrm{GR\_z14}}}{V_{\mathrm{cell\_z14}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{gssg}_{\mathrm{z14\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ROSDETOX\_z14}} - v_{\mathrm{GR\_z14}}}{V_{\mathrm{cell\_z14}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{z14\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{KD\_z14}}}{V_{\mathrm{cell\_z14}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{z14\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{ALTD\_z14}}}{V_{\mathrm{cell\_z14}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{z14\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{ASTD\_z14}}}{V_{\mathrm{cell\_z14}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{z14\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{LDHD\_z14}}}{V_{\mathrm{cell\_z14}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{z14\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ALTD\_z14}} - v_{\mathrm{ALTR\_z14}}}{V_{\mathrm{cell\_z14}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{z14\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ASTD\_z14}} - v_{\mathrm{ASTR\_z14}}}{V_{\mathrm{cell\_z14}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{z14\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{LDHD\_z14}} - v_{\mathrm{LDHR\_z14}}}{V_{\mathrm{cell\_z14}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{z14\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{KD\_z14}} - v_{\mathrm{KR\_z14}}}{V_{\mathrm{cell\_z14}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hmgb1}_{\mathrm{z14\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{HMGB1R\_z14}} - v_{\mathrm{HMGB1D\_z14}}}{V_{\mathrm{cell\_z14}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hmgb1c}_{\mathrm{z14\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{DAMPR\_z14}} + v_{\mathrm{HMGB1R\_z14}} - v_{\mathrm{HMGB1CD\_z14}}}{V_{\mathrm{cell\_z14}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{bsc}_{\mathrm{z14\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{NTCP\_z14}} - v_{\mathrm{BSEP\_z14}}}{V_{\mathrm{cell\_z14}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{suc}_{\mathrm{z14\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{SDH\_z14}}}{V_{\mathrm{cell\_z14}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{fa}_{\mathrm{z14\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{FAO\_z14}}}{V_{\mathrm{cell\_z14}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glc}_{\mathrm{z15\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GLCIM\_z15}} + v_{\mathrm{GLGP\_z15}} - v_{\mathrm{GLC2PYR\_z15}} - v_{\mathrm{PPP\_z15}}}{V_{\mathrm{cell\_z15}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glyc}_{\mathrm{z15\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{GLGP\_z15}}}{V_{\mathrm{cell\_z15}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{o2}_{\mathrm{z15\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z15}}} \Bigl( v_{\mathrm{HBUP\_z15}} + v_{\mathrm{O2IM\_z15}} - 0.5 \cdot v_{\mathrm{OXPHOS\_z15}} - v_{\mathrm{ROSP\_z15}} \\
&\quad {} - 0.5 \cdot v_{\mathrm{SDH\_z15}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{pyr}_{\mathrm{z15\_cell}}}{\mathrm{d} t} &= \frac{2 \cdot v_{\mathrm{GLC2PYR\_z15}} - v_{\mathrm{LDH\_z15}} - v_{\mathrm{TCA\_z15}}}{V_{\mathrm{cell\_z15}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{lac}_{\mathrm{z15\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{LACEX\_z15}} + v_{\mathrm{LDH\_z15}}}{V_{\mathrm{cell\_z15}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{atp}_{\mathrm{z15\_cell}}}{\mathrm{d} t} &= \frac{2 \cdot v_{\mathrm{GLC2PYR\_z15}} - v_{\mathrm{ATPU\_z15}} + 3 \cdot v_{\mathrm{OXPHOS\_z15}} - v_{\mathrm{REP\_z15}}}{V_{\mathrm{cell\_z15}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{adp}_{\mathrm{z15\_cell}}}{\mathrm{d} t} &= \frac{-2 \cdot v_{\mathrm{GLC2PYR\_z15}} + v_{\mathrm{ATPU\_z15}} - 3 \cdot v_{\mathrm{OXPHOS\_z15}} + v_{\mathrm{REP\_z15}}}{V_{\mathrm{cell\_z15}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{nad}_{\mathrm{z15\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z15}}} \Bigl( -2 \cdot v_{\mathrm{GLC2PYR\_z15}} + v_{\mathrm{LDH\_z15}} - 5 \cdot v_{\mathrm{TCA\_z15}} + v_{\mathrm{OXPHOS\_z15}} \\
&\quad {} + v_{\mathrm{ROSP\_z15}} - 14 \cdot v_{\mathrm{FAO\_z15}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadh}_{\mathrm{z15\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z15}}} \Bigl( 2 \cdot v_{\mathrm{GLC2PYR\_z15}} - v_{\mathrm{LDH\_z15}} + 5 \cdot v_{\mathrm{TCA\_z15}} - v_{\mathrm{OXPHOS\_z15}} \\
&\quad {} - v_{\mathrm{ROSP\_z15}} + 14 \cdot v_{\mathrm{FAO\_z15}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadp}_{\mathrm{z15\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GR\_z15}} - 12 \cdot v_{\mathrm{PPP\_z15}}}{V_{\mathrm{cell\_z15}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadph}_{\mathrm{z15\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{GR\_z15}} + 12 \cdot v_{\mathrm{PPP\_z15}}}{V_{\mathrm{cell\_z15}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ros}_{\mathrm{z15\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ROSP\_z15}} - v_{\mathrm{ROSDETOX\_z15}} + v_{\mathrm{RET\_z15}}}{V_{\mathrm{cell\_z15}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{gsh}_{\mathrm{z15\_cell}}}{\mathrm{d} t} &= \frac{-2 \cdot v_{\mathrm{ROSDETOX\_z15}} + 2 \cdot v_{\mathrm{GR\_z15}}}{V_{\mathrm{cell\_z15}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{gssg}_{\mathrm{z15\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ROSDETOX\_z15}} - v_{\mathrm{GR\_z15}}}{V_{\mathrm{cell\_z15}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{z15\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{KD\_z15}}}{V_{\mathrm{cell\_z15}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{z15\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{ALTD\_z15}}}{V_{\mathrm{cell\_z15}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{z15\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{ASTD\_z15}}}{V_{\mathrm{cell\_z15}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{z15\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{LDHD\_z15}}}{V_{\mathrm{cell\_z15}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{z15\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ALTD\_z15}} - v_{\mathrm{ALTR\_z15}}}{V_{\mathrm{cell\_z15}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{z15\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ASTD\_z15}} - v_{\mathrm{ASTR\_z15}}}{V_{\mathrm{cell\_z15}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{z15\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{LDHD\_z15}} - v_{\mathrm{LDHR\_z15}}}{V_{\mathrm{cell\_z15}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{z15\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{KD\_z15}} - v_{\mathrm{KR\_z15}}}{V_{\mathrm{cell\_z15}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hmgb1}_{\mathrm{z15\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{HMGB1R\_z15}} - v_{\mathrm{HMGB1D\_z15}}}{V_{\mathrm{cell\_z15}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hmgb1c}_{\mathrm{z15\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{DAMPR\_z15}} + v_{\mathrm{HMGB1R\_z15}} - v_{\mathrm{HMGB1CD\_z15}}}{V_{\mathrm{cell\_z15}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{bsc}_{\mathrm{z15\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{NTCP\_z15}} - v_{\mathrm{BSEP\_z15}}}{V_{\mathrm{cell\_z15}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{suc}_{\mathrm{z15\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{SDH\_z15}}}{V_{\mathrm{cell\_z15}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{fa}_{\mathrm{z15\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{FAO\_z15}}}{V_{\mathrm{cell\_z15}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glc}_{\mathrm{z16\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GLCIM\_z16}} + v_{\mathrm{GLGP\_z16}} - v_{\mathrm{GLC2PYR\_z16}} - v_{\mathrm{PPP\_z16}}}{V_{\mathrm{cell\_z16}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glyc}_{\mathrm{z16\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{GLGP\_z16}}}{V_{\mathrm{cell\_z16}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{o2}_{\mathrm{z16\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z16}}} \Bigl( v_{\mathrm{HBUP\_z16}} + v_{\mathrm{O2IM\_z16}} - 0.5 \cdot v_{\mathrm{OXPHOS\_z16}} - v_{\mathrm{ROSP\_z16}} \\
&\quad {} - 0.5 \cdot v_{\mathrm{SDH\_z16}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{pyr}_{\mathrm{z16\_cell}}}{\mathrm{d} t} &= \frac{2 \cdot v_{\mathrm{GLC2PYR\_z16}} - v_{\mathrm{LDH\_z16}} - v_{\mathrm{TCA\_z16}}}{V_{\mathrm{cell\_z16}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{lac}_{\mathrm{z16\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{LACEX\_z16}} + v_{\mathrm{LDH\_z16}}}{V_{\mathrm{cell\_z16}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{atp}_{\mathrm{z16\_cell}}}{\mathrm{d} t} &= \frac{2 \cdot v_{\mathrm{GLC2PYR\_z16}} - v_{\mathrm{ATPU\_z16}} + 3 \cdot v_{\mathrm{OXPHOS\_z16}} - v_{\mathrm{REP\_z16}}}{V_{\mathrm{cell\_z16}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{adp}_{\mathrm{z16\_cell}}}{\mathrm{d} t} &= \frac{-2 \cdot v_{\mathrm{GLC2PYR\_z16}} + v_{\mathrm{ATPU\_z16}} - 3 \cdot v_{\mathrm{OXPHOS\_z16}} + v_{\mathrm{REP\_z16}}}{V_{\mathrm{cell\_z16}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{nad}_{\mathrm{z16\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z16}}} \Bigl( -2 \cdot v_{\mathrm{GLC2PYR\_z16}} + v_{\mathrm{LDH\_z16}} - 5 \cdot v_{\mathrm{TCA\_z16}} + v_{\mathrm{OXPHOS\_z16}} \\
&\quad {} + v_{\mathrm{ROSP\_z16}} - 14 \cdot v_{\mathrm{FAO\_z16}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadh}_{\mathrm{z16\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z16}}} \Bigl( 2 \cdot v_{\mathrm{GLC2PYR\_z16}} - v_{\mathrm{LDH\_z16}} + 5 \cdot v_{\mathrm{TCA\_z16}} - v_{\mathrm{OXPHOS\_z16}} \\
&\quad {} - v_{\mathrm{ROSP\_z16}} + 14 \cdot v_{\mathrm{FAO\_z16}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadp}_{\mathrm{z16\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GR\_z16}} - 12 \cdot v_{\mathrm{PPP\_z16}}}{V_{\mathrm{cell\_z16}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadph}_{\mathrm{z16\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{GR\_z16}} + 12 \cdot v_{\mathrm{PPP\_z16}}}{V_{\mathrm{cell\_z16}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ros}_{\mathrm{z16\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ROSP\_z16}} - v_{\mathrm{ROSDETOX\_z16}} + v_{\mathrm{RET\_z16}}}{V_{\mathrm{cell\_z16}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{gsh}_{\mathrm{z16\_cell}}}{\mathrm{d} t} &= \frac{-2 \cdot v_{\mathrm{ROSDETOX\_z16}} + 2 \cdot v_{\mathrm{GR\_z16}}}{V_{\mathrm{cell\_z16}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{gssg}_{\mathrm{z16\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ROSDETOX\_z16}} - v_{\mathrm{GR\_z16}}}{V_{\mathrm{cell\_z16}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{z16\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{KD\_z16}}}{V_{\mathrm{cell\_z16}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{z16\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{ALTD\_z16}}}{V_{\mathrm{cell\_z16}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{z16\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{ASTD\_z16}}}{V_{\mathrm{cell\_z16}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{z16\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{LDHD\_z16}}}{V_{\mathrm{cell\_z16}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{z16\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ALTD\_z16}} - v_{\mathrm{ALTR\_z16}}}{V_{\mathrm{cell\_z16}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{z16\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ASTD\_z16}} - v_{\mathrm{ASTR\_z16}}}{V_{\mathrm{cell\_z16}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{z16\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{LDHD\_z16}} - v_{\mathrm{LDHR\_z16}}}{V_{\mathrm{cell\_z16}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{z16\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{KD\_z16}} - v_{\mathrm{KR\_z16}}}{V_{\mathrm{cell\_z16}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hmgb1}_{\mathrm{z16\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{HMGB1R\_z16}} - v_{\mathrm{HMGB1D\_z16}}}{V_{\mathrm{cell\_z16}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hmgb1c}_{\mathrm{z16\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{DAMPR\_z16}} + v_{\mathrm{HMGB1R\_z16}} - v_{\mathrm{HMGB1CD\_z16}}}{V_{\mathrm{cell\_z16}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{bsc}_{\mathrm{z16\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{NTCP\_z16}} - v_{\mathrm{BSEP\_z16}}}{V_{\mathrm{cell\_z16}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{suc}_{\mathrm{z16\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{SDH\_z16}}}{V_{\mathrm{cell\_z16}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{fa}_{\mathrm{z16\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{FAO\_z16}}}{V_{\mathrm{cell\_z16}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glc}_{\mathrm{z17\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GLCIM\_z17}} + v_{\mathrm{GLGP\_z17}} - v_{\mathrm{GLC2PYR\_z17}} - v_{\mathrm{PPP\_z17}}}{V_{\mathrm{cell\_z17}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glyc}_{\mathrm{z17\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{GLGP\_z17}}}{V_{\mathrm{cell\_z17}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{o2}_{\mathrm{z17\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z17}}} \Bigl( v_{\mathrm{HBUP\_z17}} + v_{\mathrm{O2IM\_z17}} - 0.5 \cdot v_{\mathrm{OXPHOS\_z17}} - v_{\mathrm{ROSP\_z17}} \\
&\quad {} - 0.5 \cdot v_{\mathrm{SDH\_z17}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{pyr}_{\mathrm{z17\_cell}}}{\mathrm{d} t} &= \frac{2 \cdot v_{\mathrm{GLC2PYR\_z17}} - v_{\mathrm{LDH\_z17}} - v_{\mathrm{TCA\_z17}}}{V_{\mathrm{cell\_z17}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{lac}_{\mathrm{z17\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{LACEX\_z17}} + v_{\mathrm{LDH\_z17}}}{V_{\mathrm{cell\_z17}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{atp}_{\mathrm{z17\_cell}}}{\mathrm{d} t} &= \frac{2 \cdot v_{\mathrm{GLC2PYR\_z17}} - v_{\mathrm{ATPU\_z17}} + 3 \cdot v_{\mathrm{OXPHOS\_z17}} - v_{\mathrm{REP\_z17}}}{V_{\mathrm{cell\_z17}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{adp}_{\mathrm{z17\_cell}}}{\mathrm{d} t} &= \frac{-2 \cdot v_{\mathrm{GLC2PYR\_z17}} + v_{\mathrm{ATPU\_z17}} - 3 \cdot v_{\mathrm{OXPHOS\_z17}} + v_{\mathrm{REP\_z17}}}{V_{\mathrm{cell\_z17}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{nad}_{\mathrm{z17\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z17}}} \Bigl( -2 \cdot v_{\mathrm{GLC2PYR\_z17}} + v_{\mathrm{LDH\_z17}} - 5 \cdot v_{\mathrm{TCA\_z17}} + v_{\mathrm{OXPHOS\_z17}} \\
&\quad {} + v_{\mathrm{ROSP\_z17}} - 14 \cdot v_{\mathrm{FAO\_z17}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadh}_{\mathrm{z17\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z17}}} \Bigl( 2 \cdot v_{\mathrm{GLC2PYR\_z17}} - v_{\mathrm{LDH\_z17}} + 5 \cdot v_{\mathrm{TCA\_z17}} - v_{\mathrm{OXPHOS\_z17}} \\
&\quad {} - v_{\mathrm{ROSP\_z17}} + 14 \cdot v_{\mathrm{FAO\_z17}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadp}_{\mathrm{z17\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GR\_z17}} - 12 \cdot v_{\mathrm{PPP\_z17}}}{V_{\mathrm{cell\_z17}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadph}_{\mathrm{z17\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{GR\_z17}} + 12 \cdot v_{\mathrm{PPP\_z17}}}{V_{\mathrm{cell\_z17}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ros}_{\mathrm{z17\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ROSP\_z17}} - v_{\mathrm{ROSDETOX\_z17}} + v_{\mathrm{RET\_z17}}}{V_{\mathrm{cell\_z17}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{gsh}_{\mathrm{z17\_cell}}}{\mathrm{d} t} &= \frac{-2 \cdot v_{\mathrm{ROSDETOX\_z17}} + 2 \cdot v_{\mathrm{GR\_z17}}}{V_{\mathrm{cell\_z17}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{gssg}_{\mathrm{z17\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ROSDETOX\_z17}} - v_{\mathrm{GR\_z17}}}{V_{\mathrm{cell\_z17}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{z17\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{KD\_z17}}}{V_{\mathrm{cell\_z17}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{z17\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{ALTD\_z17}}}{V_{\mathrm{cell\_z17}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{z17\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{ASTD\_z17}}}{V_{\mathrm{cell\_z17}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{z17\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{LDHD\_z17}}}{V_{\mathrm{cell\_z17}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{z17\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ALTD\_z17}} - v_{\mathrm{ALTR\_z17}}}{V_{\mathrm{cell\_z17}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{z17\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ASTD\_z17}} - v_{\mathrm{ASTR\_z17}}}{V_{\mathrm{cell\_z17}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{z17\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{LDHD\_z17}} - v_{\mathrm{LDHR\_z17}}}{V_{\mathrm{cell\_z17}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{z17\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{KD\_z17}} - v_{\mathrm{KR\_z17}}}{V_{\mathrm{cell\_z17}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hmgb1}_{\mathrm{z17\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{HMGB1R\_z17}} - v_{\mathrm{HMGB1D\_z17}}}{V_{\mathrm{cell\_z17}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hmgb1c}_{\mathrm{z17\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{DAMPR\_z17}} + v_{\mathrm{HMGB1R\_z17}} - v_{\mathrm{HMGB1CD\_z17}}}{V_{\mathrm{cell\_z17}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{bsc}_{\mathrm{z17\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{NTCP\_z17}} - v_{\mathrm{BSEP\_z17}}}{V_{\mathrm{cell\_z17}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{suc}_{\mathrm{z17\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{SDH\_z17}}}{V_{\mathrm{cell\_z17}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{fa}_{\mathrm{z17\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{FAO\_z17}}}{V_{\mathrm{cell\_z17}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glc}_{\mathrm{z18\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GLCIM\_z18}} + v_{\mathrm{GLGP\_z18}} - v_{\mathrm{GLC2PYR\_z18}} - v_{\mathrm{PPP\_z18}}}{V_{\mathrm{cell\_z18}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glyc}_{\mathrm{z18\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{GLGP\_z18}}}{V_{\mathrm{cell\_z18}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{o2}_{\mathrm{z18\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z18}}} \Bigl( v_{\mathrm{HBUP\_z18}} + v_{\mathrm{O2IM\_z18}} - 0.5 \cdot v_{\mathrm{OXPHOS\_z18}} - v_{\mathrm{ROSP\_z18}} \\
&\quad {} - 0.5 \cdot v_{\mathrm{SDH\_z18}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{pyr}_{\mathrm{z18\_cell}}}{\mathrm{d} t} &= \frac{2 \cdot v_{\mathrm{GLC2PYR\_z18}} - v_{\mathrm{LDH\_z18}} - v_{\mathrm{TCA\_z18}}}{V_{\mathrm{cell\_z18}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{lac}_{\mathrm{z18\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{LACEX\_z18}} + v_{\mathrm{LDH\_z18}}}{V_{\mathrm{cell\_z18}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{atp}_{\mathrm{z18\_cell}}}{\mathrm{d} t} &= \frac{2 \cdot v_{\mathrm{GLC2PYR\_z18}} - v_{\mathrm{ATPU\_z18}} + 3 \cdot v_{\mathrm{OXPHOS\_z18}} - v_{\mathrm{REP\_z18}}}{V_{\mathrm{cell\_z18}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{adp}_{\mathrm{z18\_cell}}}{\mathrm{d} t} &= \frac{-2 \cdot v_{\mathrm{GLC2PYR\_z18}} + v_{\mathrm{ATPU\_z18}} - 3 \cdot v_{\mathrm{OXPHOS\_z18}} + v_{\mathrm{REP\_z18}}}{V_{\mathrm{cell\_z18}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{nad}_{\mathrm{z18\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z18}}} \Bigl( -2 \cdot v_{\mathrm{GLC2PYR\_z18}} + v_{\mathrm{LDH\_z18}} - 5 \cdot v_{\mathrm{TCA\_z18}} + v_{\mathrm{OXPHOS\_z18}} \\
&\quad {} + v_{\mathrm{ROSP\_z18}} - 14 \cdot v_{\mathrm{FAO\_z18}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadh}_{\mathrm{z18\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z18}}} \Bigl( 2 \cdot v_{\mathrm{GLC2PYR\_z18}} - v_{\mathrm{LDH\_z18}} + 5 \cdot v_{\mathrm{TCA\_z18}} - v_{\mathrm{OXPHOS\_z18}} \\
&\quad {} - v_{\mathrm{ROSP\_z18}} + 14 \cdot v_{\mathrm{FAO\_z18}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadp}_{\mathrm{z18\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GR\_z18}} - 12 \cdot v_{\mathrm{PPP\_z18}}}{V_{\mathrm{cell\_z18}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadph}_{\mathrm{z18\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{GR\_z18}} + 12 \cdot v_{\mathrm{PPP\_z18}}}{V_{\mathrm{cell\_z18}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ros}_{\mathrm{z18\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ROSP\_z18}} - v_{\mathrm{ROSDETOX\_z18}} + v_{\mathrm{RET\_z18}}}{V_{\mathrm{cell\_z18}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{gsh}_{\mathrm{z18\_cell}}}{\mathrm{d} t} &= \frac{-2 \cdot v_{\mathrm{ROSDETOX\_z18}} + 2 \cdot v_{\mathrm{GR\_z18}}}{V_{\mathrm{cell\_z18}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{gssg}_{\mathrm{z18\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ROSDETOX\_z18}} - v_{\mathrm{GR\_z18}}}{V_{\mathrm{cell\_z18}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{z18\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{KD\_z18}}}{V_{\mathrm{cell\_z18}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{z18\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{ALTD\_z18}}}{V_{\mathrm{cell\_z18}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{z18\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{ASTD\_z18}}}{V_{\mathrm{cell\_z18}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{z18\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{LDHD\_z18}}}{V_{\mathrm{cell\_z18}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{z18\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ALTD\_z18}} - v_{\mathrm{ALTR\_z18}}}{V_{\mathrm{cell\_z18}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{z18\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ASTD\_z18}} - v_{\mathrm{ASTR\_z18}}}{V_{\mathrm{cell\_z18}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{z18\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{LDHD\_z18}} - v_{\mathrm{LDHR\_z18}}}{V_{\mathrm{cell\_z18}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{z18\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{KD\_z18}} - v_{\mathrm{KR\_z18}}}{V_{\mathrm{cell\_z18}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hmgb1}_{\mathrm{z18\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{HMGB1R\_z18}} - v_{\mathrm{HMGB1D\_z18}}}{V_{\mathrm{cell\_z18}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hmgb1c}_{\mathrm{z18\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{DAMPR\_z18}} + v_{\mathrm{HMGB1R\_z18}} - v_{\mathrm{HMGB1CD\_z18}}}{V_{\mathrm{cell\_z18}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{bsc}_{\mathrm{z18\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{NTCP\_z18}} - v_{\mathrm{BSEP\_z18}}}{V_{\mathrm{cell\_z18}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{suc}_{\mathrm{z18\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{SDH\_z18}}}{V_{\mathrm{cell\_z18}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{fa}_{\mathrm{z18\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{FAO\_z18}}}{V_{\mathrm{cell\_z18}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glc}_{\mathrm{z19\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GLCIM\_z19}} + v_{\mathrm{GLGP\_z19}} - v_{\mathrm{GLC2PYR\_z19}} - v_{\mathrm{PPP\_z19}}}{V_{\mathrm{cell\_z19}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glyc}_{\mathrm{z19\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{GLGP\_z19}}}{V_{\mathrm{cell\_z19}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{o2}_{\mathrm{z19\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z19}}} \Bigl( v_{\mathrm{HBUP\_z19}} + v_{\mathrm{O2IM\_z19}} - 0.5 \cdot v_{\mathrm{OXPHOS\_z19}} - v_{\mathrm{ROSP\_z19}} \\
&\quad {} - 0.5 \cdot v_{\mathrm{SDH\_z19}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{pyr}_{\mathrm{z19\_cell}}}{\mathrm{d} t} &= \frac{2 \cdot v_{\mathrm{GLC2PYR\_z19}} - v_{\mathrm{LDH\_z19}} - v_{\mathrm{TCA\_z19}}}{V_{\mathrm{cell\_z19}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{lac}_{\mathrm{z19\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{LACEX\_z19}} + v_{\mathrm{LDH\_z19}}}{V_{\mathrm{cell\_z19}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{atp}_{\mathrm{z19\_cell}}}{\mathrm{d} t} &= \frac{2 \cdot v_{\mathrm{GLC2PYR\_z19}} - v_{\mathrm{ATPU\_z19}} + 3 \cdot v_{\mathrm{OXPHOS\_z19}} - v_{\mathrm{REP\_z19}}}{V_{\mathrm{cell\_z19}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{adp}_{\mathrm{z19\_cell}}}{\mathrm{d} t} &= \frac{-2 \cdot v_{\mathrm{GLC2PYR\_z19}} + v_{\mathrm{ATPU\_z19}} - 3 \cdot v_{\mathrm{OXPHOS\_z19}} + v_{\mathrm{REP\_z19}}}{V_{\mathrm{cell\_z19}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{nad}_{\mathrm{z19\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z19}}} \Bigl( -2 \cdot v_{\mathrm{GLC2PYR\_z19}} + v_{\mathrm{LDH\_z19}} - 5 \cdot v_{\mathrm{TCA\_z19}} + v_{\mathrm{OXPHOS\_z19}} \\
&\quad {} + v_{\mathrm{ROSP\_z19}} - 14 \cdot v_{\mathrm{FAO\_z19}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadh}_{\mathrm{z19\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z19}}} \Bigl( 2 \cdot v_{\mathrm{GLC2PYR\_z19}} - v_{\mathrm{LDH\_z19}} + 5 \cdot v_{\mathrm{TCA\_z19}} - v_{\mathrm{OXPHOS\_z19}} \\
&\quad {} - v_{\mathrm{ROSP\_z19}} + 14 \cdot v_{\mathrm{FAO\_z19}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadp}_{\mathrm{z19\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GR\_z19}} - 12 \cdot v_{\mathrm{PPP\_z19}}}{V_{\mathrm{cell\_z19}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadph}_{\mathrm{z19\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{GR\_z19}} + 12 \cdot v_{\mathrm{PPP\_z19}}}{V_{\mathrm{cell\_z19}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ros}_{\mathrm{z19\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ROSP\_z19}} - v_{\mathrm{ROSDETOX\_z19}} + v_{\mathrm{RET\_z19}}}{V_{\mathrm{cell\_z19}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{gsh}_{\mathrm{z19\_cell}}}{\mathrm{d} t} &= \frac{-2 \cdot v_{\mathrm{ROSDETOX\_z19}} + 2 \cdot v_{\mathrm{GR\_z19}}}{V_{\mathrm{cell\_z19}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{gssg}_{\mathrm{z19\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ROSDETOX\_z19}} - v_{\mathrm{GR\_z19}}}{V_{\mathrm{cell\_z19}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{z19\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{KD\_z19}}}{V_{\mathrm{cell\_z19}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{z19\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{ALTD\_z19}}}{V_{\mathrm{cell\_z19}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{z19\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{ASTD\_z19}}}{V_{\mathrm{cell\_z19}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{z19\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{LDHD\_z19}}}{V_{\mathrm{cell\_z19}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{z19\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ALTD\_z19}} - v_{\mathrm{ALTR\_z19}}}{V_{\mathrm{cell\_z19}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{z19\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ASTD\_z19}} - v_{\mathrm{ASTR\_z19}}}{V_{\mathrm{cell\_z19}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{z19\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{LDHD\_z19}} - v_{\mathrm{LDHR\_z19}}}{V_{\mathrm{cell\_z19}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{z19\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{KD\_z19}} - v_{\mathrm{KR\_z19}}}{V_{\mathrm{cell\_z19}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hmgb1}_{\mathrm{z19\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{HMGB1R\_z19}} - v_{\mathrm{HMGB1D\_z19}}}{V_{\mathrm{cell\_z19}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hmgb1c}_{\mathrm{z19\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{DAMPR\_z19}} + v_{\mathrm{HMGB1R\_z19}} - v_{\mathrm{HMGB1CD\_z19}}}{V_{\mathrm{cell\_z19}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{bsc}_{\mathrm{z19\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{NTCP\_z19}} - v_{\mathrm{BSEP\_z19}}}{V_{\mathrm{cell\_z19}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{suc}_{\mathrm{z19\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{SDH\_z19}}}{V_{\mathrm{cell\_z19}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{fa}_{\mathrm{z19\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{FAO\_z19}}}{V_{\mathrm{cell\_z19}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glc}_{\mathrm{z20\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GLCIM\_z20}} + v_{\mathrm{GLGP\_z20}} - v_{\mathrm{GLC2PYR\_z20}} - v_{\mathrm{PPP\_z20}}}{V_{\mathrm{cell\_z20}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{glyc}_{\mathrm{z20\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{GLGP\_z20}}}{V_{\mathrm{cell\_z20}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{o2}_{\mathrm{z20\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z20}}} \Bigl( v_{\mathrm{HBUP\_z20}} + v_{\mathrm{O2IM\_z20}} - 0.5 \cdot v_{\mathrm{OXPHOS\_z20}} - v_{\mathrm{ROSP\_z20}} \\
&\quad {} - 0.5 \cdot v_{\mathrm{SDH\_z20}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{pyr}_{\mathrm{z20\_cell}}}{\mathrm{d} t} &= \frac{2 \cdot v_{\mathrm{GLC2PYR\_z20}} - v_{\mathrm{LDH\_z20}} - v_{\mathrm{TCA\_z20}}}{V_{\mathrm{cell\_z20}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{lac}_{\mathrm{z20\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{LACEX\_z20}} + v_{\mathrm{LDH\_z20}}}{V_{\mathrm{cell\_z20}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{atp}_{\mathrm{z20\_cell}}}{\mathrm{d} t} &= \frac{2 \cdot v_{\mathrm{GLC2PYR\_z20}} - v_{\mathrm{ATPU\_z20}} + 3 \cdot v_{\mathrm{OXPHOS\_z20}} - v_{\mathrm{REP\_z20}}}{V_{\mathrm{cell\_z20}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{adp}_{\mathrm{z20\_cell}}}{\mathrm{d} t} &= \frac{-2 \cdot v_{\mathrm{GLC2PYR\_z20}} + v_{\mathrm{ATPU\_z20}} - 3 \cdot v_{\mathrm{OXPHOS\_z20}} + v_{\mathrm{REP\_z20}}}{V_{\mathrm{cell\_z20}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{nad}_{\mathrm{z20\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z20}}} \Bigl( -2 \cdot v_{\mathrm{GLC2PYR\_z20}} + v_{\mathrm{LDH\_z20}} - 5 \cdot v_{\mathrm{TCA\_z20}} + v_{\mathrm{OXPHOS\_z20}} \\
&\quad {} + v_{\mathrm{ROSP\_z20}} - 14 \cdot v_{\mathrm{FAO\_z20}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadh}_{\mathrm{z20\_cell}}}{\mathrm{d} t} &= \frac{1}{V_{\mathrm{cell\_z20}}} \Bigl( 2 \cdot v_{\mathrm{GLC2PYR\_z20}} - v_{\mathrm{LDH\_z20}} + 5 \cdot v_{\mathrm{TCA\_z20}} - v_{\mathrm{OXPHOS\_z20}} \\
&\quad {} - v_{\mathrm{ROSP\_z20}} + 14 \cdot v_{\mathrm{FAO\_z20}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadp}_{\mathrm{z20\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GR\_z20}} - 12 \cdot v_{\mathrm{PPP\_z20}}}{V_{\mathrm{cell\_z20}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{nadph}_{\mathrm{z20\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{GR\_z20}} + 12 \cdot v_{\mathrm{PPP\_z20}}}{V_{\mathrm{cell\_z20}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ros}_{\mathrm{z20\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ROSP\_z20}} - v_{\mathrm{ROSDETOX\_z20}} + v_{\mathrm{RET\_z20}}}{V_{\mathrm{cell\_z20}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{gsh}_{\mathrm{z20\_cell}}}{\mathrm{d} t} &= \frac{-2 \cdot v_{\mathrm{ROSDETOX\_z20}} + 2 \cdot v_{\mathrm{GR\_z20}}}{V_{\mathrm{cell\_z20}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{gssg}_{\mathrm{z20\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ROSDETOX\_z20}} - v_{\mathrm{GR\_z20}}}{V_{\mathrm{cell\_z20}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{z20\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{KD\_z20}}}{V_{\mathrm{cell\_z20}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{z20\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{ALTD\_z20}}}{V_{\mathrm{cell\_z20}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{z20\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{ASTD\_z20}}}{V_{\mathrm{cell\_z20}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{z20\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{LDHD\_z20}}}{V_{\mathrm{cell\_z20}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{alt}_{\mathrm{z20\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ALTD\_z20}} - v_{\mathrm{ALTR\_z20}}}{V_{\mathrm{cell\_z20}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ast}_{\mathrm{z20\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ASTD\_z20}} - v_{\mathrm{ASTR\_z20}}}{V_{\mathrm{cell\_z20}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ldh}_{\mathrm{z20\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{LDHD\_z20}} - v_{\mathrm{LDHR\_z20}}}{V_{\mathrm{cell\_z20}}} \\[1ex]
\frac{\mathrm{d} k_{\mathrm{z20\_dead}}}{\mathrm{d} t} &= \frac{v_{\mathrm{KD\_z20}} - v_{\mathrm{KR\_z20}}}{V_{\mathrm{cell\_z20}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hmgb1}_{\mathrm{z20\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{HMGB1R\_z20}} - v_{\mathrm{HMGB1D\_z20}}}{V_{\mathrm{cell\_z20}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{hmgb1c}_{\mathrm{z20\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{DAMPR\_z20}} + v_{\mathrm{HMGB1R\_z20}} - v_{\mathrm{HMGB1CD\_z20}}}{V_{\mathrm{cell\_z20}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{bsc}_{\mathrm{z20\_cell}}}{\mathrm{d} t} &= \frac{v_{\mathrm{NTCP\_z20}} - v_{\mathrm{BSEP\_z20}}}{V_{\mathrm{cell\_z20}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{suc}_{\mathrm{z20\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{SDH\_z20}}}{V_{\mathrm{cell\_z20}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{fa}_{\mathrm{z20\_cell}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{FAO\_z20}}}{V_{\mathrm{cell\_z20}}} \\[1ex]
\frac{\mathrm{d} f_{\mathrm{alive\_z1}}}{\mathrm{d} t} &= -v_{\mathrm{nec\_z1}} \cdot f_{\mathrm{alive\_z1}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{Vbile}_{\mathrm{z1}}}{\mathrm{d} t} &= \frac{\mathrm{M01}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z1}} \cdot V_{\mathrm{cell\_z1}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BILE}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z1\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z1\_cell}}} + \frac{\frac{\mathrm{BS}_{\mathrm{chol}} \cdot \mathrm{M01}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z1}} \cdot V_{\mathrm{cell\_z1}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z1\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z1\_cell}}} \cdot \mathrm{atp}_{\mathrm{z1\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z1\_cell}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{dmg}_{\mathrm{z1}}}{\mathrm{d} t} &= \frac{s_{\mathrm{sig\_z1}} \cdot \mathopen{}\left(s_{\mathrm{atp\_z1}} + \mathrm{NEC}_{\mathrm{f\_sig}} \cdot \mathopen{}\left(1 - s_{\mathrm{atp\_z1}}\right)\right) - \mathrm{dmg}_{\mathrm{z1}}}{\mathrm{NEC}_{\mathrm{tau}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{rep}_{\mathrm{z1}}}{\mathrm{d} t} &= \frac{\frac{-\mathrm{M01}_{\mathrm{\_f\_T}} \cdot \mathrm{REP}_{\mathrm{Vmax}} \cdot \mathrm{rep}_{\mathrm{z1}} \cdot \mathrm{atp}_{\mathrm{z1\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z1\_cell}}}}{\mathrm{REP}_{\mathrm{cap}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} f_{\mathrm{alive\_z2}}}{\mathrm{d} t} &= -v_{\mathrm{nec\_z2}} \cdot f_{\mathrm{alive\_z2}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{Vbile}_{\mathrm{z2}}}{\mathrm{d} t} &= \frac{\mathrm{M02}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z2}} \cdot V_{\mathrm{cell\_z2}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BILE}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z2\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z2\_cell}}} + \frac{\frac{\mathrm{BS}_{\mathrm{chol}} \cdot \mathrm{M02}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z2}} \cdot V_{\mathrm{cell\_z2}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z2\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z2\_cell}}} \cdot \mathrm{atp}_{\mathrm{z2\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z2\_cell}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{dmg}_{\mathrm{z2}}}{\mathrm{d} t} &= \frac{s_{\mathrm{sig\_z2}} \cdot \mathopen{}\left(s_{\mathrm{atp\_z2}} + \mathrm{NEC}_{\mathrm{f\_sig}} \cdot \mathopen{}\left(1 - s_{\mathrm{atp\_z2}}\right)\right) - \mathrm{dmg}_{\mathrm{z2}}}{\mathrm{NEC}_{\mathrm{tau}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{rep}_{\mathrm{z2}}}{\mathrm{d} t} &= \frac{\frac{-\mathrm{M02}_{\mathrm{\_f\_T}} \cdot \mathrm{REP}_{\mathrm{Vmax}} \cdot \mathrm{rep}_{\mathrm{z2}} \cdot \mathrm{atp}_{\mathrm{z2\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z2\_cell}}}}{\mathrm{REP}_{\mathrm{cap}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} f_{\mathrm{alive\_z3}}}{\mathrm{d} t} &= -v_{\mathrm{nec\_z3}} \cdot f_{\mathrm{alive\_z3}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{Vbile}_{\mathrm{z3}}}{\mathrm{d} t} &= \frac{\mathrm{M03}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z3}} \cdot V_{\mathrm{cell\_z3}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BILE}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z3\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z3\_cell}}} + \frac{\frac{\mathrm{BS}_{\mathrm{chol}} \cdot \mathrm{M03}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z3}} \cdot V_{\mathrm{cell\_z3}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z3\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z3\_cell}}} \cdot \mathrm{atp}_{\mathrm{z3\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z3\_cell}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{dmg}_{\mathrm{z3}}}{\mathrm{d} t} &= \frac{s_{\mathrm{sig\_z3}} \cdot \mathopen{}\left(s_{\mathrm{atp\_z3}} + \mathrm{NEC}_{\mathrm{f\_sig}} \cdot \mathopen{}\left(1 - s_{\mathrm{atp\_z3}}\right)\right) - \mathrm{dmg}_{\mathrm{z3}}}{\mathrm{NEC}_{\mathrm{tau}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{rep}_{\mathrm{z3}}}{\mathrm{d} t} &= \frac{\frac{-\mathrm{M03}_{\mathrm{\_f\_T}} \cdot \mathrm{REP}_{\mathrm{Vmax}} \cdot \mathrm{rep}_{\mathrm{z3}} \cdot \mathrm{atp}_{\mathrm{z3\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z3\_cell}}}}{\mathrm{REP}_{\mathrm{cap}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} f_{\mathrm{alive\_z4}}}{\mathrm{d} t} &= -v_{\mathrm{nec\_z4}} \cdot f_{\mathrm{alive\_z4}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{Vbile}_{\mathrm{z4}}}{\mathrm{d} t} &= \frac{\mathrm{M04}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z4}} \cdot V_{\mathrm{cell\_z4}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BILE}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z4\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z4\_cell}}} + \frac{\frac{\mathrm{BS}_{\mathrm{chol}} \cdot \mathrm{M04}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z4}} \cdot V_{\mathrm{cell\_z4}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z4\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z4\_cell}}} \cdot \mathrm{atp}_{\mathrm{z4\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z4\_cell}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{dmg}_{\mathrm{z4}}}{\mathrm{d} t} &= \frac{s_{\mathrm{sig\_z4}} \cdot \mathopen{}\left(s_{\mathrm{atp\_z4}} + \mathrm{NEC}_{\mathrm{f\_sig}} \cdot \mathopen{}\left(1 - s_{\mathrm{atp\_z4}}\right)\right) - \mathrm{dmg}_{\mathrm{z4}}}{\mathrm{NEC}_{\mathrm{tau}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{rep}_{\mathrm{z4}}}{\mathrm{d} t} &= \frac{\frac{-\mathrm{M04}_{\mathrm{\_f\_T}} \cdot \mathrm{REP}_{\mathrm{Vmax}} \cdot \mathrm{rep}_{\mathrm{z4}} \cdot \mathrm{atp}_{\mathrm{z4\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z4\_cell}}}}{\mathrm{REP}_{\mathrm{cap}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} f_{\mathrm{alive\_z5}}}{\mathrm{d} t} &= -v_{\mathrm{nec\_z5}} \cdot f_{\mathrm{alive\_z5}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{Vbile}_{\mathrm{z5}}}{\mathrm{d} t} &= \frac{\mathrm{M05}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z5}} \cdot V_{\mathrm{cell\_z5}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BILE}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z5\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z5\_cell}}} + \frac{\frac{\mathrm{BS}_{\mathrm{chol}} \cdot \mathrm{M05}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z5}} \cdot V_{\mathrm{cell\_z5}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z5\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z5\_cell}}} \cdot \mathrm{atp}_{\mathrm{z5\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z5\_cell}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{dmg}_{\mathrm{z5}}}{\mathrm{d} t} &= \frac{s_{\mathrm{sig\_z5}} \cdot \mathopen{}\left(s_{\mathrm{atp\_z5}} + \mathrm{NEC}_{\mathrm{f\_sig}} \cdot \mathopen{}\left(1 - s_{\mathrm{atp\_z5}}\right)\right) - \mathrm{dmg}_{\mathrm{z5}}}{\mathrm{NEC}_{\mathrm{tau}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{rep}_{\mathrm{z5}}}{\mathrm{d} t} &= \frac{\frac{-\mathrm{M05}_{\mathrm{\_f\_T}} \cdot \mathrm{REP}_{\mathrm{Vmax}} \cdot \mathrm{rep}_{\mathrm{z5}} \cdot \mathrm{atp}_{\mathrm{z5\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z5\_cell}}}}{\mathrm{REP}_{\mathrm{cap}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} f_{\mathrm{alive\_z6}}}{\mathrm{d} t} &= -v_{\mathrm{nec\_z6}} \cdot f_{\mathrm{alive\_z6}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{Vbile}_{\mathrm{z6}}}{\mathrm{d} t} &= \frac{\mathrm{M06}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z6}} \cdot V_{\mathrm{cell\_z6}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BILE}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z6\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z6\_cell}}} + \frac{\frac{\mathrm{BS}_{\mathrm{chol}} \cdot \mathrm{M06}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z6}} \cdot V_{\mathrm{cell\_z6}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z6\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z6\_cell}}} \cdot \mathrm{atp}_{\mathrm{z6\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z6\_cell}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{dmg}_{\mathrm{z6}}}{\mathrm{d} t} &= \frac{s_{\mathrm{sig\_z6}} \cdot \mathopen{}\left(s_{\mathrm{atp\_z6}} + \mathrm{NEC}_{\mathrm{f\_sig}} \cdot \mathopen{}\left(1 - s_{\mathrm{atp\_z6}}\right)\right) - \mathrm{dmg}_{\mathrm{z6}}}{\mathrm{NEC}_{\mathrm{tau}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{rep}_{\mathrm{z6}}}{\mathrm{d} t} &= \frac{\frac{-\mathrm{M06}_{\mathrm{\_f\_T}} \cdot \mathrm{REP}_{\mathrm{Vmax}} \cdot \mathrm{rep}_{\mathrm{z6}} \cdot \mathrm{atp}_{\mathrm{z6\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z6\_cell}}}}{\mathrm{REP}_{\mathrm{cap}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} f_{\mathrm{alive\_z7}}}{\mathrm{d} t} &= -v_{\mathrm{nec\_z7}} \cdot f_{\mathrm{alive\_z7}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{Vbile}_{\mathrm{z7}}}{\mathrm{d} t} &= \frac{\mathrm{M07}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z7}} \cdot V_{\mathrm{cell\_z7}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BILE}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z7\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z7\_cell}}} + \frac{\frac{\mathrm{BS}_{\mathrm{chol}} \cdot \mathrm{M07}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z7}} \cdot V_{\mathrm{cell\_z7}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z7\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z7\_cell}}} \cdot \mathrm{atp}_{\mathrm{z7\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z7\_cell}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{dmg}_{\mathrm{z7}}}{\mathrm{d} t} &= \frac{s_{\mathrm{sig\_z7}} \cdot \mathopen{}\left(s_{\mathrm{atp\_z7}} + \mathrm{NEC}_{\mathrm{f\_sig}} \cdot \mathopen{}\left(1 - s_{\mathrm{atp\_z7}}\right)\right) - \mathrm{dmg}_{\mathrm{z7}}}{\mathrm{NEC}_{\mathrm{tau}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{rep}_{\mathrm{z7}}}{\mathrm{d} t} &= \frac{\frac{-\mathrm{M07}_{\mathrm{\_f\_T}} \cdot \mathrm{REP}_{\mathrm{Vmax}} \cdot \mathrm{rep}_{\mathrm{z7}} \cdot \mathrm{atp}_{\mathrm{z7\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z7\_cell}}}}{\mathrm{REP}_{\mathrm{cap}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} f_{\mathrm{alive\_z8}}}{\mathrm{d} t} &= -v_{\mathrm{nec\_z8}} \cdot f_{\mathrm{alive\_z8}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{Vbile}_{\mathrm{z8}}}{\mathrm{d} t} &= \frac{\mathrm{M08}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z8}} \cdot V_{\mathrm{cell\_z8}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BILE}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z8\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z8\_cell}}} + \frac{\frac{\mathrm{BS}_{\mathrm{chol}} \cdot \mathrm{M08}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z8}} \cdot V_{\mathrm{cell\_z8}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z8\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z8\_cell}}} \cdot \mathrm{atp}_{\mathrm{z8\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z8\_cell}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{dmg}_{\mathrm{z8}}}{\mathrm{d} t} &= \frac{s_{\mathrm{sig\_z8}} \cdot \mathopen{}\left(s_{\mathrm{atp\_z8}} + \mathrm{NEC}_{\mathrm{f\_sig}} \cdot \mathopen{}\left(1 - s_{\mathrm{atp\_z8}}\right)\right) - \mathrm{dmg}_{\mathrm{z8}}}{\mathrm{NEC}_{\mathrm{tau}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{rep}_{\mathrm{z8}}}{\mathrm{d} t} &= \frac{\frac{-\mathrm{M08}_{\mathrm{\_f\_T}} \cdot \mathrm{REP}_{\mathrm{Vmax}} \cdot \mathrm{rep}_{\mathrm{z8}} \cdot \mathrm{atp}_{\mathrm{z8\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z8\_cell}}}}{\mathrm{REP}_{\mathrm{cap}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} f_{\mathrm{alive\_z9}}}{\mathrm{d} t} &= -v_{\mathrm{nec\_z9}} \cdot f_{\mathrm{alive\_z9}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{Vbile}_{\mathrm{z9}}}{\mathrm{d} t} &= \frac{\mathrm{M09}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z9}} \cdot V_{\mathrm{cell\_z9}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BILE}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z9\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z9\_cell}}} + \frac{\frac{\mathrm{BS}_{\mathrm{chol}} \cdot \mathrm{M09}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z9}} \cdot V_{\mathrm{cell\_z9}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z9\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z9\_cell}}} \cdot \mathrm{atp}_{\mathrm{z9\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z9\_cell}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{dmg}_{\mathrm{z9}}}{\mathrm{d} t} &= \frac{s_{\mathrm{sig\_z9}} \cdot \mathopen{}\left(s_{\mathrm{atp\_z9}} + \mathrm{NEC}_{\mathrm{f\_sig}} \cdot \mathopen{}\left(1 - s_{\mathrm{atp\_z9}}\right)\right) - \mathrm{dmg}_{\mathrm{z9}}}{\mathrm{NEC}_{\mathrm{tau}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{rep}_{\mathrm{z9}}}{\mathrm{d} t} &= \frac{\frac{-\mathrm{M09}_{\mathrm{\_f\_T}} \cdot \mathrm{REP}_{\mathrm{Vmax}} \cdot \mathrm{rep}_{\mathrm{z9}} \cdot \mathrm{atp}_{\mathrm{z9\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z9\_cell}}}}{\mathrm{REP}_{\mathrm{cap}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} f_{\mathrm{alive\_z10}}}{\mathrm{d} t} &= -v_{\mathrm{nec\_z10}} \cdot f_{\mathrm{alive\_z10}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{Vbile}_{\mathrm{z10}}}{\mathrm{d} t} &= \frac{\mathrm{M10}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z10}} \cdot V_{\mathrm{cell\_z10}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BILE}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z10\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z10\_cell}}} + \frac{\frac{\mathrm{BS}_{\mathrm{chol}} \cdot \mathrm{M10}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z10}} \cdot V_{\mathrm{cell\_z10}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z10\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z10\_cell}}} \cdot \mathrm{atp}_{\mathrm{z10\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z10\_cell}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{dmg}_{\mathrm{z10}}}{\mathrm{d} t} &= \frac{s_{\mathrm{sig\_z10}} \cdot \mathopen{}\left(s_{\mathrm{atp\_z10}} + \mathrm{NEC}_{\mathrm{f\_sig}} \cdot \mathopen{}\left(1 - s_{\mathrm{atp\_z10}}\right)\right) - \mathrm{dmg}_{\mathrm{z10}}}{\mathrm{NEC}_{\mathrm{tau}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{rep}_{\mathrm{z10}}}{\mathrm{d} t} &= \frac{\frac{-\mathrm{M10}_{\mathrm{\_f\_T}} \cdot \mathrm{REP}_{\mathrm{Vmax}} \cdot \mathrm{rep}_{\mathrm{z10}} \cdot \mathrm{atp}_{\mathrm{z10\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z10\_cell}}}}{\mathrm{REP}_{\mathrm{cap}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} f_{\mathrm{alive\_z11}}}{\mathrm{d} t} &= -v_{\mathrm{nec\_z11}} \cdot f_{\mathrm{alive\_z11}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{Vbile}_{\mathrm{z11}}}{\mathrm{d} t} &= \frac{\mathrm{M11}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z11}} \cdot V_{\mathrm{cell\_z11}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BILE}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z11\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z11\_cell}}} + \frac{\frac{\mathrm{BS}_{\mathrm{chol}} \cdot \mathrm{M11}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z11}} \cdot V_{\mathrm{cell\_z11}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z11\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z11\_cell}}} \cdot \mathrm{atp}_{\mathrm{z11\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z11\_cell}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{dmg}_{\mathrm{z11}}}{\mathrm{d} t} &= \frac{s_{\mathrm{sig\_z11}} \cdot \mathopen{}\left(s_{\mathrm{atp\_z11}} + \mathrm{NEC}_{\mathrm{f\_sig}} \cdot \mathopen{}\left(1 - s_{\mathrm{atp\_z11}}\right)\right) - \mathrm{dmg}_{\mathrm{z11}}}{\mathrm{NEC}_{\mathrm{tau}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{rep}_{\mathrm{z11}}}{\mathrm{d} t} &= \frac{\frac{-\mathrm{M11}_{\mathrm{\_f\_T}} \cdot \mathrm{REP}_{\mathrm{Vmax}} \cdot \mathrm{rep}_{\mathrm{z11}} \cdot \mathrm{atp}_{\mathrm{z11\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z11\_cell}}}}{\mathrm{REP}_{\mathrm{cap}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} f_{\mathrm{alive\_z12}}}{\mathrm{d} t} &= -v_{\mathrm{nec\_z12}} \cdot f_{\mathrm{alive\_z12}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{Vbile}_{\mathrm{z12}}}{\mathrm{d} t} &= \frac{\mathrm{M12}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z12}} \cdot V_{\mathrm{cell\_z12}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BILE}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z12\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z12\_cell}}} + \frac{\frac{\mathrm{BS}_{\mathrm{chol}} \cdot \mathrm{M12}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z12}} \cdot V_{\mathrm{cell\_z12}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z12\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z12\_cell}}} \cdot \mathrm{atp}_{\mathrm{z12\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z12\_cell}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{dmg}_{\mathrm{z12}}}{\mathrm{d} t} &= \frac{s_{\mathrm{sig\_z12}} \cdot \mathopen{}\left(s_{\mathrm{atp\_z12}} + \mathrm{NEC}_{\mathrm{f\_sig}} \cdot \mathopen{}\left(1 - s_{\mathrm{atp\_z12}}\right)\right) - \mathrm{dmg}_{\mathrm{z12}}}{\mathrm{NEC}_{\mathrm{tau}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{rep}_{\mathrm{z12}}}{\mathrm{d} t} &= \frac{\frac{-\mathrm{M12}_{\mathrm{\_f\_T}} \cdot \mathrm{REP}_{\mathrm{Vmax}} \cdot \mathrm{rep}_{\mathrm{z12}} \cdot \mathrm{atp}_{\mathrm{z12\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z12\_cell}}}}{\mathrm{REP}_{\mathrm{cap}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} f_{\mathrm{alive\_z13}}}{\mathrm{d} t} &= -v_{\mathrm{nec\_z13}} \cdot f_{\mathrm{alive\_z13}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{Vbile}_{\mathrm{z13}}}{\mathrm{d} t} &= \frac{\mathrm{M13}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z13}} \cdot V_{\mathrm{cell\_z13}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BILE}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z13\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z13\_cell}}} + \frac{\frac{\mathrm{BS}_{\mathrm{chol}} \cdot \mathrm{M13}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z13}} \cdot V_{\mathrm{cell\_z13}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z13\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z13\_cell}}} \cdot \mathrm{atp}_{\mathrm{z13\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z13\_cell}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{dmg}_{\mathrm{z13}}}{\mathrm{d} t} &= \frac{s_{\mathrm{sig\_z13}} \cdot \mathopen{}\left(s_{\mathrm{atp\_z13}} + \mathrm{NEC}_{\mathrm{f\_sig}} \cdot \mathopen{}\left(1 - s_{\mathrm{atp\_z13}}\right)\right) - \mathrm{dmg}_{\mathrm{z13}}}{\mathrm{NEC}_{\mathrm{tau}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{rep}_{\mathrm{z13}}}{\mathrm{d} t} &= \frac{\frac{-\mathrm{M13}_{\mathrm{\_f\_T}} \cdot \mathrm{REP}_{\mathrm{Vmax}} \cdot \mathrm{rep}_{\mathrm{z13}} \cdot \mathrm{atp}_{\mathrm{z13\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z13\_cell}}}}{\mathrm{REP}_{\mathrm{cap}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} f_{\mathrm{alive\_z14}}}{\mathrm{d} t} &= -v_{\mathrm{nec\_z14}} \cdot f_{\mathrm{alive\_z14}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{Vbile}_{\mathrm{z14}}}{\mathrm{d} t} &= \frac{\mathrm{M14}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z14}} \cdot V_{\mathrm{cell\_z14}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BILE}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z14\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z14\_cell}}} + \frac{\frac{\mathrm{BS}_{\mathrm{chol}} \cdot \mathrm{M14}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z14}} \cdot V_{\mathrm{cell\_z14}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z14\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z14\_cell}}} \cdot \mathrm{atp}_{\mathrm{z14\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z14\_cell}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{dmg}_{\mathrm{z14}}}{\mathrm{d} t} &= \frac{s_{\mathrm{sig\_z14}} \cdot \mathopen{}\left(s_{\mathrm{atp\_z14}} + \mathrm{NEC}_{\mathrm{f\_sig}} \cdot \mathopen{}\left(1 - s_{\mathrm{atp\_z14}}\right)\right) - \mathrm{dmg}_{\mathrm{z14}}}{\mathrm{NEC}_{\mathrm{tau}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{rep}_{\mathrm{z14}}}{\mathrm{d} t} &= \frac{\frac{-\mathrm{M14}_{\mathrm{\_f\_T}} \cdot \mathrm{REP}_{\mathrm{Vmax}} \cdot \mathrm{rep}_{\mathrm{z14}} \cdot \mathrm{atp}_{\mathrm{z14\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z14\_cell}}}}{\mathrm{REP}_{\mathrm{cap}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} f_{\mathrm{alive\_z15}}}{\mathrm{d} t} &= -v_{\mathrm{nec\_z15}} \cdot f_{\mathrm{alive\_z15}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{Vbile}_{\mathrm{z15}}}{\mathrm{d} t} &= \frac{\mathrm{M15}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z15}} \cdot V_{\mathrm{cell\_z15}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BILE}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z15\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z15\_cell}}} + \frac{\frac{\mathrm{BS}_{\mathrm{chol}} \cdot \mathrm{M15}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z15}} \cdot V_{\mathrm{cell\_z15}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z15\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z15\_cell}}} \cdot \mathrm{atp}_{\mathrm{z15\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z15\_cell}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{dmg}_{\mathrm{z15}}}{\mathrm{d} t} &= \frac{s_{\mathrm{sig\_z15}} \cdot \mathopen{}\left(s_{\mathrm{atp\_z15}} + \mathrm{NEC}_{\mathrm{f\_sig}} \cdot \mathopen{}\left(1 - s_{\mathrm{atp\_z15}}\right)\right) - \mathrm{dmg}_{\mathrm{z15}}}{\mathrm{NEC}_{\mathrm{tau}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{rep}_{\mathrm{z15}}}{\mathrm{d} t} &= \frac{\frac{-\mathrm{M15}_{\mathrm{\_f\_T}} \cdot \mathrm{REP}_{\mathrm{Vmax}} \cdot \mathrm{rep}_{\mathrm{z15}} \cdot \mathrm{atp}_{\mathrm{z15\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z15\_cell}}}}{\mathrm{REP}_{\mathrm{cap}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} f_{\mathrm{alive\_z16}}}{\mathrm{d} t} &= -v_{\mathrm{nec\_z16}} \cdot f_{\mathrm{alive\_z16}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{Vbile}_{\mathrm{z16}}}{\mathrm{d} t} &= \frac{\mathrm{M16}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z16}} \cdot V_{\mathrm{cell\_z16}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BILE}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z16\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z16\_cell}}} + \frac{\frac{\mathrm{BS}_{\mathrm{chol}} \cdot \mathrm{M16}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z16}} \cdot V_{\mathrm{cell\_z16}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z16\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z16\_cell}}} \cdot \mathrm{atp}_{\mathrm{z16\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z16\_cell}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{dmg}_{\mathrm{z16}}}{\mathrm{d} t} &= \frac{s_{\mathrm{sig\_z16}} \cdot \mathopen{}\left(s_{\mathrm{atp\_z16}} + \mathrm{NEC}_{\mathrm{f\_sig}} \cdot \mathopen{}\left(1 - s_{\mathrm{atp\_z16}}\right)\right) - \mathrm{dmg}_{\mathrm{z16}}}{\mathrm{NEC}_{\mathrm{tau}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{rep}_{\mathrm{z16}}}{\mathrm{d} t} &= \frac{\frac{-\mathrm{M16}_{\mathrm{\_f\_T}} \cdot \mathrm{REP}_{\mathrm{Vmax}} \cdot \mathrm{rep}_{\mathrm{z16}} \cdot \mathrm{atp}_{\mathrm{z16\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z16\_cell}}}}{\mathrm{REP}_{\mathrm{cap}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} f_{\mathrm{alive\_z17}}}{\mathrm{d} t} &= -v_{\mathrm{nec\_z17}} \cdot f_{\mathrm{alive\_z17}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{Vbile}_{\mathrm{z17}}}{\mathrm{d} t} &= \frac{\mathrm{M17}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z17}} \cdot V_{\mathrm{cell\_z17}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BILE}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z17\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z17\_cell}}} + \frac{\frac{\mathrm{BS}_{\mathrm{chol}} \cdot \mathrm{M17}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z17}} \cdot V_{\mathrm{cell\_z17}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z17\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z17\_cell}}} \cdot \mathrm{atp}_{\mathrm{z17\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z17\_cell}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{dmg}_{\mathrm{z17}}}{\mathrm{d} t} &= \frac{s_{\mathrm{sig\_z17}} \cdot \mathopen{}\left(s_{\mathrm{atp\_z17}} + \mathrm{NEC}_{\mathrm{f\_sig}} \cdot \mathopen{}\left(1 - s_{\mathrm{atp\_z17}}\right)\right) - \mathrm{dmg}_{\mathrm{z17}}}{\mathrm{NEC}_{\mathrm{tau}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{rep}_{\mathrm{z17}}}{\mathrm{d} t} &= \frac{\frac{-\mathrm{M17}_{\mathrm{\_f\_T}} \cdot \mathrm{REP}_{\mathrm{Vmax}} \cdot \mathrm{rep}_{\mathrm{z17}} \cdot \mathrm{atp}_{\mathrm{z17\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z17\_cell}}}}{\mathrm{REP}_{\mathrm{cap}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} f_{\mathrm{alive\_z18}}}{\mathrm{d} t} &= -v_{\mathrm{nec\_z18}} \cdot f_{\mathrm{alive\_z18}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{Vbile}_{\mathrm{z18}}}{\mathrm{d} t} &= \frac{\mathrm{M18}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z18}} \cdot V_{\mathrm{cell\_z18}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BILE}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z18\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z18\_cell}}} + \frac{\frac{\mathrm{BS}_{\mathrm{chol}} \cdot \mathrm{M18}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z18}} \cdot V_{\mathrm{cell\_z18}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z18\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z18\_cell}}} \cdot \mathrm{atp}_{\mathrm{z18\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z18\_cell}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{dmg}_{\mathrm{z18}}}{\mathrm{d} t} &= \frac{s_{\mathrm{sig\_z18}} \cdot \mathopen{}\left(s_{\mathrm{atp\_z18}} + \mathrm{NEC}_{\mathrm{f\_sig}} \cdot \mathopen{}\left(1 - s_{\mathrm{atp\_z18}}\right)\right) - \mathrm{dmg}_{\mathrm{z18}}}{\mathrm{NEC}_{\mathrm{tau}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{rep}_{\mathrm{z18}}}{\mathrm{d} t} &= \frac{\frac{-\mathrm{M18}_{\mathrm{\_f\_T}} \cdot \mathrm{REP}_{\mathrm{Vmax}} \cdot \mathrm{rep}_{\mathrm{z18}} \cdot \mathrm{atp}_{\mathrm{z18\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z18\_cell}}}}{\mathrm{REP}_{\mathrm{cap}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} f_{\mathrm{alive\_z19}}}{\mathrm{d} t} &= -v_{\mathrm{nec\_z19}} \cdot f_{\mathrm{alive\_z19}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{Vbile}_{\mathrm{z19}}}{\mathrm{d} t} &= \frac{\mathrm{M19}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z19}} \cdot V_{\mathrm{cell\_z19}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BILE}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z19\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z19\_cell}}} + \frac{\frac{\mathrm{BS}_{\mathrm{chol}} \cdot \mathrm{M19}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z19}} \cdot V_{\mathrm{cell\_z19}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z19\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z19\_cell}}} \cdot \mathrm{atp}_{\mathrm{z19\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z19\_cell}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{dmg}_{\mathrm{z19}}}{\mathrm{d} t} &= \frac{s_{\mathrm{sig\_z19}} \cdot \mathopen{}\left(s_{\mathrm{atp\_z19}} + \mathrm{NEC}_{\mathrm{f\_sig}} \cdot \mathopen{}\left(1 - s_{\mathrm{atp\_z19}}\right)\right) - \mathrm{dmg}_{\mathrm{z19}}}{\mathrm{NEC}_{\mathrm{tau}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{rep}_{\mathrm{z19}}}{\mathrm{d} t} &= \frac{\frac{-\mathrm{M19}_{\mathrm{\_f\_T}} \cdot \mathrm{REP}_{\mathrm{Vmax}} \cdot \mathrm{rep}_{\mathrm{z19}} \cdot \mathrm{atp}_{\mathrm{z19\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z19\_cell}}}}{\mathrm{REP}_{\mathrm{cap}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} f_{\mathrm{alive\_z20}}}{\mathrm{d} t} &= -v_{\mathrm{nec\_z20}} \cdot f_{\mathrm{alive\_z20}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{Vbile}_{\mathrm{z20}}}{\mathrm{d} t} &= \frac{\mathrm{M20}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z20}} \cdot V_{\mathrm{cell\_z20}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BILE}_{\mathrm{Vmax}} \cdot \mathrm{atp}_{\mathrm{z20\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z20\_cell}}} + \frac{\frac{\mathrm{BS}_{\mathrm{chol}} \cdot \mathrm{M20}_{\mathrm{\_f\_T}} \cdot f_{\mathrm{alive\_z20}} \cdot V_{\mathrm{cell\_z20}} \cdot f_{\mathrm{bile\_donor}} \cdot \mathrm{BSEP}_{\mathrm{Vmax}} \cdot \mathrm{bsc}_{\mathrm{z20\_cell}}}{\mathrm{BSEP}_{\mathrm{Km}} + \mathrm{bsc}_{\mathrm{z20\_cell}}} \cdot \mathrm{atp}_{\mathrm{z20\_cell}}}{\mathrm{BILE}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z20\_cell}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{dmg}_{\mathrm{z20}}}{\mathrm{d} t} &= \frac{s_{\mathrm{sig\_z20}} \cdot \mathopen{}\left(s_{\mathrm{atp\_z20}} + \mathrm{NEC}_{\mathrm{f\_sig}} \cdot \mathopen{}\left(1 - s_{\mathrm{atp\_z20}}\right)\right) - \mathrm{dmg}_{\mathrm{z20}}}{\mathrm{NEC}_{\mathrm{tau}}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{rep}_{\mathrm{z20}}}{\mathrm{d} t} &= \frac{\frac{-\mathrm{M20}_{\mathrm{\_f\_T}} \cdot \mathrm{REP}_{\mathrm{Vmax}} \cdot \mathrm{rep}_{\mathrm{z20}} \cdot \mathrm{atp}_{\mathrm{z20\_cell}}}{\mathrm{ATPU}_{\mathrm{Km\_atp}} + \mathrm{atp}_{\mathrm{z20\_cell}}}}{\mathrm{REP}_{\mathrm{cap}}} \qquad \text{(rate rule)}
\end{aligned}
$$
