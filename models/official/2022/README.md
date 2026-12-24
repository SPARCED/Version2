# SPARCED 2022 (Nat. comm.)

## Model description

This is the SPARCED model as published in 2022.

:warning:
**This model uses a naming system for parameters and species prior to current naming convention.**
**More recent scripts / tools might require some adaptation before working properly.**

## Available formats

  - **Raw data:** In-house model specifications are located in the _data_ subfolder.
    Original 2022 data files are available in the _legacy_ subfolder.
  - **SBML:** single and dual (deterministic / stochastic) SBML files are located in the folder root. Those SBML files were generated based on the _data_ subfolder using our _format\_converter_.

## Benchmarks

Adapted benchmarks with corrected parameters and species names are provided in the _benchmarks_ subfolder.
Those are divided in "single" (deterministic) and "dual" (stochastic) SBML types to help model evaluation.

## Backwards compatibility

The original files from the 2022 publication can be found in the _legacy_ subfolder.

Backwards compatibility scripts are available in the _bw\_compatibility_ subfolder.
Those scripts were used to build the files located in the _data_ subfolder.

