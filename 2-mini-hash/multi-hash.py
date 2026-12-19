
# Skript för att knäcka en 6 siffrig kod först hashad med md5 och sen sha1
import hashlib
import sys

# Kontrollera att ett argument skickades med
if len(sys.argv) < 2:
    print(f"Användning: python3 {sys.argv[0]} '<hash>'")
    sys.exit(1)

hash_input = sys.argv[1]


for i in range(1000000):
    if hashlib.sha1(hashlib.md5(str(i).encode()).digest()).hexdigest() == hash_input:
        print(f"Hittade pin för hash: {i}")
        break