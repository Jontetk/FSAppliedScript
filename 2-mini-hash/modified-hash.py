#!/usr/bin/env python3
# -*- -*- -*-

"""
Password and Hash Generator (Very UNsecure version)
Generates random numeric passwords and calculates their MD5 hashes.
Checks them in a browser against crack station

Author:        Jonathan Karlsson    
Last Update:   2026-12-14

WARNING!:
MD5 is considered cryptographically broken and should not be used for security-critical applications.
"""

import random
import hashlib
import selenium.webdriver as selen
from selenium.webdriver.common.by import By
import time

def generate_random_number_string(pw_len):
    """
    Generates a random string consisting only of digits.
    The length is fixed to PWD_LGT constant.
    
    Returns:
        str: A random string containing only digits (0-9) with fixed length.
        
    Example:
        '4738291650'  # Random 10-digit string
    """
    # Använder random.choice för att välja siffror (hyfasd randomisering)
    # Skapar en någorlunda enhetlig fördelning över alla möjliga 10-siffriga kombinationer
    return ''.join(random.choice("0123456789") for X in range(pw_len))

def md5_hash(text):
    """
    Calculates the MD5 hash of a given string.
    
    Args:
        text (str): The input string to hash.
        
    Returns:
        str: The hexadecimal representation of the MD5 hash.
        
    Security Note:
        MD5 is cryptographically broken and vulnerable to collision attacks.
        It should not be used for password storage or security-sensitive applications.
        Consider using SHA-256 or bcrypt instead for real-world applications.
    """
    # encode() konverterar sträng till bytes, vilket krävs av hashlib
    # hexdigest() returnerar hash-värdet som en hexadecimal sträng
    return hashlib.md5(text.encode()).hexdigest()
def check_hash(browser:selen.Firefox,hash):
    """
    Checks the hash against crackstation
    
    Args:
        browser (WebDriver): The input string to hash.
        hash (str): The hash to check
        
    Returns:
        bool: If the hash was cracked.    
    """
    input_field = browser.find_element(By.TAG_NAME,"textarea")
    input_field.clear()
    input_field.send_keys(hash)
    submit_button = browser.find_element(By.ID,"submitbutton")
    submit_button.click()


    time.sleep(10)
    result_box = browser.find_element(
        By.XPATH, "//span[@class='stat'][i[contains(text(), 'not found:')]]/b"
    )
    result_text = result_box.text.strip()
    if result_text == "1":
        return False
    else:
        return True



def main():
    """
    Main function that orchestrates the password generation and hashing.
    
    Generates NO_PASS random passwords with fixed length PWD_LGT
    and displays them alongside their corresponding MD5 hashes.
    """
    # Programbeskrivning för användaren

    browser = selen.Firefox()
    browser.get("https://crackstation.net/")
    print("-" * 60)
    print("Password and MD5 Hash Generator (Very UNsecure version)")
    print("-" * 60)
    print(f"Skapar randomiserade lösenord och deras MD5 hashes, från {PWD_LGT}-siffrigt till {NO_PASS+PWD_LGT-1}-siffrigt lösen:\n")
    # Genererar sekvensen flera gånger
    for j in range(NO_TRIES):
        pw_len = PWD_LGT
    # Generera och visa lösenorden med deras hash-värden
        for i in range(NO_PASS):
            # Generera ett slumpmässigt lösenord med fast längd
            password = generate_random_number_string(pw_len)
            
            # Beräkna MD5-hashen för lösenordet
            hash_value = md5_hash(password)
            cracked = check_hash(browser,hash_value)
            # Formatera och visa resultatet med sekventiell numrering
            print(f"{pw_len:2d}. Lösenord: {password}  →  MD5: {hash_value} → Cracked: {cracked}")
            pw_len += 1
    
    # Säkerhetsvarning
    print("\n" + "=" * 50)
    print("⚠️ Extra Viktig säkerhetsinformation:")
    print("-" * 50)
    print("MD5 är inte längre säkert för kryptografiskt bruk.")
    print("Det används här ENDAST i utbildningssyfte.")
    print("För riktiga system bör man använda moderna algoritmer som SHA-256")
    print("eller lösenordshashfunktioner som bcrypt eller Argon2.")
    print("=" * 50)

# Fasta konstanter för programmet (Går att ändra på efter behov)
PWD_LGT = 3
NO_PASS = 10
NO_TRIES = 3

# Standard Python idiom för att kontrollera om skriptet körs direkt!
if __name__ == "__main__":
    main()
