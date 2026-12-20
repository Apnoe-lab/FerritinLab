
# ==========================================
# FerritinLab - FASTA Reader Module
# ==========================================

def read_fasta(filename):

    # Create an empty dictionary to store protein sequences
    protein_sequences = {}

    current_protein = ""

    header_found = False

    # Use try to protect the file-reading operation
    try:
         with open(filename, "r") as file:

            for line in file:

                line = line.strip()

                # Ignore completely blank lines
                if line == "":
                    continue

                if line.startswith(">"):

                    current_protein = line[1:]

                    header_found = True

                    # Check whether the FASTA header has a protein name
                    if current_protein == "":
                        print("Error: Empty FASTA header")

                    else:
                        protein_sequences[current_protein] = ""

                else:

                    # If we haven't encountered a header yet, report an error
                    if not header_found:
                        print("Error: Sequence found before FASTA header")

                    # Check whether a header exists but its name is empty
                    elif current_protein == "":
                        print("Error: Sequence belongs to an empty FASTA header")

                    else:
                        protein_sequences[current_protein] += line.upper()

    # Handle the situation where the FASTA file does not exist
    except FileNotFoundError:

        print(f"Error: {filename} was not found.")
        print("Please check that the input file exists.")

        # We return None if the file doesn't exist
        return None

    # This block executes only if no exception occurred
    else:

        print("FASTA file loaded successfully.")

        return protein_sequences

    # This block executes whether loading succeeds or fails
    finally:

        print("FASTA file loading attempt finished.")

    # Also, with open() still automatically closes the file.
