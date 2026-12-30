# 2-mini-hash
Mapp för övning 2 i applied script

## modified_hash
modified_hash.py Är en omskriven version av hash.py som automatiskt kollar crackstation om hashen finns. Kräver selenium

## safe-hash
safe-hash.py Är filen som skapar bara hashes som output

## crack-hash
crack-hash.sh Är exempel skriptet från uppgiften för att köra hashcat

## PWNED
All 11 password hashes cracked in 6 minutes and 11 seconds on 4 cores! Try harder next time.

![Pwned](pwned.png)

# Bonus 1
## multi-hash
multi-hash.py Är en fil som används i bonus 1 för att cracka en 6 siffrig pin specifikt en sådan som är hashad i pin2 ssm.

### Användning
`python3 multi-hash.py '<hash>'`

# Bonus 2
## crack-shadow
crack-shadow.sh Är en fil som använder John the Ripper för att cracka en yescrypt hash från shadow. Kan ta en hash eller en fil med en eller flera hashar. Om ingen wordlist anges försöker den använda /usr/share/wordlists/rockyou.txt

### Användning
Endast hash (wordlist är valfri):

```bash
./crack-shadow.sh '$y$j9T$...$...'
```

Hash med egen wordlist:

```bash
./crack-shadow.sh '$y$j9T$...$...' /path/to/wordlist.txt
```

Fil med en eller flera hashar:

```bash
./crack-shadow.sh hashes.txt
```

Fil med hashar och egen wordlist:

```bash
./crack-shadow.sh hashes.txt /path/to/wordlist.txt
```