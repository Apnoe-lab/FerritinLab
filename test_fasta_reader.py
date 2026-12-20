# We want to make sure our FASTA reader correctly handles:
# 1. A normal FASTA file.
# 2. Lowercase sequences.
# 3. A missing file.


# ==========================================
# FerritinLab - FASTA Reader Tests
# ==========================================

from pathlib import Path
from fasta_reader import read_fasta


# ==========================================
# Test 1: Read a normal FASTA file
# ==========================================

project_folder = Path(__file__).parent

test_file = project_folder / "test_proteins.fasta"

with open(test_file, "w") as file:
    file.write(">Protein_A\nMALSWM\n>Protein_B\nAGKLVG\n")

results = read_fasta(test_file)

assert results == {
    "Protein_A": "MALSWM",
    "Protein_B": "AGKLVG"
}

print("Test 1 passed: Normal FASTA file")


# ==========================================
# Test 2: Convert lowercase to uppercase
# ==========================================

with open(test_file, "w") as file:
    file.write(">Protein_A\nmalswm\n")

results = read_fasta(test_file)

assert results["Protein_A"] == "MALSWM"

print("Test 2 passed: Lowercase sequence")


# ==========================================
# Test 3: Missing FASTA file
# ==========================================

missing_file = project_folder / "this_file_does_not_exist.fasta"

results = read_fasta(missing_file)

assert results is None

print("Test 3 passed: Missing FASTA file")


# ==========================================
# All tests completed
# ==========================================
#This deletes the temporary test_proteins.fasta file that our test created.
test_file.unlink()

print("All FASTA reader tests passed!")
