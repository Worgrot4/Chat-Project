import multiprocessing as mp
import socket as so

numAllowedUsers = 10
def add_process(q: mp.Queue, text: str):
    q.put(str)
def childprocess(queue: mp.Queue, id: int, start: int): # Responding back and forth with adding
    x=2

def mainprocess():
    print("Server starting up")

    return 1

def addingProcess(users:mp.Queue, q: mp.Queue):
    print("Server open to clients")
    s = so.socket()
    port = 12345
    s.bind(('',port))
    s.listen(5)
    s.close()
    return 1

class AllNumsClass:
    def __init__(self):
        self.queue = mp.Queue()
    def get_queue(self):
        return self.queue

if __name__ == '__main__':
    
    allPQ = AllNumsClass()
    queue = allPQ.get_queue()

    processes = []
    for i in range(numAllowedUsers):
        p = mp.Process(target=childprocess, args=(queue, i+1,0))
        processes.append(p)
        p.start()

    # Main processes split here
    outPQ = AllNumsClass()
    users = outPQ.get_queue()

    p = mp.Process(target=addingProcess, args=(users,queue))
    p.start()
    mainprocess()
