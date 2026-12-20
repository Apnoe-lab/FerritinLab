# FerritinLab

**A Python-based protein sequence analysis pipeline.**

## Overview

FerritinLab is a Python project designed to analyse protein sequences from FASTA files.

The project focuses on protein sequence analysis, sequence validation, quality checks and exporting results into CSV format.

It was initially developed as an educational project to build practical Python programming skills and explore computational biology.

## Features

- Read protein sequences from FASTA files.
- Convert lowercase sequences to uppercase.
- Validate sequences against the 20 standard amino acids.
- Calculate protein sequence length.
- Calculate amino acid counts.
- Calculate amino acid percentages.
- Identify the most frequent amino acid(s), including ties.
- Perform basic protein quality checks.
- Export analysis results to CSV.
- Run automated tests for core functions.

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
├── README.md
└── .gitignore
```

The `ferritinlab_results.csv` file is generated automatically when the pipeline runs.

## Requirements

- Python 3
- No external Python packages required.

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/Apnoe-lab/FerritinLab.git
```

### 2. Enter the project folder

```bash
cd FerritinLab
```

### 3. Run the pipeline

```bash
python main.py
```

FerritinLab uses the included `proteins.fasta` file as its default input.

After successful execution, the analysis results are exported to:

`ferritinlab_results.csv`

### Using your own FASTA file

You can replace the contents of `proteins.fasta` with your own protein sequences.

Make sure to preserve the FASTA format and keep the filename `proteins.fasta`.

## Input Format

FerritinLab accepts protein sequences in FASTA format.

Example:

```text
>Protein_A
MALSWM
>Protein_B
AGKLVG
```

Each protein record starts with a header beginning with `>` followed by its amino acid sequence.

The repository includes sample sequences for testing and demonstration purposes.

## Running Tests

FerritinLab includes basic automated tests for its main modules.

Run the test files individually:

```bash
python test_analysis.py
python test_validation.py
python test_fasta_reader.py
```

These tests check sequence analysis, validation, quality checks and FASTA file reading.

## Current Limitations

- Only the 20 standard amino acids are currently accepted.
- Non-standard amino acid symbols are rejected.
- The project currently performs basic sequence composition analysis.
- It does not perform protein structure prediction or functional annotation.
- Advanced physicochemical protein properties are not yet implemented.

## Future Development

Planned improvements include:

- More comprehensive FASTA error handling.
- Support for additional amino acid symbols.
- Integration with Biopython for advanced protein sequence analysis.
- Calculation of molecular weight and theoretical isoelectric point (pI).
- Excel export and data visualisation.
- Comparative protein sequence analysis.
- Integration with bioinformatics tools and databases.

## Project Status

**FerritinLab v0.1 — Initial working prototype.**

This project is under active development. Future versions will expand its analytical capabilities and improve its usability for computational biology applications.