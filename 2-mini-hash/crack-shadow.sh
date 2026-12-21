#!/bin/bash
# Enkelt script för yescrypt wordlist attack med John the Ripper
# Användning: ./crack-hash.sh [HASH_FILE] [MASK] 

# Standardinställningar
HASH_FILE="$1"   # 1: Sökväg till fil med hashes eller en hash
WORD_LIST="${2:-/usr/share/wordlists/rockyou.txt}"   # 2: Sökväg till wordlist



# Kontrollera att John the Ripper är installerat
if ! command -v john &> /dev/null; then
    echo "ERROR: John the Ripper är inte installerat!"
    echo "Installera med: sudo apt install john eller via https://www.openwall.com/john/"
    exit 1
fi

# Kontrollera att HASH_FILE finns som fil, annars tolka den som en rå hash
if [ ! -f "$HASH_FILE" ]; then
    TMP_DIR="$(mktemp -d)"
    TMP_HASH_FILE="$TMP_DIR/hashes.txt"
    echo "$HASH_FILE" > "$TMP_HASH_FILE"
    HASH_FILE="$TMP_HASH_FILE"
fi

# Kontrollera att varje rad i HASH_FILE innehåller en yescrypt-hash ($y$)
if grep -v '\$y\$' "$HASH_FILE" | grep -q '.'; then
    echo "ERROR: HASH_FILE innehåller rader utan en yescrypt-hash (\$y\$):"
    grep -vn '\$y\$' "$HASH_FILE"
    exit 1
fi

# Kontrollera att wordlist finns
if [ ! -f "$WORD_LIST" ]; then
    echo "ERROR: Wordlist finns inte: $WORD_LIST"
    exit 1
fi



# Visa information

echo "=== Yescypt shadow cracker with John ==="
john | head -n 1
echo "=================="
echo "[*] Startar John the Ripper ..."
echo "=================="

# Kör John the Ripper

john --format=crypt --wordlist="$WORD_LIST" "$HASH_FILE"
echo ""
echo "[!] Knäckta lösenord (--show):"
echo "=================="
john --show "$HASH_FILE"
echo "=================="
echo "[*] John the Ripper körning slutförd!"
