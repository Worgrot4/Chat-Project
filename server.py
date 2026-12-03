import socket as so
import select as se

global numAllowedUsers
numAllowedUsers = 10

def add_process(arr: list[list[str]], text: str, id: int):
    for i in range(len(arr)):
        if i!=id:
            arr[i].append(text)

if __name__ == '__main__':

    arr = [] # Stores text to send users
    users = [] # Stores user information to be able to send
    names = [] # Stores names maybe

    s = so.socket()
    port = 12345
    s.bind(('',port))
    s.listen(numAllowedUsers)
    s.setblocking(False)

    users.append(s)
    arr.append([])
    names.append("Server")

    print("Server open to clients")

    while True:

        read, write, nthn = se.select(users, users, [], 0)  # timeout=0 for non-blocking poll
        for sockets in read:
            if s is sockets:
                conn, add = s.accept()
                conn.setblocking(False)
                users.append(conn)
                arr.append([])
                names.append("")
                # names.append(str(conn.recv(1024).decode()))
                # Handle new connection
            else:
                i = users.index(sockets)
                try: # Read input data
                    data = sockets.recv(4096)
                except ConnectionResetError: # Disconnected badly
                    data = b''
                except BlockingIOError: # Nothing to read
                    continue
                if data==b'': # On disconnect
                    sockets.close()
                    add_process(arr,f"{names[i]} has disconnected from the server", i)
                    users.pop(i)
                    arr.pop(i)
                    names.pop(i)
                elif names[i]=="": # On first time sending data
                    names[i] = str(data.decode(errors="replace"))
                    add_process(arr, f"{names[i]} has connected to spill the beans", -1)
                else:
                    add_process(arr, f"{names[i]}:\n{str(data.decode(errors="replace"))}", i)
        for sockets in write:
            if s is sockets:
                for txt in arr[0]:
                    print(txt)
                arr[0].clear()
            elif sockets in users:
                i = users.index(sockets)
                try:
                    for j in range(len(arr[i])):
                        txt = arr[i][0]
                        n = sockets.send(txt.encode(errors="replace"))
                        if n<len(txt) or n==0:
                            arr[i][0] = txt[n:]
                            break
                        arr[i].pop(0)
                        
                except BlockingIOError:
                    continue
                except OSError:
                    sockets.close()
                    add_process(arr,f"{names[i]} has disconnected from the server", i)
                    users.pop(i)
                    arr.pop(i)
                    names.pop(i)
