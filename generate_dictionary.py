import json
import sys

def extract_unique_words(json_file_path, output_file_path):
    """
    Extract all unique words from 'generic' arrays in the JSON file
    and save them alphabetically to a new JSON file.
    """
    try:
        # Read the input JSON file
        with open(json_file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        # Set to store unique words (case-insensitive)
        unique_words = set()
        
        # Iterate through all questions and answers
        for question_obj in data:
            if 'answers' in question_obj:
                for answer in question_obj['answers']:
                    if 'generic' in answer:
                        for word in answer['generic']:
                            # Convert to lowercase and add to set
                            unique_words.add(word.lower())
        
        # Sort the words alphabetically
        sorted_words = sorted(list(unique_words))
        
        # Write to output file
        with open(output_file_path, 'w', encoding='utf-8') as f:
            json.dump(sorted_words, f, indent=2, ensure_ascii=False)
        
        print(f"Successfully extracted {len(sorted_words)} unique words")
        print(f"Dictionary saved to: {output_file_path}")
        
        return sorted_words
        
    except FileNotFoundError:
        print(f"Error: File '{json_file_path}' not found")
        sys.exit(1)
    except json.JSONDecodeError:
        print(f"Error: Invalid JSON in file '{json_file_path}'")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    # Input and output file paths
    input_file = "family_feud_data.json"
    output_file = "family_feud_dictionary.json"
    
    # Generate dictionary
    extract_unique_words(input_file, output_file)
