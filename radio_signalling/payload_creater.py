from bit_translator import decimal_to_binary
import random

def create_payload(content):
    payload_list = []
    # START OF SCAPL
    payload_list.append(170)  # indicates the start of the payload
    payload_list.append(len(content))  # number of packet objects
    checksum = 0
    for i in range(len(content)):  # object sum confirmer
        checksum += content[i]
    payload_list.append(checksum)
    # END OF SCAPL
    payload_list.extend(content)  # inserting content

    payload_list_binary = []
    for item in payload_list:
        # Convert each item to binary with padding (8 bits in this case)
        payload_list_binary.append(decimal_to_binary(item).zfill(8))

    payload = ''.join(payload_list_binary)
    
    return payload

content_for_payload = [int(input("Decimals: ")) for _ in range(int(input('Number of decimals: ')))]
print(f"Content for payload: {content_for_payload}")

payload = create_payload(content_for_payload)
print(f"\n\nThe payload: {payload}")
