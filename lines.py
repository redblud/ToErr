import sys

def main():
    if len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")
    elif len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    
    filenamee = sys.argv[1]

    if not filenamee.endswith(".py"):
        sys.exit("Not a Python file")

    content = get_file_lines(sys.argv[1])

    count = 0

    for lines in content:
        line = lines.strip()
        if line and not line.startswith("#"):
            count += 1
    print(count)


def get_file_lines(filename):
    try:
        with open(filename, "r") as file:
            return file.readlines()
    except FileNotFoundError:
        sys.exit("File does not exist")

if __name__ == "__main__":
    main()