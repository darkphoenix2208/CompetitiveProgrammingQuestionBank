'''
Aim: Given a string S , encrypt or decrypt it as per the choice entered by the user using Caesar Cipeher Substitution Method
    
Input Format: 
1. The first line provides an option to the user to choose either to encrypt/decrypt
2. In the second line the user inputs the string as per his choice given in part 1.

Note : It is considered that the encrypted string consists of both upper and lowercase letters , while the decrypted strings consist of only uppercase letters.
'''

def shift(text, key):
    result = []
    for char in text:
        if char.isascii() and char.isalpha():
            base = ord('A' if char.isupper() else 'a')
            char = chr(base + (ord(char) - base + key) % 26)
        result.append(char)
    return ''.join(result)


def decrypt(encrypted_string, key_val):
    return shift(encrypted_string, -key_val).upper()


def encrypt(input_string, key_val):
    return shift(input_string, key_val)


#DRIVER CODE

#This is the code for menu , chosing whether to encrypt or decrypt
choose =int(input('CHOOSE FROM THE FOLLOWING : \n 1. Encrypt String \n 2. Decrypt String \n')) 

#This is the code for encryption choice , it calls the function and prints the  encrypted value
if (choose == 1):
    input_string = input('Enter the input text ')
    key_val = int(input('Enter the key value '))
    print('Encrypted string is : ' + encrypt(input_string,key_val))
    
#This is the code for decryption choice , it calls the function and prints the decrypted value
if (choose == 2):
    encrypted_string = input('Enter the encrypted text ')
    key_val = int(input('Enter the key value '))
    print('Decrypted string is : ' + decrypt(encrypted_string,key_val))

# Example: encrypt("Zebra!", 1) returns "Afcsb!".
# Decrypting "Afcsb!" with key 1 returns "ZEBRA!".
