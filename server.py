import multiprocessing as mp
import socket as so
import select as se

# server is your listening socket

numAllowedUsers = 10
def add_process(qlist: list[mp.Queue], text: str, id: int):
    for i in range(len(qlist)):
        if i!=id-1:
            qlist[i].put(text)

def retrieve(q: mp.Queue):
    while q.qsize()>0:
        print(q.get())

def childprocess(qlist: list[mp.Queue], id: int): # Responding back and forth with adding
    # Seen: Talk to other processes, when all processes have seen a text remove it from seen and q
    # q: Every process will upload texts here to be seen
    # id: user Number to keep track
    # start
    q = qlist[id-1]
    add_process(qlist,f"Blah {id}", id)
    for i in range(20000000):
        x=2
    retrieve(q)
    

def addingProcess(qlsit: list[mp.Queue]):
    print("Server open to clients")
    s = so.socket()
    port = 12345
    s.bind(('',port))
    s.listen(numAllowedUsers)
    readable, _, _ = se.select([s], [], [], 0)  # timeout=0 for non-blocking poll
    if s in readable:
        conn, addr = s.accept()
        # Handle new connection

class AllNumsClass:
    def __init__(self):
        self.queue = mp.Queue()
    def get_queue(self):
        return self.queue

if __name__ == '__main__':
    
    allPQ = AllNumsClass()

    arr = [] # Texts
    for i in range(numAllowedUsers):
        arr.append(AllNumsClass().get_queue())

    processes = []
    for i in range(numAllowedUsers):
        p = mp.Process(target=childprocess, args=(arr, i+1))
        processes.append(p)
        p.start()

    # Main process starts here

    addingProcess(arr)
