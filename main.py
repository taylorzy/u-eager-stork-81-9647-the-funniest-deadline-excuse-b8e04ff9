import sys
from pathlib import Path

def write_entry(destination, text):
    path = Path(destination)
    path.parent.mkdir(parents=True, exist_ok=True)
    bytes_data = text.encode('utf-8')
    path.write_bytes(bytes_data)

def main():
    if len(sys.argv) > 1:
        destination = sys.argv[1]
    else:
        destination = "/output/entry.txt"
    
    # Assume text is passed as second argument or use default
    if len(sys.argv) > 2:
        text = sys.argv[2]
    else:
        text = "I missed the cutoff at the post office. I let a bride with one envelope go first. It was the sample."
    
    write_entry(destination, text)

if __name__ == "__main__":
    main()