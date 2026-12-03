[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24763323.svg)](https://doi.org/10.5281/zenodo.24763323)
[![Release](https://img.shields.io/github/v/release/matthiaskoenig/machine_perfusion-model)](https://github.com/matthiaskoenig/machine_perfusion-model/releases)
[![Documentation](https://github.com/matthiaskoenig/machine_perfusion-model/actions/workflows/docs.yml/badge.svg)](https://matthiaskoenig.github.io/machine_perfusion-model/)
[![CI](https://github.com/matthiaskoenig/machine_perfusion-model/actions/workflows/ci.yml/badge.svg)](https://github.com/matthiaskoenig/machine_perfusion-model/actions/workflows/ci.yml)
[![Docker](https://img.shields.io/docker/v/matthiaskoenig/machine_perfusion?sort=semver&label=docker)](https://hub.docker.com/r/matthiaskoenig/machine_perfusion)
[![Python](https://img.shields.io/badge/python-3.14%20%7C%203.15-blue)](https://www.python.org)
[![Code license: MIT](https://img.shields.io/badge/code%20license-MIT-blue)](https://opensource.org/license/MIT)
[![Model license: CC BY-SA 4.0](https://img.shields.io/badge/model%20license-CC%20BY--SA%204.0-lightgrey)](https://creativecommons.org/licenses/by-sa/4.0/)
[![Data license: CC BY 4.0](https://img.shields.io/badge/data%20license-CC%20BY%204.0-lightgrey)](https://creativecommons.org/licenses/by/4.0/)

# Rat liver in normothermic machine perfusion: a zonated model of function and injury

This repository provides the model of the rat liver in normothermic machine perfusion, a zonated liver of function and injury in the perfusion circuit of the NMP flow study.

Open the app of the model in your browser, every simulation runs there: <https://matthiaskoenig.github.io/machine_perfusion-model/machine_perfusion_app.html> (one file, also [`models/machine_perfusion_app.html`](models/machine_perfusion_app.html))

Documentation: <https://matthiaskoenig.github.io/machine_perfusion-model/>

## Model

![machine_perfusion_liver_anatomy](models/machine_perfusion_liver_anatomy.svg)

![machine_perfusion_liver](models/machine_perfusion_liver.svg)

![machine_perfusion_liver_overview](models/machine_perfusion_liver_overview.svg)

![machine_perfusion_liver_setup](models/machine_perfusion_liver_setup.svg)

## Quick start

```bash
git clone https://github.com/matthiaskoenig/machine_perfusion-model.git && cd machine_perfusion-model
uv sync
uv run python -m sbmlsim.run simulate specs/simulate.json --out results/simulate
```

All analyses of the release in one workflow of [simrun](https://github.com/matthiaskoenig/simrun) on this machine (Linux), see [Running the model](https://matthiaskoenig.github.io/machine_perfusion-model/running.html#simrun):

```bash
uv run --group simrun simrun submit specs/analysis.yaml --source model=. --local
```

## How to cite

> König, M. (2026). *Rat liver in normothermic machine perfusion: a zonated model of function and injury*. Zenodo. https://doi.org/10.5281/zenodo.24763323

## License

* Source Code: [MIT](https://opensource.org/license/MIT)
* Documentation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
* Models: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
* Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

&copy; 2026 Matthias König
