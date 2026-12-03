import socket as so
import sys
import threading as th

RED_ON_GREEN='\033[31;42m'
RESET='\033[0m'

s = so.socket()
port = 12345
print("Attempting to connect to spill the beans")
name = input("Enter your username: ")
s.connect(('127.0.0.1', port))

s.sendall(name.encode(errors="replace"))


def sender():
    while True:
        line = input("")
        if line=="Exit()":
            exit()
        if line:
            try:
                s.sendall((line+"\n").encode())
            except OSError:
                break

def receiver():
    while True:
        try:
            data = s.recv(4096)
            if not data:
                break
            print(RED_ON_GREEN,data.decode(errors="replace"),end=RESET+"\n\n")
        except ConnectionResetError: # Disconnected badly
            print("The beans have been picked up")
            break

th.Thread(target=receiver, daemon=True).start()
sender()