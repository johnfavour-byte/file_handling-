def file_read_write():
    try:
        # Ask the user for the input filename
        input_file = input("Enter the name of the file to read: ")

        # Try opening and reading the file
        with open(input_file, "r") as f:
            lines = f.readlines()

        # Modify the content: strip spaces and add line numbers
        modified_lines = []
        for idx, line in enumerate(lines, start=1):
            clean_line = line.strip()  # remove leading/trailing spaces
            numbered_line = f"{idx}: {clean_line}"
            modified_lines.append(numbered_line)

        # Join back into a single string
        modified_content = "\n".join(modified_lines)

        # Create a new file and write the modified content
        output_file = "modified_" + input_file
        with open(output_file, "w") as f:
            f.write(modified_content)

        print(f"Modified file has been created successfully: {output_file}")

    except FileNotFoundError:
        print("Error: The file you entered does not exist.")
    except PermissionError:
        print("Error: You don't have permission to read this file.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


# Run the function
if __name__ == "__main__":
    file_read_write()
