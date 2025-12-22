import sys
from stats import get_num_words, character_count, sort_letters, book_report

def main():
    
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    else:
        book_report(sys.argv[1])
  
    
    
    
main()

