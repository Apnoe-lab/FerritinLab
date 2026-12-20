
# ==========================================
# FerritinLab - Validation Module
# ==========================================

# Import the amino acid list from constants.py
from constants import amino_acids


# ==========================================
# 1. Define the sequence validation function
# ==========================================

def validate_sequence(sequence):

    # First, check whether the sequence is empty
    if len(sequence) == 0:
        return False

    # Check every character in the protein sequence
    for amino_acid in sequence:

        # If a character is not in our 20 standard amino acids
        if amino_acid not in amino_acids:

            # Immediately stop the function and return False
            return False

    # If the loop finishes without finding an invalid character
    # return True
    return True


# ==========================================
# 2. Define the quality check function
# ==========================================
#checks whether the amino acid counts add up to the protein length.

def check_protein(results):

    total_count = 0

    # Add together the counts of all 20 standard amino acids
    for amino_acid in amino_acids:

        total_count += results[amino_acid]

    # Check whether the total count equals the sequence length
    if total_count == results["length"]:

        return True

    else:

        return False
