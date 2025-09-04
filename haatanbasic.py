#!/usr/bin/python3
import os
import time
import sys

# Clear the terminal
os.system("clear")

# Big clear ASCII Logo: HAATANBASIC
print('''\033[92m
██╗  ██╗ █████╗  █████╗ ████████╗ █████╗ ███╗  ██╗██████╗ ███████╗ ██████╗ 
██║  ██║██╔══██╗██╔══██╗╚══██╔══╝██╔══██╗████╗ ██║██╔══██╗██╔════╝██╔════╝ 
███████║██║  ██║██║  ╚═╝   ██║   ██║  ██║██╔██╗██║██║  ██║█████╗  ╚█████╗  
██╔══██║██║  ██║██║  ██╗   ██║   ██║  ██║██║╚████║██║  ██║██╔══╝   ╚═══██╗ 
██║  ██║╚█████╔╝╚█████╔╝   ██║   ╚█████╔╝██║ ╚███║██████╔╝███████╗██████╔╝ 
╚═╝  ╚═╝ ╚════╝  ╚════╝    ╚═╝    ╚════╝ ╚═╝  ╚══╝╚═════╝ ╚══════╝╚═════╝  

              \033[96m[ Tool: haatanbasic v2.0 | Developer: hatanhacker ]
''')

# Slow print function
def slowprint(s, delay=0.05):
    for c in s + '\n':
        sys.stdout.write(c)
        sys.stdout.flush()
        time.sleep(delay)

# Tool info
print('''\033[96m
+----------------------------------------+
|      Basic Package Installer Tool      |
+----------------------------------------+
|  Developer: hatanhacker   |  Version: 2.0 |
|         Tool Name: haatanbasic         |
+----------------------------------------+
''')

# Package list
slowprint('''\033[93m
[01] python      [02] python2     [03] python-dev
[04] python3     [05] php         [06] java
[07] git         [08] perl        [09] bash
[10] nano        [11] curl        [12] openssl
[13] openssh     [14] wget        [15] clang
[16] nmap        [17] w3m         [18] hydra
[19] ruby        [20] macchanger  [21] host
[22] dnsutils    [23] coreutils''')

# Termux storage instruction
slowprint('''\033[96m
[00] To enable storage access in Termux, run:
termux-setup-storage
''')

# User input
choice = input("\033[93mDo you want to install all packages? [y/n] : ").lower()

if choice != 'y':
    print("\033[91mInstallation cancelled. No changes made.\033[0m")
    sys.exit()

# Update & upgrade
os.system("apt update && apt upgrade -y")

# List of packages to install
packages = [
    "python", "python2", "python-dev", "python3", "php", "java", "git",
    "perl", "bash", "nano", "curl", "openssl", "openssh", "wget", "clang",
    "nmap", "w3m", "hydra", "ruby", "macchanger", "host", "dnsutils", "coreutils"
]

# Installation command
os.system("apt install -y " + " ".join(packages))

# Enable Termux storage
os.system("termux-setup-storage")

# Final message
print("\n\033[95m+--------------------------------------------------+")
slowprint('''\033[95m|     All packages have been successfully installed |
|      Thank you for using haatanbasic tool          |
|               Developer: hatanhacker               |''')
print("+--------------------------------------------------+")

input("\n\033[92mPress Enter to exit... \033[0m")
