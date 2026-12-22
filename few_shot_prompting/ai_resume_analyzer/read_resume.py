
import pymupdf
import tiktoken
import re
import os

# Load tokenizer
encoding = tiktoken.get_encoding("cl100k_base")


# Function to clean text
def clean_text(text):

    lines = text.split("\n")

    cleaned_lines = []

    for line in lines:

        line = line.strip()
        
        # Remove browser header and footer
        if "file:///" in line or "of 1" in line:
            continue

        if re.match(r"\d{1,2}/\d{1,2}/\d{2}", line):
            continue

        # Remove empty lines
        if line == "":
            continue

        # Remove page numbers
        if line.isdigit():
            continue

        cleaned_lines.append(line)

    text = " ".join(cleaned_lines)

    # Remove extra spaces
    text = re.sub(r"\s+", " ", text)

    return text.strip()

# Function to read resume
def read_resume(path):

    text = ""

    # Read PDF file
    if path.endswith(".pdf"):

        try:
            document = pymupdf.open(path)

            for page in document:
                text = text + page.get_text()

            document.close()

        except Exception:
            return "Error - unable to read PDF"
        
    # Read TXT file
    elif path.endswith(".txt"):

        with open(path, "r", encoding="utf-8") as file:
            text = file.read()

    else:
        return "Error - unsupported file format"

    # Clean the text
    text = clean_text(text)

    # Check empty file
    if text == "":
        return "Error - no text found (scanned file)"

    return text
# Resume folder path
folder_path = "resumes"

# Read all resume files
for filename in os.listdir(folder_path):

    file_path = os.path.join(folder_path, filename)

    if filename.endswith(".pdf") or filename.endswith(".txt"):

        resume_text = read_resume(file_path)

        if resume_text.startswith("Error"):
            print(filename + ": " + resume_text)

        else:

            character_count = len(resume_text)

            tokens = encoding.encode(resume_text)
            token_count = len(tokens)

            print("\nResume:", filename)
            print("Characters:", character_count)
            print("Tokens:", token_count)
