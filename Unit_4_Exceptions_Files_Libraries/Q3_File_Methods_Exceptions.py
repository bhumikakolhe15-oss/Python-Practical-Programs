# Unit 4 - Q3: File methods and file-related exception handling
from pathlib import Path

file_path = Path(__file__).with_name("student.txt")

# Create a sample file if it does not exist, so this program can run independently
if not file_path.exists():
    file_path.write_text("Aarav,101\nDiya,102\nKabir,103\n", encoding="utf-8")

try:
    file = open(file_path, "r", encoding="utf-8")
    print("File name:", file.name)
    print("File mode:", file.mode)

    print("\nread() output:")
    print(file.read())
    print("Position after read():", file.tell())

    file.seek(0)
    print("\nreadline() output:")
    print(file.readline())
    print("Position after readline():", file.tell())

    file.seek(0)
    print("\nreadlines() output:")
    print(file.readlines())

except FileNotFoundError:
    print("The requested file was not found.")
except PermissionError:
    print("Permission denied while opening the file.")
else:
    print("File operations completed successfully.")
finally:
    try:
        file.close()
        print("File closed.")
    except NameError:
        print("File was not opened, so there was nothing to close.")
