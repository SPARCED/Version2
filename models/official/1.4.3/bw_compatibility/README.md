# Backwards compatibility scripts

The goal of those scripts is to update legacy files to current file format.

## Compartments

Copy the legacy file and rename it.

## Parameters

Copy the legacy file and rename it.

## Ratelaws

Replace all semi-colons ";" by reaction arrows "=>" in the legacy ratelaws file.

Next, run the ```modifierSpecieReference.py``` script on the legacy file.

## Species

Remove lines 2522, 2523, 2526 and 2527 from the legacy annotation file.
These lines specify a specie's name and a specie's type, but no annotation.

Next, run the ```species_annotations.py``` script on the legacy annotation and species files to merge them.

