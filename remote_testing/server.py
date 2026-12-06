import socket

def netscan():
        return "14 IP addresses found on the network."

def receiver():
    host = '127.0.0.1'
    port = 65432

    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((host, port))
    server_socket.listen()
    print("Receiver is listening...")

    while True:
        conn, addr = server_socket.accept()
        print(f"Connected by {addr}")
        with conn:
            while True:
                data = conn.recv(1024)
                if not data:
                    break
                expression = data.decode()
                print(f"Received command: {expression}")
                if expression == "pta net.scan":
                    conn.sendall(netscan().encode())
                    reply = netscan()
                print(f"Sent reply: {reply}")

if __name__ == "__main__":
    receiver()
