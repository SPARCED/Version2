# Backwards compatibility scripts

The goal of those scripts is to update legacy files to current file format.

## Compartments

This step can be done manually, as the file is relatively small in size.
Copy the legacy file, replace the ```GOterms``` column name by ```annotations``` and add a ```fieldId``` column.

## Parameters

Run the ```parameters.py``` script from this folder to generate a clean _paramters.tsv_ file.

## Ratelaws

Run the ```ratelaws.py``` script from this folder to generate an intermediary _ratelaws.tsv_ file.
You need to have a clean ```parameters.py``` first (see above).
The resulting file doesn't take into account modifiers.

To obtain a clean and complete _ratelaws.tsv_ file, run the ```modifierSpecieReference.py``` script on your intermediary _ratelaws.tsv_ file.

## Species

Run the ```species.py``` script from this folder to generate a clean _species.tsv_ file.

