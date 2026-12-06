import os
import requests
from collections import defaultdict
import re

def save_text_locally(filename, text):
    with open(filename, "w", encoding="utf-8") as file:
        file.write(text)

def load_text_locally(filename):
    with open(filename, "r", encoding="utf-8") as file:
        return file.read()

def calculate_word_probabilities(text):
    """Calculate the three most probable words that follow each word."""
    # Tokenize the text into words
    words = re.findall(r'\b\w+\b', text.lower())  # Convert to lowercase and split into words
    word_counts = defaultdict(lambda: defaultdict(int))

    # Count word transitions
    for i in range(len(words) - 1):
        current_word = words[i]
        next_word = words[i + 1]
        word_counts[current_word][next_word] += 1

    # Calculate top 3 probabilities
    word_probabilities = {}
    for current_word, next_words in word_counts.items():
        sorted_next_words = sorted(next_words.items(), key=lambda x: x[1], reverse=True)
        top_three = sorted_next_words[:3]
        word_probabilities[current_word] = {
            next_word: count / sum(next_words.values()) for next_word, count in top_three
        }
    
    return word_probabilities

def save_probabilities_to_file(probabilities, filename):
    """Save word probabilities to a file."""
    with open(filename, "w", encoding="utf-8") as file:
        for word, next_word_probs in probabilities.items():
            file.write(f"{word}:\n")
            for next_word, prob in next_word_probs.items():
                file.write(f"  {next_word}: {prob:.4f}\n")

def load_probabilities_from_file(filename):
    """Load word probabilities from a file."""
    probabilities = {}
    with open(filename, "r", encoding="utf-8") as file:
        lines = file.readlines()
        current_word = None
        for line in lines:
            if not line.startswith("  "):  # A new word
                current_word = line.strip(":\n")
                probabilities[current_word] = {}
            else:  # A next word and probability
                next_word, prob = line.strip().split(": ")
                probabilities[current_word][next_word] = float(prob)
    return probabilities

def main():
    # Local files
    local_filename = "pride_and_prejudice.txt"
    probabilities_filename = "word_probabilities.txt"

    # Check if the probabilities file exists
    if not os.path.exists(probabilities_filename):
        # If probabilities file doesn't exist, calculate it
        if not os.path.exists(local_filename):
            print("Downloading text for the first time...")
            gutenberg_url = "https://www.gutenberg.org/files/1342/1342-0.txt"
            response = requests.get(gutenberg_url)
            if response.status_code == 200:
                print("Download successful! Saving text locally...")
                save_text_locally(local_filename, response.text)
            else:
                print("Failed to download the text.")
                return
        
        # Load the text and calculate probabilities
        print("Loading text from local file...")
        text = load_text_locally(local_filename)
        print("Calculating word probabilities...")
        word_probabilities = calculate_word_probabilities(text)
        print(f"Saving word probabilities to {probabilities_filename}...")
        save_probabilities_to_file(word_probabilities, probabilities_filename)
    else:
        # Load probabilities from the file
        print(f"Loading word probabilities from {probabilities_filename}...")
        word_probabilities = load_probabilities_from_file(probabilities_filename)

    # Interactive search
    print("Word prediction ready | Type a word to see the top 3 next words.")
    while True:
        try:
            word = input("\nGen fill word: ").strip().lower()
            if word == "exit":
                print("\n\n\nExiting\n\n")
                break
            if word in word_probabilities:
                print(f"\nTop 3 predictions for '{word}':")
                for next_word, prob in word_probabilities[word].items():
                    print(f"  {next_word}: {prob:.4f}")
            else:
                print(f"\nNo predictions found for '{word}'.")
        except KeyboardInterrupt:
            print("\nExiting\n\n")
            break

if __name__ == "__main__":
    main()
