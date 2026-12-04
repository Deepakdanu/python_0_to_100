import subprocess

output = subprocess.check_output("netsh wlan show interface", shell= True).decode()

print(output)