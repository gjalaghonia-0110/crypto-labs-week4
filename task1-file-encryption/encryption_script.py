#!/usr/bin/env python3

import subprocess
import os

def run_cmd(cmd):
    subprocess.run(cmd, shell=True, check=True)

print("=== File Encryption Lab ===\n")

print("Step 1: Generating RSA keys...")
run_cmd("openssl genrsa -out private.pem 2048")
run_cmd("openssl rsa -in private.pem -pubout -out public.pem")

print("\nStep 2: Generating AES key and IV...")
run_cmd("openssl rand -out aes_key.bin 32")
run_cmd("openssl rand -out aes_iv.bin 16")

print("\nStep 3: Encrypting with AES...")
run_cmd("openssl enc -aes-256-cbc -in message.txt -out message_aes_encrypted.bin -K $(xxd -p -c 256 aes_key.bin) -iv $(xxd -p -c 256 aes_iv.bin)")

print("\nStep 4: Decrypting with AES...")
run_cmd("openssl enc -aes-256-cbc -d -in message_aes_encrypted.bin -out message_aes_decrypted.txt -K $(xxd -p -c 256 aes_key.bin) -iv $(xxd -p -c 256 aes_iv.bin)")

print("\nStep 5: Encrypting AES key with RSA...")
run_cmd("openssl pkeyutl -encrypt -inkey public.pem -pubin -in aes_key.bin -out message_rsa_encrypted.bin")

print("\nStep 6: Decrypting AES key with RSA...")
run_cmd("openssl pkeyutl -decrypt -inkey private.pem -in message_rsa_encrypted.bin -out aes_key_decrypted.bin")

print("\nVerifying results...")
with open("message.txt") as f1, open("message_aes_decrypted.txt") as f2:
    if f1.read() == f2.read():
        print("✓ AES encryption/decryption successful")

with open("aes_key.bin", "rb") as f1, open("aes_key_decrypted.bin", "rb") as f2:
    if f1.read() == f2.read():
        print("✓ RSA encryption/decryption successful")

print("\n=== Lab Complete ===")
