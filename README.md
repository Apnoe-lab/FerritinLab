# FerritinLab

**A beginner Python project for protein sequence analysis.**

## Overview

FerritinLab is a Python-based project developed to analyse protein sequences from FASTA files.

The project focuses on basic protein sequence analysis, sequence validation, quality checks and exporting results into CSV format.

It is an educational project developed as part of my learning journey in Python and computational biology.

## Features

- Read protein sequences from FASTA files.
- Convert lowercase sequences to uppercase.
- Validate sequences against the 20 standard amino acids.
- Calculate protein sequence length.
- Calculate amino acid counts.
- Calculate amino acid percentages.
- Identify the most frequent amino acid(s).
- Perform basic protein quality checks.
- Export analysis results to CSV.
- Run basic automated tests.

## Project Structure

```text
FerritinLab/
│
├── main.py
├── constants.py
├── analysis.py
├── validation.py
├── fasta_reader.py
│
├── test_analysis.py
├── test_validation.py
├── test_fasta_reader.py
│
├── proteins.fasta
└── ferritinlab_results.csv
```

## Requirements

- Python 3
- No external Python packages required.

## How to Run

1. Clone or download the repository.
2. Place your FASTA input file inside the FerritinLab project folder.
3. Make sure the input file is named `proteins.fasta`.
4. Run the main pipeline:

```bash
python main.py
```

5. The analysis results will be exported to `ferritinlab_results.csv`.

## Running Tests

Run the test files individually:

```bash
python test_analysis.py
python test_validation.py
python test_fasta_reader.py
```

## Input Format

FerritinLab accepts protein sequences in FASTA format.

Example:

```text
>Protein_A
MALSWM
>Protein_B
AGKLVG
```

## Current Limitations

- Only the 20 standard amino acids are accepted.
- Non-standard amino acid symbols are currently rejected.
- The project currently performs basic sequence composition analysis.
- It does not perform protein structure prediction or functional annotation.

## Future Development

Possible future improvements include:

- More comprehensive FASTA error handling.
- Support for additional amino acid symbols.
- Improved automated testing.
- More detailed sequence analysis.
- Integration with bioinformatics tools and databases.

## Project Status

FerritinLab v0.1 — Initial educational prototype.