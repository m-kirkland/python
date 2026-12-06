import socket

def sender():
    host = '127.0.0.1'
    port = 65432

    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect((host, port))

    print("Connected to the server.")
    print("\nPTA Commands:\nnet.scan - Searches network for IP addresses\n")

    while True:
        command = input("Server command: ")
        if command.lower() == 'quit':
            break
        client_socket.sendall(command.encode())
        reply = client_socket.recv(1024)
        print(f"Reply: {reply.decode()}\n")

    client_socket.close()
    print("Connection closed.")

if __name__ == "__main__":
    sender()
