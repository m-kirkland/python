import socket
from termcolor import colored

sock = socket.socket(scoket,AF_INET,socket.SOCK_STREAM)
socket.setdafaulttimeout(2)
host = input('Host IP: ')
port = int(input("Enter port number to scan: ")

    try:
        if(sock.connect_ex((host,port)):
            print(colored("Port %d is closed", "red")% (port))
    except:
        print('test')
