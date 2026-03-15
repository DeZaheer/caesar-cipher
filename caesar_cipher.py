# caesar_cipher.py - Caesar Cipher Encryption Tool
# Encrypts and decrypts secret messages using the Caesar Cipher method
# Used by Julius Caesar to send secret military messages in 50BC

# ── WHAT IS A SHIFT? ──────────────────────────────────────────
# A shift of 3 means every letter moves 3 positions forward
# in the alphabet when encrypting and 3 positions back when decrypting
# A = 65 in ASCII (the number computers use to represent letters)
# We use these numbers to do the shifting mathematically

# ── ENCRYPT OR DECRYPT A MESSAGE ──────────────────────────────
def caesar_cipher(message, shift, mode):
    '''
    Takes a message and shifts every letter by the shift number.
    mode = 'encrypt' shifts letters forward
    mode = 'decrypt' shifts letters backward
    Numbers, spaces and symbols are left unchanged.
    '''
    result = ''  # we will build our output letter by letter

    # if decrypting, we just shift in the opposite direction
    if mode == 'decrypt':
        shift = -shift
        # negative shift means go backwards in the alphabet

    for char in message:
        # loop through every single character in the message
        # char is each individual letter or symbol one at a time

        if char.isalpha():
            # isalpha() checks if the character is a letter
            # numbers, spaces and symbols return False and are skipped

            # we handle uppercase and lowercase separately
            # because A=65 and a=97 in ASCII
            if char.isupper():
                # isupper() checks if the letter is uppercase
                shifted = (ord(char) - ord('A') + shift) % 26 + ord('A')
                # ord() converts a letter to its ASCII number
                # ord('A') = 65, ord('B') = 66 etc
                # we subtract ord('A') to get a number from 0-25
                # add the shift, then use % 26 to wrap around the alphabet
                # % is called modulo - it gives the remainder after division
                # so if we go past Z it wraps back to A
                # finally we add ord('A') back to get the ASCII number
                result += chr(shifted)
                # chr() converts an ASCII number back to a letter
                # chr(65) = 'A', chr(66) = 'B' etc

            else:
                # same process for lowercase letters
                shifted = (ord(char) - ord('a') + shift) % 26 + ord('a')
                result += chr(shifted)

        else:
            result += char
            # if not a letter, keep it exactly as it is
            # spaces, numbers and symbols stay unchanged

    return result

# ── BRUTE FORCE DECODER ───────────────────────────────────────
def brute_force(message):
    '''
    Tries all 25 possible shifts and shows every result.
    This is how a cryptanalyst would crack a Caesar cipher
    without knowing the shift number.
    Cybersecurity lesson: Caesar cipher is very weak because
    there are only 25 possible keys to try!
    '''
    print('\n  BRUTE FORCE - ALL POSSIBLE DECRYPTIONS:')
    print('  ' + '-' * 50)
    for shift in range(1, 26):
        # range(1, 26) generates numbers 1 through 25
        # we try every possible shift value
        decrypted = caesar_cipher(message, shift, 'decrypt')
        print(f'  Shift {shift:2d}: {decrypted}')
        # :2d formats the number to always take 2 spaces
        # so shift 1 shows as " 1" and shift 10 shows as "10"
        # this keeps the output aligned neatly

# ── MAIN PROGRAM ──────────────────────────────────────────────
def main():
    print('\n' + '=' * 55)
    print('  CAESAR CIPHER ENCRYPTION TOOL')
    print('=' * 55)
    print('  Based on the encryption method used by Julius Caesar')
    print('  to send secret military messages in ancient Rome.\n')

    while True:
        # while True means keep looping forever
        # until the user chooses to quit
        print('  Choose an option:')
        print('  1 - Encrypt a message')
        print('  2 - Decrypt a message')
        print('  3 - Brute force decode (try all shifts)')
        print('  4 - Quit')

        choice = input('\n  Enter your choice (1-4): ').strip()
        # .strip() removes any accidental spaces the user might type

        if choice == '1':
            message = input('\n  Enter message to encrypt: ')
            shift = int(input('  Enter shift number (1-25): '))
            # int() converts the typed text into a number
            encrypted = caesar_cipher(message, shift, 'encrypt')
            print(f'\n  Original  : {message}')
            print(f'  Encrypted : {encrypted}')
            print(f'  Shift used: {shift}')
            print('  (Share the shift number secretly with your recipient)\n')

        elif choice == '2':
            message = input('\n  Enter message to decrypt: ')
            shift = int(input('  Enter shift number (1-25): '))
            decrypted = caesar_cipher(message, shift, 'decrypt')
            print(f'\n  Encrypted : {message}')
            print(f'  Decrypted : {decrypted}')
            print(f'  Shift used: {shift}\n')

        elif choice == '3':
            message = input('\n  Enter encrypted message to brute force: ')
            brute_force(message)
            print()

        elif choice == '4':
            print('\n  Goodbye!\n')
            break
            # break exits the while True loop and ends the program

        else:
            print('\n  Invalid choice. Please enter 1, 2, 3 or 4.\n')

if __name__ == '__main__':
    main()
