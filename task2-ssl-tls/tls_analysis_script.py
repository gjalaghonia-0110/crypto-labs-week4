#!/usr/bin/env python3

import subprocess

def run_cmd(cmd):
    subprocess.run(cmd, shell=True, check=True)

print("=== TLS Analysis Lab ===\n")

target = "google.com:443"

print("Step 1: Getting certificate details...")
run_cmd(f"openssl s_client -connect {target} < /dev/null 2>&1 | openssl x509 -text -noout > certificate_details.txt")

print("\nStep 2: Getting cipher info...")
run_cmd(f"openssl s_client -connect {target} < /dev/null 2>&1 | grep -E 'Cipher|Protocol|Verify' > cipher_info.txt")

print("\nStep 3: Getting issuer and validity...")
run_cmd(f"openssl s_client -connect {target} < /dev/null 2>&1 | openssl x509 -noout -issuer -dates > issuer_validity.txt")

print("\nStep 4: Saving full output...")
run_cmd(f"openssl s_client -connect {target} -showcerts < /dev/null > openssl_output.txt 2>&1")

print("\n=== Lab Complete ===")
print("Check certificate_details.txt for full certificate info")
print("Check cipher_info.txt for TLS version and cipher")
