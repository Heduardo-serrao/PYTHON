## um progrmaa de codificaçao e decodificaçao
#  nao é o codigo mais eficidente e bem estruturado mas fiz do meu proprio jeito

alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
            'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

def encrypt(original_text,shifted_amount): 
    cipher_text = ""

    for letter in original_text:
        if letter not in alphabet:
            cipher_text += letter

        else:
            if alphabet.index(letter) + shifted_amount <26:
                shifted_position = alphabet.index(letter) + shift
                cipher_text += alphabet[shifted_position]

            else:
                shifted_position = (alphabet.index(letter) + shifted_amount) % 26
                cipher_text += alphabet[shifted_position]

    print(f"here is the encoded result: {cipher_text}")

def decrypt(original_text,shifted_amount):
    cipher_text = ""

    for letter in original_text:
        if letter not in alphabet:
            cipher_text += letter
        
        else:       
            if alphabet.index(letter) - shifted_amount >=0:
                shifted_position = alphabet.index(letter) - shift
                cipher_text += alphabet[shifted_position]

            else:
                shifted_position = (alphabet.index(letter) - shifted_amount) % 26
                cipher_text += alphabet[shifted_position]

    print(f"here is the dencoded result: {cipher_text}")

should_continue = True

while should_continue:
    direction = input("type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
    text = input("type your menssage:\n").lower()
    shift = int(input("type the shift number:\n")) 
    
    if direction == "encode":
        encrypt(original_text=text, shifted_amount=shift)
    elif direction == "decode":
        decrypt(original_text=text, shifted_amount=shift)

    else:
        print("type a valid direction")

    restart = input("type 'yes' if you want to go again, otherwise, type 'no' \n")
    if restart == "no":
        should_continue = False

        
