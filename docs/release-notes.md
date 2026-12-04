# Release notes

## Release notes for machine_perfusion-model 0.4.2

Made from pkdb_models f412eb9755 with pkpdsim 0.62.2.

App: <https://matthiaskoenig.github.io/machine_perfusion-model/machine_perfusion_app.html>

The changes since 0.4.1.

### Core libraries

sbmlsim 0.69.3 → 0.69.4:

- **sbmlsim-core 0.67.1** ([#870](https://github.com/matthiaskoenig/sbmlsim/pull/870), sbmlsim-core#306).
- **sbmlsim-web 0.14.3 is vendored** ([#870](https://github.com/matthiaskoenig/sbmlsim/pull/870)).
- Figures whose curves start at 0, every timecourse of a concentration after a dose, have a y axis from 0, where they had a margin of 5 % of the span below 0; the docs outputs are written again.
- Run the factory again (or `sbmlsim.webapp.assets.write_assets`) to update the committed web apps and browser exports.

### Libraries

| Package | Previous | New |
| --- | --- | --- |
| `sbmlsim` | 0.69.3 | 0.69.4 |
| `sbmlsim-core` | 0.67.0 | 0.67.1 |

<details>
<summary>All changed packages</summary>

| Package | Previous | New |
| --- | --- | --- |
| `sbmlsim` | 0.69.3 | 0.69.4 |
| `sbmlsim-core` | 0.67.0 | 0.67.1 |

</details>

### Data

No changes.

### Analysis

#### Models

- `machine_perfusion_liver.xml`: changed, with the same species, reactions and parameter values
- `machine_perfusion_liver_core.xml`: changed, with the same species, reactions and parameter values
- `machine_perfusion_liver_flat.xml`: changed, with the same species, reactions and parameter values

#### Experiments

No changes.

#### Fits

No changes.

## Release notes for machine_perfusion-model 0.4.1

Made from pkdb_models 6292fa57a0 with pkpdsim 0.62.2.

App: <https://matthiaskoenig.github.io/machine_perfusion-model/machine_perfusion_app.html>

The changes since 0.4.0.

### Core libraries

sbmlsim 0.69.2 → 0.69.3:

- **A y axis whose error bars reach below 0 starts at 0** ([#866](https://github.com/matthiaskoenig/sbmlsim/pull/866)).
- **sbmlsim-web 0.14.2 is vendored** ([#867](https://github.com/matthiaskoenig/sbmlsim/pull/867)).
- Experiment figures whose error bars reach below 0 have a y axis from 0.
- Run the factory again (or `sbmlsim.webapp.assets.write_assets`) to update the committed web apps and browser exports.

### Libraries

| Package | Previous | New |
| --- | --- | --- |
| `sbmlsim` | 0.69.2 | 0.69.3 |

<details>
<summary>All changed packages</summary>

| Package | Previous | New |
| --- | --- | --- |
| `sbmlsim` | 0.69.2 | 0.69.3 |

</details>

### Data

No changes.

### Analysis

#### Models

- `machine_perfusion_liver.xml`: changed, with the same species, reactions and parameter values
- `machine_perfusion_liver_core.xml`: changed, with the same species, reactions and parameter values
- `machine_perfusion_liver_flat.xml`: changed, with the same species, reactions and parameter values

#### Experiments

No changes.

#### Fits

No changes.

## Release notes for machine_perfusion-model 0.4.0

Made from pkdb_models a94c154849 with pkpdsim 0.62.2.

App: <https://matthiaskoenig.github.io/machine_perfusion-model/machine_perfusion_app.html>

The changes since 0.3.1.

### Core libraries

pkpdsim 0.62.0 → 0.62.2:

- **The readouts of the default app name their substance.**
- **The delta of an observer is named by the observer** (`PBPKDefinition.deltas`): `<id>_delta` is the `change of <name of the observer> over its start` and `<id>_0` the `<name of the observer> at the start`, the name without its unit, instead of the id of the observer (`change of Carm_crtn over its start`).
- **The stops of a dose knob are labelled to 3 significant digits.**

sbmlsim 0.69.1 → 0.69.2:

- **A reader sees the name of a unit of a model** ([#863](https://github.com/matthiaskoenig/sbmlsim/pull/863)).
- The legend of a scan over a target given without a quantity names the unit of the model in the short form, as the axes do: `1/h`, not `1/hr`.
- Run the factory again (or `sbmlsim.webapp.assets.write_assets`) to update the committed web apps and bundles of models with such units.

### Libraries

| Package | Previous | New |
| --- | --- | --- |
| `pkpdsim` | 0.62.0 | 0.62.2 |
| `sbmlsim` | 0.69.1 | 0.69.2 |

<details>
<summary>All changed packages</summary>

| Package | Previous | New |
| --- | --- | --- |
| `pkpdsim` | 0.62.0 | 0.62.2 |
| `sbmlsim` | 0.69.1 | 0.69.2 |

</details>

### Data

No changes.

### Analysis

#### Models

- `machine_perfusion_liver.xml`: changed values `ALT_content` 1512.67 → 1516.41, `AST_content` 2040.4 → 2047.27, `ATPU_Vmax` 19.4143 → 19.4034, `BILE_Km_atp` 4.22689 → 4.33684, `BILE_Vmax` 0.0057993 → 0.00593255, `BSEP_Vmax` 0.0594557 → 0.0594103, `DAMP_Km` 0.00559495 → 0.00559314, `DAMP_content` 2.07708 → 2.11141, `Ea` 88637.9 → 88921.1, `FAO_Vmax` 0.480262 → 0.482881, `GLC2PYR_Ki_atp` 0.341254 → 0.336601, `GLC2PYR_Vmax` 6.04117 → 6.15403, `GLCIM_Vmax` 0.911565 → 0.966974, `GLGP_Vmax` 1.36191 → 1.39851, `HMGB1R_Km_ros` 0.958829 → 0.955885, `HMGB1R_k` 0.00255549 → 0.00255815, `HMGB1X_k` 1.07106e-06 → 1.07101e-06, `LDH_content` 1834.2 → 1847.11, `NEC_atp` 0.0513819 → 0.0513442, `NEC_f_sig` 0.0159439 → 0.0159364, `NEC_k` 0.00793466 → 0.00762094, `NEC_tau` 30.968 → 27.0379, `PS_HB` 1.28959 → 1.29567, `PS_O2` 7.92614 → 7.83409, `REP_Vmax` 16.2411 → 16.9616, `REP_cap` 138.998 → 146.305, `REP_wi` 1.98512 → 1.90775, `RET_f` 0.000656393 → 0.000656314, `ROSP_Vmax` 4.65122 → 4.66501, `ROSP_o2` 0.134265 → 0.134057, `WI_k` 0.00764635 → 0.00709834, `WI_nec` 5.32684e-05 → 4.82674e-05, `WI_ox` 0.97996 → 0.979966, `glyc_start` 289.941 → 291.972, `k_oxy` 35.179 → 36.2528
- `machine_perfusion_liver_core.xml`: changed values `ALT_content` 1512.67 → 1516.41, `AST_content` 2040.4 → 2047.27, `ATPU_Vmax` 19.4143 → 19.4034, `BILE_Km_atp` 4.22689 → 4.33684, `BILE_Vmax` 0.0057993 → 0.00593255, `BSEP_Vmax` 0.0594557 → 0.0594103, `DAMP_Km` 0.00559495 → 0.00559314, `DAMP_content` 2.07708 → 2.11141, `Ea` 88637.9 → 88921.1, `FAO_Vmax` 0.480262 → 0.482881, `GLC2PYR_Ki_atp` 0.341254 → 0.336601, `GLC2PYR_Vmax` 6.04117 → 6.15403, `GLCIM_Vmax` 0.911565 → 0.966974, `GLGP_Vmax` 1.36191 → 1.39851, `HMGB1R_Km_ros` 0.958829 → 0.955885, `HMGB1R_k` 0.00255549 → 0.00255815, `HMGB1X_k` 1.07106e-06 → 1.07101e-06, `LDH_content` 1834.2 → 1847.11, `NEC_atp` 0.0513819 → 0.0513442, `NEC_f_sig` 0.0159439 → 0.0159364, `NEC_k` 0.00793466 → 0.00762094, `NEC_tau` 30.968 → 27.0379, `PS_HB` 1.28959 → 1.29567, `PS_O2` 7.92614 → 7.83409, `REP_Vmax` 16.2411 → 16.9616, `REP_cap` 138.998 → 146.305, `REP_wi` 1.98512 → 1.90775, `RET_f` 0.000656393 → 0.000656314, `ROSP_Vmax` 4.65122 → 4.66501, `ROSP_o2` 0.134265 → 0.134057, `WI_k` 0.00764635 → 0.00709834, `WI_nec` 5.32684e-05 → 4.82674e-05, `WI_ox` 0.97996 → 0.979966, `glyc_start` 289.941 → 291.972
- `machine_perfusion_liver_flat.xml`: changed values `ALT_content` 1512.67 → 1516.41, `AST_content` 2040.4 → 2047.27, `ATPU_Vmax` 19.4143 → 19.4034, `BILE_Km_atp` 4.22689 → 4.33684, `BILE_Vmax` 0.0057993 → 0.00593255, `BSEP_Vmax` 0.0594557 → 0.0594103, `DAMP_Km` 0.00559495 → 0.00559314, `DAMP_content` 2.07708 → 2.11141, `Ea` 88637.9 → 88921.1, `FAO_Vmax` 0.480262 → 0.482881, `GLC2PYR_Ki_atp` 0.341254 → 0.336601, `GLC2PYR_Vmax` 6.04117 → 6.15403, `GLCIM_Vmax` 0.911565 → 0.966974, `GLGP_Vmax` 1.36191 → 1.39851, `HMGB1R_Km_ros` 0.958829 → 0.955885, `HMGB1R_k` 0.00255549 → 0.00255815, `HMGB1X_k` 1.07106e-06 → 1.07101e-06, `LDH_content` 1834.2 → 1847.11, `NEC_atp` 0.0513819 → 0.0513442, `NEC_f_sig` 0.0159439 → 0.0159364, `NEC_k` 0.00793466 → 0.00762094, `NEC_tau` 30.968 → 27.0379, `PS_HB` 1.28959 → 1.29567, `PS_O2` 7.92614 → 7.83409, `REP_Vmax` 16.2411 → 16.9616, `REP_cap` 138.998 → 146.305, `REP_wi` 1.98512 → 1.90775, `RET_f` 0.000656393 → 0.000656314, `ROSP_Vmax` 4.65122 → 4.66501, `ROSP_o2` 0.134265 → 0.134057, `WI_k` 0.00764635 → 0.00709834, `WI_nec` 5.32684e-05 → 4.82674e-05, `WI_ox` 0.97996 → 0.979966, `glyc_start` 289.941 → 291.972, `k_oxy` 35.179 → 36.2528

#### Experiments

No changes.

#### Fits

- `NMP`: `NMP_20261201_114311__1a3cb` → `NMP_20261203_234348__f68f5`, moved `ALT_content` 1512.67 → 1516.41, `AST_content` 2040.4 → 2047.27, `ATPU_Vmax` 19.4143 → 19.4034, `BILE_Km_atp` 4.22689 → 4.33684, `BILE_Vmax` 0.0057993 → 0.00593255, `BSEP_Vmax` 0.0594557 → 0.0594103, `DAMP_Km` 0.00559495 → 0.00559314, `DAMP_content` 2.07708 → 2.11141, `Ea` 88637.9 → 88921.1, `FAO_Vmax` 0.480262 → 0.482881, `GLC2PYR_Ki_atp` 0.341254 → 0.336601, `GLC2PYR_Vmax` 6.04117 → 6.15403, `GLCIM_Vmax` 0.911565 → 0.966974, `GLGP_Vmax` 1.36191 → 1.39851, `HMGB1R_Km_ros` 0.958829 → 0.955885, `HMGB1R_k` 0.00255549 → 0.00255815, `HMGB1X_k` 1.07106e-06 → 1.07101e-06, `LDH_content` 1834.2 → 1847.11, `NEC_atp` 0.0513819 → 0.0513442, `NEC_f_sig` 0.0159439 → 0.0159364, `NEC_k` 0.00793466 → 0.00762094, `NEC_tau` 30.968 → 27.0379, `PS_HB` 1.28959 → 1.29567, `PS_O2` 7.92614 → 7.83409, `REP_Vmax` 16.2411 → 16.9616, `REP_cap` 138.998 → 146.305, `REP_wi` 1.98512 → 1.90775, `RET_f` 0.000656393 → 0.000656314, `ROSP_Vmax` 4.65122 → 4.66501, `ROSP_o2` 0.134265 → 0.134057, `WI_k` 0.00764635 → 0.00709834, `WI_nec` 5.32684e-05 → 4.82674e-05, `WI_ox` 0.97996 → 0.979966, `glyc_start` 289.941 → 291.972, `k_oxy` 35.179 → 36.2528

## Release notes for machine_perfusion-model 0.3.1

Made from pkdb_models cc14ab40b1 with pkpdsim 0.62.0.

App: <https://matthiaskoenig.github.io/machine_perfusion-model/machine_perfusion_app.html>

The changes since 0.3.0.

### Core libraries

sbmlsim 0.69.0 → 0.69.1:

- **sbmlsim-web 0.14.1 is vendored** ([#860](https://github.com/matthiaskoenig/sbmlsim/pull/860)), which fixes what the machine perfusion app of pkdb_models showed with 0.14.0:
- The web app of a model embeds sbmlsim-web 0.14.1, so run the factory again to update the committed apps and browser exports.

### Libraries

| Package | Previous | New |
| --- | --- | --- |
| `sbmlsim` | 0.69.0 | 0.69.1 |

<details>
<summary>All changed packages</summary>

| Package | Previous | New |
| --- | --- | --- |
| `sbmlsim` | 0.69.0 | 0.69.1 |

</details>

### Data

No changes.

### Analysis

#### Models

- `machine_perfusion_liver.xml`: changed, with the same species, reactions and parameter values
- `machine_perfusion_liver_core.xml`: changed, with the same species, reactions and parameter values
- `machine_perfusion_liver_flat.xml`: changed, with the same species, reactions and parameter values

#### Experiments

No changes.

#### Fits

No changes.

## Release notes for machine_perfusion-model 0.3.0

Made from pkdb_models 751b21ecec with pkpdsim 0.62.0.

App: <https://matthiaskoenig.github.io/machine_perfusion-model/machine_perfusion_app.html>

The changes since 0.2.0.

### Core libraries

pkpdsim 0.61.0 → 0.62.0:

- **The setup drawing follows the knobs** (`pkpdsim.perfusion.drawing`).
- **`SetupBindings`** (`pkpdsim.perfusion.setup`, `setup_figure(..., bindings=...)`, `read_setup_figure(..., bindings=...)`) names the knobs of a model which the drawing follows beside its own: the knob of the heme of an oxygen carrier in mM tints the perfusate of the reservoir red, from transparent at 0 to opaque at 10 mM, about the heme of whole blood (`CARRIER_SPAN`), and the choice knob of a protocol of medium changes shows the mark of fresh perfusate poured into the reservoir at its choices with changes.
- **Requires sbmlsim 0.69.0 and sbmlsim-core 0.67.0.**
- The browser runtimes of the cardiovascular and liver lobe examples and the interactive figures of the documentation are exported again from sbmlsim-core 0.67.0.

sbmlsim 0.68.0 → 0.69.0 (latest 5 of 21):

- **Explorer pages** ([#856](https://github.com/matthiaskoenig/sbmlsim/pull/856)).
- **Drawings which follow the knobs** (`sbmlsim.panel_drawing`, [#856](https://github.com/matthiaskoenig/sbmlsim/pull/856)).
- **The demo `examples/panels/explorer.py`**: the drawing of a perfusion with a rotating impeller, a tube coloured by the flow, a reservoir level, an outline coloured by the protocol and a mark shown for a protocol of changes, with scans of the flow and of the protocol of the medium changes.
- **sbmlsim-web 0.14.0 is vendored** ([#858](https://github.com/matthiaskoenig/sbmlsim/pull/858)), the renderer of the explorer pages.
- **The load of a model reads no document of libsbml** ([#857](https://github.com/matthiaskoenig/sbmlsim/pull/857)).

### Libraries

| Package | Previous | New |
| --- | --- | --- |
| `pkpdsim` | 0.61.0 | 0.62.0 |
| `sbmlsim` | 0.68.0 | 0.69.0 |
| `sbmlsim-core` | 0.66.1 | 0.67.0 |

<details>
<summary>All changed packages</summary>

| Package | Previous | New |
| --- | --- | --- |
| `pkpdsim` | 0.61.0 | 0.62.0 |
| `sbmlsim` | 0.68.0 | 0.69.0 |
| `sbmlsim-core` | 0.66.1 | 0.67.0 |

</details>

### Data

No changes.

### Analysis

#### Models

- `machine_perfusion_liver.xml`: changed, with the same species, reactions and parameter values
- `machine_perfusion_liver_core.xml`: changed, with the same species, reactions and parameter values
- `machine_perfusion_liver_flat.xml`: changed, with the same species, reactions and parameter values

#### Experiments

No changes.

#### Fits

No changes.

## Release notes for machine_perfusion-model 0.2.0

Made from pkdb_models 35533b1b9c with pkpdsim 0.61.0.

App: <https://matthiaskoenig.github.io/machine_perfusion-model/machine_perfusion_app.html>

The changes since 0.1.0.

### Core libraries

pkpdsim 0.58.0 → 0.61.0 (latest 5 of 9):

- **Requires sbmlutils 0.20.0.**
- **The coefficient of variation of a number of the database is written as `coefficientOfVariation`** (`pkpdsim.pbpk.data.sbml_uncertainty`, `libsbml.DISTRIB_UNCERTTYPE_COEFFICIENTOFVARIATION`), the spelling of the distrib specification, instead of `coeffientOfVariation`, the misspelling of libsbml before 5.22.0 ([sbmlteam/libsbml#492](https://github.com/sbmlteam/libsbml/issues/492)).
- **Icons on the knobs of the default app** (`pkpdsim.webapp.default_app`).
- **Icons on the knobs of the setup drawing of a perfusion** (`pkpdsim.perfusion.drawing.setup_knobs`): the flow per g names `pump`, the temperature `temperature`, the inflow pO2 `oxygen` and the weight of a liver or a kidney `liver` or `kidney`.
- **Requires sbmlsim 0.68.0 and python-libsbml 5.22.0.**

sbmlsim 0.66.2 → 0.68.0 (latest 5 of 31):

- **`Knob.icon`** ([#845](https://github.com/matthiaskoenig/sbmlsim/pull/845)).
- **sbmlsim-web 0.13.0 is vendored**, which draws the icons, with its third-party notices (the sources and licenses of the icons) embedded in the licenses of the web app.
- **The units of a model are a function of its SBML** ([#846](https://github.com/matthiaskoenig/sbmlsim/pull/846)).
- **A unit definition with a factor is named `<id>_<8 hex>`**, the hash of its expression, unless pint knows the id as the same unit.
- **The derived units do not depend on the unit ids read before** ([#849](https://github.com/matthiaskoenig/sbmlsim/pull/849)).

sbmlutils 0.19.1 → 0.20.0 (latest 5 of 9):

- `python-libsbml` is 5.22.0 or newer, formerly 5.21.2, and `pymetadata` 0.9.2 or newer, formerly 0.9.0.
- A model definition writes `fbc:strict` as the model of the document does: its `strict`, else `fbc:strict="false"` when the document declares fbc, so a model definition with fbc content validates without the error 2020209 and a round trip keeps its `strict`.
- The name of an `EquationPart`, a reactant, product or modifier of a reaction, is set whatever text it is, e.g. with a space, instead of being dropped with a warning ([sbmlteam/libsbml#490](https://github.com/sbmlteam/libsbml/issues/490)).
- The `sid` and `name` of a `ReplacedElement`, a `ReplacedBy` and a nested `SbaseRef` are written into an SBML L3V2 document and read back; in an L3V1 document they are reported as every other attribute of L3V2, with the advice to write L3V2.
- A `<comp:port>` names a key-value pair of fbc version 3 by its `comp:idRef` in an L3V1 document as well, since libsbml 5.22.0 reads the `fbc:id` of a pair back from it.

### Libraries

| Package | Previous | New |
| --- | --- | --- |
| `pkpdsim` | 0.58.0 | 0.61.0 |
| `python-libsbml` | 5.21.2 | 5.22.0 |
| `sbmlsim` | 0.66.2 | 0.68.0 |
| `sbmlsim-core` | 0.64.0 | 0.66.1 |
| `sbmlutils` | 0.19.1 | 0.20.0 |

<details>
<summary>All changed packages</summary>

| Package | Previous | New |
| --- | --- | --- |
| `pkpdsim` | 0.58.0 | 0.61.0 |
| `python-libsbml` | 5.21.2 | 5.22.0 |
| `sbmlsim` | 0.66.2 | 0.68.0 |
| `sbmlsim-core` | 0.64.0 | 0.66.1 |
| `sbmlutils` | 0.19.1 | 0.20.0 |

</details>

### Data

No changes.

### Analysis

#### Models

- `machine_perfusion_liver.xml`: changed, with the same species, reactions and parameter values
- `machine_perfusion_liver_core.xml`: changed, with the same species, reactions and parameter values
- `machine_perfusion_liver_flat.xml`: changed, with the same species, reactions and parameter values

#### Experiments

No changes.

#### Fits

No changes.

## Release notes for machine_perfusion-model 0.1.0

Made from pkdb_models 59f4845d6d with pkpdsim 0.58.0.

App: <https://matthiaskoenig.github.io/machine_perfusion-model/machine_perfusion_app.html>

First release.

### Core libraries

- pkpdsim 0.58.0
- sbmlsim 0.66.2
- sbmlutils 0.19.1

### Libraries

First release, the versions of the libraries are locked in `uv.lock`.

### Data

Studies: `raw/donors`.

### Analysis

#### Models

- `machine_perfusion_liver.xml`: 839 species, 1007 reactions, 552 parameters
- `machine_perfusion_liver_core.xml`: 39 species, 33 reactions, 125 parameters
- `machine_perfusion_liver_flat.xml`: 839 species, 1007 reactions, 572 parameters

#### Experiments

Experiments: `DonorGroups`, `FlowRate`, `OxygenUptake`.

#### Fits

- `NMP`: `NMP_20261201_114311__1a3cb`

