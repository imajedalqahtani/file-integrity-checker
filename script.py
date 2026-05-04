import hashlib  # used for cryptographic hashing (MD5, SHA256)


# function to calculate file hash
def get_hash(file_path, algorithm="sha256"):

    # create hash object using selected algorithm
    h = hashlib.new(algorithm)

    # open file in binary mode (important for hashing accuracy)
    with open(file_path, "rb") as file:

        # read file in chunks (efficient for large files)
        while chunk := file.read(4096):

            # add chunk to hash calculation
            h.update(chunk)

    # return final hash value as hexadecimal string
    return h.hexdigest()


# function to compare two files
def check_integrity(original_file, new_file):

    # get hash of original file
    original_hash = get_hash(original_file)

    # get hash of new/modified file
    new_hash = get_hash(new_file)

    print(f"\nOriginal Hash: {original_hash}")
    print(f"New Hash:      {new_hash}")

    # compare hashes
    if original_hash == new_hash:
        print("\nFile is SAFE (no changes detected)")
    else:
        print("\nWARNING: File has been MODIFIED!")


# ask user for file inputs
file1 = input("Original file: ")
file2 = input("File to check: ")

# run integrity check
check_integrity(file1, file2)
