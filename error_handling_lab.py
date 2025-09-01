def read_file_with_error_handling():
    filename = input("Enter a filename: ")

    try:
        with open(filename, "r") as f:
            print(f.read())
    except FileNotFoundError:
        print("Error: File not found.")
    except PermissionError:
        print("Error: You don't have permission to read this file.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    read_file_with_error_handling()
