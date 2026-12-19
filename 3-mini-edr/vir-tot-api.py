import requests
from dotenv import load_dotenv
import os
import re
import sys
load_dotenv()
VT_API_TOKEN = os.getenv("VT_API_TOKEN")

# Hämta hash och kolla att den är korrekt
hash_to_check = input("Vilken hash ska kollas? ")

if not re.fullmatch(r"(?:[0-9A-Fa-f]{32}|[0-9A-Fa-f]{40}|[0-9A-Fa-f]{64})", hash_to_check):
    print("Hashen är inte en SHA-256, SHA-1 eller MD5")
    sys.exit(1)


url = f"https://www.virustotal.com/api/v3/files/{hash_to_check}"

headers = {"accept": "application/json","x-apikey":VT_API_TOKEN}


response = requests.get(url, headers=headers)

# Hantering av HTTP statuskoder
if response.status_code == 404:
    print("Hashen finns inte i VirusTotal.")
    sys.exit(1)

if response.status_code == 429 or response.status_code == 401:
    print("Fel på API nyckel.")
    sys.exit(1)

if response.status_code != 200:
    print(f"VirusTotal returnerade HTTP {response.status_code}.")
    sys.exit(1)

try:
    resp_json = response.json()
except ValueError:
    print("VirusTotal returnerade ett ogiltigt JSON-svar.")
    sys.exit(1)




# Formattering av utskrift
data = resp_json.get("data", {})
attributes = data.get("attributes", {})


print("\n=== Filinformation ===")
print(f"SHA-256: {attributes.get('sha256', data.get('id', 'Okänd'))}")
print(f"SHA-1:   {attributes.get('sha1', 'Okänd')}")
print(f"MD5:     {attributes.get('md5', 'Okänd')}")
print(f"Storlek: {attributes.get('size', 'Okänd')} bytes")
print(f"Typ:     {attributes.get('type_tag', 'Okänd')}")

trid_results = attributes.get("trid", [])
if trid_results:
    print("\n=== Identifiering ===")
    for trid in trid_results:
        print(
            f"- {trid.get('file_type', 'Okänd typ')} "
            f"({trid.get('probability', 'Okänd')}%)"
        )

analysis_stats = attributes.get("last_analysis_stats", {})
if analysis_stats:
    print("\n=== Analysresultat ===")
    for category in (
        "malicious",
        "suspicious",
        "undetected",
        "harmless",
        "timeout",
        "failure",
    ):
        if category in analysis_stats:
            print(f"{category.capitalize():<12} {analysis_stats[category]}")

votes = attributes.get("total_votes", {})
if votes:
    print("\n=== Community-röster ===")
    print(f"Malicious: {votes.get('malicious', 0)}")
    print(f"Harmless:  {votes.get('harmless', 0)}")

yara_results = attributes.get("crowdsourced_yara_results", [])
if yara_results:
    print("\n=== YARA-regler ===")
    for rule in yara_results:
        print(f"- {rule.get('rule_name', 'Okänt regelnamn')}")
        print(f"  Regeluppsättning: {rule.get('ruleset_name', 'Okänd')}")
        if rule.get("description"):
            print(f"  Beskrivning: {rule['description']}")
        if rule.get("author"):
            print(f"  Författare: {rule['author']}")

analysis_results = attributes.get("last_analysis_results", {})
detections = [
    result
    for result in analysis_results.values()
    if result.get("category") in ("malicious", "suspicious")
]
if detections:
    print("\n=== Antivirusdetekteringar ===")
    for result in detections:
        engine = result.get("engine_name", "Okänd motor")
        detection = result.get("result") or "Ingen beskrivning"
        print(f"- {engine}: {detection} ({result.get('category', 'Okänd')})")
