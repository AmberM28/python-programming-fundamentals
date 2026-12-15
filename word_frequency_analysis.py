"""
Word Frequency Analysis
Normalize text, count words, and export a sorted frequency table.
"""
import string
from pathlib import Path

# Adds a word to the dictionary or updates its count
def add_word(word, word_dict):
    if word in word_dict:
        word_dict[word] += 1
    else:
        word_dict[word] = 1

# Processes a line by removing punctuation
def process_line(line, word_dict):
    # Remove punctuation and make lowercase
    line = line.translate(str.maketrans('', '', string.punctuation))
    line = line.lower()
    words = line.strip().split()

    for word in words:
        add_word(word, word_dict)

# Prints the word frequencies in a formatted table to a file, sorted by frequency
def pretty_print_to_file(word_dict, filename="word_counts.txt"):
    with open(filename, "w", encoding="utf-8") as outfile:
        outfile.write(f"{'Word':<15}{'Count':>5}\n") #header
        outfile.write("-" * 20 + "\n") #underline header with dashes
        sorted_words = sorted(word_dict.items(), key=lambda item: item[1], reverse=True) #sort second item in tuple in desc order
        for word, count in sorted_words: #running through tuples
            outfile.write(f"{word:<15}{count:>5}\n") #printing each word counts under headings

def main():
    word_dict = {} #initialize dictionary
    input_file = input("Enter the input text file path: ").strip()

    while True:
        output_file = input("Enter a name for output file: ").strip() # Prompt for output file name striping
    # Add .txt extension if it's not provided
        if not output_file.lower().endswith(".txt"): # adding txt extension to file name
            output_file += ".txt"

        if Path(output_file).resolve() == Path(input_file).resolve():  # Check if output filename is the same as input filename
            print("Error: Output file name cannot be the same as the input file name.")
        else:
            break # valid input file name

    try:
        with open(input_file, "r", encoding="utf-8") as file: #opening text file
            for line in file:
                process_line(line, word_dict) #calling process line function
        pretty_print_to_file(word_dict, output_file) #use output file name
        print(f"Word counts written to '{output_file}'.")
    except FileNotFoundError: #exception error
        print(f"The file '{input_file}' was not found.")

if __name__ == "__main__":
    main()