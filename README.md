# File Integrity Checker (Python)

## Project Overview
This project is a file integrity checker developed using Python. It verifies whether a file has been modified by comparing cryptographic hash values.

The main purpose is to understand how data integrity is maintained in cybersecurity systems.

## How It Works
The program generates a hash value (SHA-256 or MD5) for a file. It then compares the hash of the original file with another version. If the hashes are the same, the file has not been changed. If they are different, the file has been modified.

## Features
- Generates file hash using SHA-256 or MD5
- Supports large files using chunk-based reading
- Compares two files for integrity checking
- Detects unauthorized modifications

## Technologies Used
- Python
- hashlib library
- Cryptographic hashing concepts

## How to Run
1. Prepare two files (original and modified)
2. Run the script:
