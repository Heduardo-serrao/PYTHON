
alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
            'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

direction = input("type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
text = input("type your menssage:\n").lower()
shift = int(input("type the shift number:\n")) 

def encryptF(original_text,shifted_amount):
    cipher_text = ""

    for letter in original_text:
        if alphabet.index(letter) + shifted_amount <26:
            shifted_position = alphabet.index(letter) + shift
            cipher_text += alphabet[shifted_position]

        else:
            shifted_position = (alphabet.index(letter) + shifted_amount) % 26
            cipher_text += alphabet[shifted_position]

    print(f"here is the encoded result: {cipher_text}")

def encryptB(original_text,shifted_amount):
    cipher_text = ""

    for letter in original_text:
        if alphabet.index(letter) - shifted_amount >=0:
            shifted_position = alphabet.index(letter) - shift
            cipher_text += alphabet[shifted_position]

        else:
            shifted_position = (alphabet.index(letter) - shifted_amount) % 26
            cipher_text += alphabet[shifted_position]

    print(f"here is the encoded result: {cipher_text}")



encryptB(original_text=text, shifted_amount=shift)