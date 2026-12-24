# SPARCED 2022 (Nat. comm.)

## Model

### Description

This is the SPARCED model as published in 2022.

:warning:
**This model uses a naming system for parameters and species prior to current naming convention.**
**More recent scripts / tools might require some adaptation before working properly.**

### Available formats

  - **Raw data:** in-house model specifications are located in the _data_ subfolder.
    Original 2022 data files are available in the _legacy_ subfolder.
  - **SBML:** single and dual (deterministic / stochastic) SBML files are located in the folder root. Those SBML files were generated based on the _data_ subfolder using our _format\_converter_.

## Backwards compatibility

### Original files

The original files from the 2022 publication can be found in the _legacy_ subfolder.

Backwards compatibility scripts are available in the _bw\_compatibility_ subfolder.
Following the instructions in that subfolder produces up-to-date in-house data files.
This is how files located in the _data_ subfolder were generated.

### Benchmarks

Adapted benchmarks with corrected parameters and species names are provided in the _benchmarks_ subfolder.
Those are divided into "single" (deterministic) and "dual" (stochastic) SBML types to help model evaluation.
