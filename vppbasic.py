#!/usr/bin/python3
import os
import time
import sys

# تنظيف الشاشة
os.system("clear")

# شعار مبسط
print('''\033[92m
 _   _       _              _                   
| | | | __ _| |_ ___  _ __ | |__   ___ _ __ ___ 
| |_| |/ _` | __/ _ \| '_ \| '_ \ / _ \ '__/ __|
|  _  | (_| | || (_) | | | | | | |  __/ |  \__ \\
|_| |_|\__,_|\__\___/|_| |_|_| |_|\___|_|  |___/

''')

# طباعة ببطء
def slowprint(s, delay=0.05):
    for c in s + '\n':
        sys.stdout.write(c)
        sys.stdout.flush()
        time.sleep(delay)

# معلومات الأداة
print('''\033[96m
+----------------------------------------+
|      أداة تثبيت الحزم الأساسية         |
+----------------------------------------+
|  المطور: hatanhacker     |  الإصدار: 2.0  |
|         اسم الأداة: haatanbasic        |
+----------------------------------------+
''')

# قائمة الحزم
slowprint('''\033[93m
[01] python      [02] python2     [03] python-dev
[04] python3     [05] php         [06] java
[07] git         [08] perl        [09] bash
[10] nano        [11] curl        [12] openssl
[13] openssh     [14] wget        [15] clang
[16] nmap        [17] w3m         [18] hydra
[19] ruby        [20] macchanger  [21] host
[22] dnsutils    [23] coreutils''')

# إعداد التخزين في Termux
slowprint('''\033[96m
[00] الأمر التالي لتفعيل التخزين في Termux:
termux-setup-storage
''')

# اختيار المستخدم
choice = input("\033[93mهل ترغب في تثبيت جميع الحزم؟ [y/n] : ").lower()

if choice != 'y':
    print("\033[91mتم الإلغاء. لا شيء تم تثبيته.\033[0m")
    sys.exit()

# تحديث النظام
os.system("apt update && apt upgrade -y")

# تثبيت الحزم دفعة واحدة
packages = [
    "python", "python2", "python-dev", "python3", "php", "java", "git",
    "perl", "bash", "nano", "curl", "openssl", "openssh", "wget", "clang",
    "nmap", "w3m", "hydra", "ruby", "macchanger", "host", "dnsutils", "coreutils"
]

install_cmd = "apt install -y " + " ".join(packages)
os.system(install_cmd)

# تفعيل التخزين في Termux
os.system("termux-setup-storage")

# رسالة ختامية
print("\n\033[95m+--------------------------------------------------+")
slowprint('''\033[95m|      تم تثبيت جميع الحزم بنجاح على جهازك        |
|      شكراً لاستخدامك أداة haatanbasic            |
|          المطور: hatanhacker                     |''')
print("+--------------------------------------------------+")

input("\n\033[92mاضغط Enter للخروج... \033[0m")
