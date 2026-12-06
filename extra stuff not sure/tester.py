import subprocess

# Command to ping google.com
ping_command = 'ping -n 30 -i 255 tickets.otagogirls.school.nz'

# Open 10 separate command prompt windows running the ping command
for i in range(100):
    print(f"Opening command prompt window {i + 1} to run: {ping_command}")
    subprocess.Popen(f'start cmd /c {ping_command}', shell=True)

print("All commands have been executed.")
