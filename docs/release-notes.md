# Release notes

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

