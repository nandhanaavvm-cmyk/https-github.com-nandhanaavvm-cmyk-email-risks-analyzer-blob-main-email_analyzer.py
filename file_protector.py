import base64
import os

def xor_transform(data_bytes, key):
    key_bytes = key.encode("utf-8")
    return bytes([b ^ key_bytes[i % len(key_bytes)] for i, b in enumerate(data_bytes)])

def protect_file(file_path, password):
    if not os.path.exists(file_path):
        print("Error: File not found.")
        return

    with open(file_path, "rb") as f:
        raw_data = f.read()

    encrypted_bytes = xor_transform(raw_data, password)
    encoded_data = base64.b64encode(encrypted_bytes)

    protected_path = file_path + ".protected"
    with open(protected_path, "wb") as f:
        f.write(encoded_data)

    print(f"File protected successfully! Saved as: {protected_path}")

def restore_file(protected_path, password):
    if not os.path.exists(protected_path):
        print("Error: Protected file not found.")
        return

    with open(protected_path, "rb") as f:
        encoded_data = f.read()

    try:
        encrypted_bytes = base64.b64decode(encoded_data)
        original_bytes = xor_transform(encrypted_bytes, password)

        restored_path = protected_path.replace(".protected", ".restored")
        with open(restored_path, "wb") as f:
            f.write(original_bytes)

        print(f"File restored successfully! Saved as: {restored_path}")
    except Exception:
        print("Error: Failed to restore file. Check the file format or key.")

if __name__ == "__main__":
    print("--- File Protection Utility ---")
    print("1. Protect (Encrypt) a File")
    print("2. Restore (Decrypt) a File")
    choice = input("Choose an option (1 or 2): ").strip()

    path = input("Enter the file path: ").strip()
    secret_key = input("Enter your secret key/password: ").strip()

    if choice == "1":
        protect_file(path, secret_key)
    elif choice == "2":
        restore_file(path, secret_key)
    else:
        print("Invalid choice.")
