# 3-mini-edr
Mapp för övning 3 i applied script

## av-test
av-test.py är en python fil som genererar eicar strängen och skriver den till file för att se om av tar bort filen.

## get-telemetry
get-telemetry.ps1 hämtar loggar från windows defender och skriver ut dem i terminalen.

## Skärmdump av körning
![Skärmdump](dump.png)

# Bonus 1
## vir-tot-api
vir-tot-api.py kollar om en hash finns hos virustotal. Kräver python paketen som finns i `requirements.txt`. Kräver att `VT_API_TOKEN` är satt som en VirusTotal API nyckel i en .env fil

# Bonus 2 
## malware-scan.yml
Github actions pipeline som kollar ClamAV på commit och push
![GH action](action.png)
