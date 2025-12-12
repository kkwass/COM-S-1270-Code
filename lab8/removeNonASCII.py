# Karlee Wasson   11-4-25
# COM S 1270 1
# Cleans the testFile. https://docs.python.org/3/library/functions.html#ord , https://www.asciitable.com/


def read_file(filename):
    with open(filename, 'r', encoding='utf-8') as file:
        contents = file.read()
    return contents

def removeNonASCII(text):
    clean = ""
    for char in text:
        if ord(char) < 128: 
            clean += char
    return clean

def write_clean_file(original_filename, cleaned_text):
    if original_filename.endswith('.txt'):
        base_name = original_filename[:-4]
    else:
        base_name = original_filename

    new_filename = f"{base_name}_clean.txt"

    with open(new_filename, 'w', encoding='utf-8') as file:
        file.write(cleaned_text)

    print(f"Clean file created: {new_filename}")

def main():
    filename = input("testFile: ")
    file_contents = read_file(filename)
    cleaned_contents = removeNonASCII(file_contents)
    write_clean_file(filename, cleaned_contents)

if __name__ == "__main__":
    main()