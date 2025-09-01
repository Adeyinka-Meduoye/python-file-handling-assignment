def modify_file(input_file, output_file):
    try:
        with open(input_file, "r") as infile:
            content = infile.read()

        modified = content.upper()  # Example modification

        with open(output_file, "w") as outfile:
            outfile.write(modified)

        print(f"Modified content written to {output_file}")

    except FileNotFoundError:
        print(f"Error: The file '{input_file}' does not exist.")
