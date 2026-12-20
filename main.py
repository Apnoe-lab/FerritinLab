
# ==========================================
# FerritinLab v0.1 - Main Pipeline
# ==========================================

# Import Path to manage file and folder locations
from pathlib import Path

# Import the FASTA reader
from fasta_reader import read_fasta

# Import protein analysis functions
from analysis import analyse_protein, find_most_frequent

# Import validation functions
from validation import validate_sequence, check_protein

# Import CSV module
import csv


# ==========================================
# 1. Define the project folder
# ==========================================

# Find the folder containing this main.py file
project_folder = Path(__file__).parent


# ==========================================
# 2. Load protein sequences
# ==========================================

# Construct the path to the FASTA file
fasta_path = project_folder / "proteins.fasta"

# Read the FASTA file
protein_sequences = read_fasta(fasta_path)


# ==========================================
# 3. Create an empty dictionary
#    to store all analysis results
# ==========================================

all_results = {}


# ==========================================
# 4. Validate, analyse and check every protein
# ==========================================

# Only start analysis if the FASTA file was loaded successfully
if protein_sequences is not None:

    for protein_name in protein_sequences:

        # Retrieve the sequence belonging to the current protein
        sequence = protein_sequences[protein_name]

        # FIRST: Validate the sequence before analysing it
        if validate_sequence(sequence):

            # SECOND: Analyse the valid protein sequence
            results = analyse_protein(protein_name, sequence)

            # THIRD: Perform the quality check
            if check_protein(results):

                print(protein_name, "- Quality check passed")

            else:

                print(protein_name, "- Quality check failed")

            # FOURTH: Find the most frequent amino acid(s)
            most_frequent, highest_count = find_most_frequent(results)

            # Convert the list into a string before storing it.
            # Example: ["A", "M"] becomes "A, M"
            results["most_frequent_amino_acid"] = ", ".join(most_frequent)

            # Store the highest count
            results["most_frequent_count"] = highest_count

            # Display the new information
            print("Most frequent amino acid:", ", ".join(most_frequent))
            print("Count:", highest_count)

            # Store the analysis results in all_results
            all_results[protein_name] = results

        else:

            # Distinguish between an empty and invalid sequence
            if sequence == "":
                print(protein_name, "- Empty sequence detected")

            else:
                # If the sequence contains an invalid character,
                # skip its analysis
                print(protein_name, "- Invalid sequence. Analysis skipped.")

else:

    # Explain why the analysis was skipped
    print("Protein analysis skipped because the FASTA file could not be loaded.")


# ==========================================
# 5. Display the final results
# ==========================================

print(all_results)


# ==========================================
# 6. Export results to CSV
# ==========================================

# Construct the path for the output CSV file
csv_path = project_folder / "ferritinlab_results.csv"

# Export results only if at least one protein passed validation
if all_results:

    with open(csv_path, "w", newline="") as file:

        writer = csv.writer(file)

        # Use the first protein's dictionary keys as CSV headers
        first_protein = next(iter(all_results.values()))

        headers = list(first_protein.keys())

        writer.writerow(headers)

        # Write the results of every protein into the CSV file
        for protein_name in all_results:

            results = all_results[protein_name]

            writer.writerow(results.values())

    print("CSV export completed!")

else:

    print("No analysis results available.")
