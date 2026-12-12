
import hashlib

file_path = "practice5/example.txt"

with open(file_path, "rb") as file:
    file_data = file.read()

file_hash = hashlib.sha256(file_data).hexdigest()

print("SHA-256 файла:")
print(file_hash)
