def caesar_cipher(text, shift, mode):
    result = ""
    for char in text:
        if char.isalpha():  # Only shift alphabetic characters
            shift_amount = shift if mode == "encrypt" else -shift
            if char.isupper():
                result += chr((ord(char) - 65 + shift_amount) % 26 + 65)
            else:
                result += chr((ord(char) - 97 + shift_amount) % 26 + 97)
        else:
            result += char  # Leave non-alphabetic characters unchanged
    return result

def main():
    print("Caesar Cipher Encoder/Decoder")
    print("-----------------------------")
    
    while True:
        print("\nOptions:")
        print("1. Encrypt a message")
        print("2. Decrypt a message")
        print("3. Exit")
        
        choice = input("Enter your choice (1/2/3): ")
        
        if choice == "1":
            message = input("Enter the message to encrypt: ")
            shift = int(input("Enter the shift value (1-25): "))
            encrypted = caesar_cipher(message, shift, "encrypt")
            print(f"Encrypted message: {encrypted}")
        
        elif choice == "2":
            message = input("Enter the message to decrypt: ")
            shift = int(input("Enter the shift value (1-25): "))
            decrypted = caesar_cipher(message, shift, "decrypt")
            print(f"Decrypted message: {decrypted}")
        
        elif choice == "3":
            print("Exiting the program. Goodbye!")
            break
        
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()