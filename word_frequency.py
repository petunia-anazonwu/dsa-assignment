import re

def clean_and_split_text(text):
    """Cleans punctuation out of text and breaks it into lowercase words."""
    lowercase_text = text.lower()
    cleaned_text = re.sub(r'[^a-z0-9\s]', ' ', lowercase_text)
    return cleaned_text.split()

def find_most_frequent_word(text_paragraph):
    """Counts words using a dictionary and finds the highest frequency."""
    words_list = clean_and_split_text(text_paragraph)
    if not words_list:
        return None, 0
        
    # Part a: Counting with a dictionary hash table
    word_counts = {}
    for word in words_list:
        if word in word_counts:
            word_counts[word] += 1
        else:
            word_counts[word] = 1
            
    # Part b: Linear scan for max value
    most_frequent = None
    max_count = 0
    for word, count in word_counts.items():
        if count > max_count:
            max_count = count
            most_frequent = word
            
    return most_frequent, max_count

if __name__ == "__main__":
    sample_paragraph = """
    Data structures are essential components in computer science. An efficient algorithm 
    paired with an optimized data structure can solve complex computational tasks rapidly. 
    When studying data structures, understanding how data interacts with an algorithm is critical.
    """
    print("=========================================")
    print("RUNNING WORD FREQUENCY ANALYSIS TOOL")
    print("=========================================")
    word, frequency = find_most_frequent_word(sample_paragraph)
    print(f"Analysis Paragraph:\n{sample_paragraph.strip()}\n")
    print(f"Result -> The most frequent word is: '{word}'")
    print(f"Result -> It appears a total of: {frequency} times")
