# Word Counter Program

try:
    # Ask the user for the file name
    filename = input("Enter the file name: ")

    # Open and read the file
    with open(filename, "r") as file:
        content = file.read()

    # Split the content into words
    words = content.split()

    # Count the words
    word_count = len(words)

    # Display the result
    print("Total number of words:", word_count)

# Handle file not found error
except FileNotFoundError:
    print("Error: File not found. Please check the file name.")

# Handle any other errors
except Exception as e:
    print("An error occurred:", e)
