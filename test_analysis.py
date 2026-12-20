
# ==========================================
# FerritinLab - Analysis Tests
# ==========================================

# Import the function we want to test
from analysis import analyse_protein


# ==========================================
# Test 1: Check protein length
# ==========================================

results = analyse_protein("TestProtein", "MALSWM")

assert results["length"] == 6

print("Test 1 passed: Protein length")


# ==========================================
# Test 2: Check amino acid count
# ==========================================

assert results["M"] == 2

print("Test 2 passed: Amino acid count")


# ==========================================
# Test 3: Check amino acid percentage
# ==========================================

assert results["M_percentage"] == 33.33

print("Test 3 passed: Amino acid percentage")


# ==========================================
# All tests completed
# ==========================================

print("All analysis tests passed!")
