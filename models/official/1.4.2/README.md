# SPARCED 1.4.2 (2026 - deprecated)

## Model

### Description

This is an intermediary version of the SPARCED model, that was ongoing in 2026.

:warning:
**This is the first "clean" version of SPARCED to use the current naming convention for parameters and species.
Thus, a few names might have changed when using more recent scripts / tools.**

### Available formats

  - **Raw data:** in-house model specifications are located in the _data_ subfolder.
    Original 2026 data files are available in the _legacy_ subfolder.
  - **SBML:** single and dual (deterministic / stochastic) SBML files are located in the folder root. Those SBML files were generated based on the _data_ subfolder using our _format\_converter_.

## Backwards compatibility

### Original files

The original files from the 2026 can be found in the _legacy_ subfolder.

Backwards compatibility scripts are available in the _bw\_compatibility_ subfolder.
Following the instructions in that subfolder produces up-to-date in-house data files.
This is how files located in the _data_ subfolder were generated.

