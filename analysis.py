
# ==========================================
# FerritinLab - Protein Analysis Module
# ==========================================

# Import the amino acid list from constants.py
from constants import amino_acids


# ==========================================
# 1. Analyse a protein sequence
# ==========================================

def analyse_protein(protein_name, sequence):

    results = {}

    results["protein_name"] = protein_name

    results["length"] = len(sequence) 

    # Empty sequences are already rejected by validate_sequence()
    # before this function is called.

    for amino_acid in amino_acids:

        count = sequence.count(amino_acid)

        results[amino_acid] = count

        percentage = (count / results["length"]) * 100

        results[amino_acid + "_percentage"] = round(percentage, 2)

    return results


# ==========================================
# 2. Find the most frequent amino acid(s)
# ==========================================

def find_most_frequent(results):

    # Start with an initial highest count of zero
    highest_count = 0

    # Use an empty list because there may be more than one
    # amino acid with the highest count
    most_frequent = []

    # Loop through the amino acids in the results dictionary
    for amino_acid in results:

        # Only consider the 20 amino acid codes
        if amino_acid in amino_acids:

            # Compare the current count with the highest count
            if results[amino_acid] > highest_count:

                # Update the highest count
                highest_count = results[amino_acid]

                # Replace the old list with a new list
                most_frequent = [amino_acid]

            # If the current count equals the highest count,
            # this amino acid shares the first position.
            elif results[amino_acid] == highest_count:

                # Add this amino acid to the list of leaders
                most_frequent.append(amino_acid)

    # Return both values together
    return most_frequent, highest_count
