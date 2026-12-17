import requests
print("DISCLAIMER. \n This tool is intended for educational purposes only. \n Unauthorized use of this tool against websites without permission is illegal and unethical. Always obtain proper authorization before conducting any security testing.")
print("And this is a basic version of Dirb.py. If you want to use a more advanced version, you can check out the original Dirb tool or gobuster.")
print(r"""    ____  _      __                 
   / __ \(_)____/ /_    ____  __  __
  / / / / / ___/ __ \  / __ \/ / / /
 / /_/ / / /  / /_/ / / /_/ / /_/ /
/_____/_/_/  /_.___(_) .___/\__, /
                    /_/    /____/   """)
print(" =) Dirb.py - Basic Brute Force Directory Scanner")
print("Select A Target:")
target = input().strip()
words = []
with open("/usr/share/wordlists/dirb/common.txt", "r", encoding="utf-8", errors="ignore") as dosya:
    for satir in dosya:
        word = satir.strip()
        if word:
            words.append(word)
# If you want you can change the Wordlist

print(f"[*] target = {target}")
print("[*] Target scanning started...")

for word in words:
    url = f"http://{target}/{word}"

    try:
        response = requests.get(url, timeout=5)
    except requests.RequestException as mistake:
        print(f"[-] Request failed: {url} - {mistake}")
        continue

    if response.status_code == 200:
        print(f"[+] Found: {url}")
    elif response.status_code == 404:
        continue
    elif response.status_code == 403:
        print(f"[-] Access denied: {url} (403)")
        # If you don't wanna see 403 responses delete "[-] Access denied: {url} (403)" write this line like this: "continue"
    elif response.status_code in (301, 302):
        print(f"[-] target has been redirected: {url} ({response.status_code})")
    else:
        print(f"[-] Response code {response.status_code}: {url}")
print("[*] Scanning completed.")