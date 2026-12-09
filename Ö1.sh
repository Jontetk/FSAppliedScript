#!/bin/bash
#
# Detta skript samlar in grundläggande systeminformation
#
#
# Author:       Jonathan Karlsson
# Last Update:  2026-12-08

#AI har använts för formatering av rubriker

# Färgkoder för snyggare utdata i terminalen 
GREEN='\033[0;32m'
YELLOW='\033[0;33m'  
XX='\033[0m' # Återställer färg

# Gemensam formattering för alla rubriker
print_header() {
    echo -e "\n${GREEN}[+] $1${XX}"
}

clear

echo -e "${YELLOW}***************************************************"
echo "  Välkommen till mitt RECON-skript för Linux-miljö"
echo "  Körs av: $USER | Datum: $(date '+%Y-%m-%d %H:%M:%S')"
echo "  Körs med $0"
echo -e "***************************************************${XX}" 


# 1. ANVÄNDRARE
print_header "ANVÄNDARINFORMATION"
whoami
print_header "KONTON MED SHELL"
cat /etc/passwd | grep "sh$"
print_header "AKTIVA SESSIONER"
w


# 2. PROGRAM & SYSTEM
print_header "OS INFORMATION"
uname -a
print_header "KÖRANDE PROCESSER"
ps -aux
print_header "UPTIME"
uptime 

# 3. HÅRDVARA
print_header "CPU"
lscpu | grep "Model name" | sed 's/Model name:\s*/CPU: /'
print_header "MEMORY"
free -h | awk '/^Mem:/ {print "RAM: " $3 " använt av totalt " $2}'
print_header "DISKUTRYMME"
df -h


# 4. NÄTVERK
print_header "INTERFACES"
ip a


if [ "$(id -u)" -eq 0 ]; then
print_header "LISTNING PORTS AND PROCESSES"
netstat -pln | grep "LISTEN "
else
print_header "LISTNING PORTS"
netstat -ln | grep "LISTEN "
fi
print_header "TEST AV NÄTVERK"
ping -c 4 8.8.8.8

# 5. Inspirerat av linpeas
print_header "INSTALLERADE PAKET"
dpkg --list | cat

print_header "SÖK EFTER PRIVATA NYCKLAR"
timeout 30 grep -rl '\-\-\-\-\-BEGIN .* PRIVATE KEY\-\-\-\-\-' "/" 2>/dev/null
