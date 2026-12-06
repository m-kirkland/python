import random

def send(command):
    translations = [
        'testwing', '00000001',
        'pingback', '00000010',
        'deltav', '00000011',
        'abort', '00000100'
    ]
    if command in translations:
        index = translations.index(command)
        if index % 2 == 0:
            return '10101010' + translations[index + 1]
    return None  # Return None if command is invalid

def recieve_scrambler(content):
    if random.randint(1, 5) == 1:
        scrambled = ''
        for i in range(0, 16):
            scrambled += random.choice(['0', '1'])
        return scrambled
    else:
        return content

def sender_authenticate(content):
    scrambled = recieve_scrambler(content)
    if scrambled == content:
        return True
    else:
        fail_percentage = 0
        for i in range(min(len(content), len(scrambled))):  # Avoid IndexError
            if content[i] != scrambled[i]:
                fail_percentage += 6.25
        return [False, fail_percentage]

def process_command(command):
    bits = send(command)
    
    if bits is not None:
        while True:
            authentication = sender_authenticate(bits)
            
            if authentication == True:
                print(f"**{bits}** [GREAT]")
                break  # Exit loop if package is authenticated successfully
            
            elif isinstance(authentication, list) and False in authentication:
                print(f"**{bits}** [FAIL - {round(authentication[1])}% DAMAGE]")
                print(f"RESENDING PACKAGE **{bits}**")
                bits = send(command)  # Generate a new package to send
                # Ensure we have a new package or handle invalid command
                if bits is None:
                    print("Invalid command or no new package generated")
                    break
    else:
        print("Invalid command")

def main():
    commands = input("Commands (separated by '&&'): ").split('&&')
    
    for command in commands:
        command = command.strip()  # Remove any extra whitespace
        if command:
            process_command(command)
        else:
            print("Empty command encountered, skipping.")

while True:
    main()
