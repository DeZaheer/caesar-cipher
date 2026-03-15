# Caesar Cipher Encryption Tool

A Python command-line tool that encrypts and decrypts messages
using the Caesar Cipher method — one of the oldest encryption
techniques in history, used by Julius Caesar in 50BC.

## What it does
- Encrypts any message using a chosen shift number
- Decrypts any message if you know the shift number
- Brute force decoder that tries all 25 possible shifts
- Demonstrates why Caesar cipher is weak by modern standards

## How to run it
```bash
python caesar_cipher.py
```

## Example
Original  : Hello Jefferson
Shift     : 3
Encrypted : Khoor Mhiihuvrq

## Cybersecurity Lesson
Caesar cipher only has 25 possible keys meaning a computer
can crack it in milliseconds. Modern encryption like AES-256
uses keys so large they cannot be brute forced even with all
the computers on earth working together.

## Technologies Used
- Python 3
- No extra installations needed