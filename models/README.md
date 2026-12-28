# Models

Models consist of:

  - a single and/or a set of dual SBML files
  - raw input _data_ files (see bellow for a description of our in-house file format) used to generate the SBML files
  - if prior to 2025 included, a set of _legacy_ files and the backwards compatibility scripts used to generate the input _data_

## Available models

### Cell models

| Model name | Version | Year | Publication | Status |
| :--------: | :-----: | :--: | :---------: | :----: |
| SPARCED | | 2022 | _Nat. comm._ | Available |
| SPARCED | | 2023 | _Bioinformatics Advances_ | Ongoing |
| SPARCED | | 2025 | _PLOS Comput. Biol._ | Available |
| SPARCED | 1.4.2 | 2026 | Not published | Available (deprecated) |
| SPARCED | 1.4.3 | 2026 | Not published | Available (most recent version) |
| SPARCED | | 2027 | Not published | Ongoing |

### Drugs

| Drug name | Status |
| :---: | :---: |
| alpelisib | pending revalidation |
| lapatinib | pending revalidation |
| neratinib | pending revalidation |
| palbociclib | pending revalidation |
| trametinib | pending revalidation |

### Sandbox

Models in the _workspace_ folder are automatically ignored by Git.

## In-house file format structure

### Compartments

| compartment | volume | annotation | fieldId |
| :---------: | :----: | :--------: | :-----: |
| name: str | L: float | GO: str | str |

### Parameters

| reactionId | parameterId | parameterScale | lowerBound | upperBound | nominalValue | estimate |
| :--------: | :---------: | :------------: | :--------: | :--------: | :----------: | :------: |
| str | reaction\_nb | lin | Three identical values | | |  0 |

### Ratelaws

| reactionId | compartment | equation | formula |
| :--------: | :---------: | :------: | :-----: |
| str | str | SBMLUtils compatible str + [modifier] | str |

### Species

| speciesId | compartment | type | initialConcentration | solver | annotation |
| :-------: | :---------: | :--: | :------------------: | :----: | :--------: |
| name: str | str | str | nM: float | Deterministic or Stochastic | comma-separated str |
