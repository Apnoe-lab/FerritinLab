#1. validate_sequence() — checks whether a protein sequence is valid.
#2. check_protein() — checks whether the amino acid counts add up to the protein length.


# ==========================================
# FerritinLab - Validation Tests
# ==========================================

# Import functions we want to test
from validation import validate_sequence, check_protein


# ==========================================
# Test 1: Valid protein sequence
# ==========================================

assert validate_sequence("MALSWM") == True

print("Test 1 passed: Valid sequence")


# ==========================================
# Test 2: Invalid protein sequence
# ==========================================

assert validate_sequence("MALS123") == False

print("Test 2 passed: Invalid sequence")


# ==========================================
# Test 3: Empty protein sequence
# ==========================================

assert validate_sequence("") == False

print("Test 3 passed: Empty sequence")


# ==========================================
# Test 4: Correct protein quality check
# ==========================================

results = {
    "length": 6,
    "A": 1,
    "R": 0,
    "N": 0,
    "D": 0,
    "C": 0,
    "E": 0,
    "Q": 0,
    "G": 0,
    "H": 0,
    "I": 0,
    "L": 1,
    "K": 0,
    "M": 2,
    "F": 0,
    "P": 0,
    "S": 1,
    "T": 0,
    "W": 1,
    "Y": 0,
    "V": 0
}

assert check_protein(results) == True

print("Test 4 passed: Correct quality check")


# ==========================================
# Test 5: Incorrect protein quality check
# ==========================================

results["M"] = 1

assert check_protein(results) == False

print("Test 5 passed: Incorrect quality check")


# ==========================================
# All tests completed
# ==========================================

print("All validation tests passed!")
