import socket
import argparse
import threading
from queue import Queue


parser = argparse.ArgumentParser()
parser.add_argument("-p", help="define the port scanning range")
parser.add_argument("target", help="define the target")
parser.add_argument("-t", help="define the threads")
args = parser.parse_args()

range_args = args.p.split("-")

start = int(range_args[0])

finish= int(range_args[1])

target = args.target
threads = int(args.t)
queue = Queue()

open_ports = []

def port_scan(port):
    try:

        socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        socket.create_connection((target, port))
        return True
    except:
        return False 

def fill_q(start, finish):
    for port in range(start, finish):
        queue.put(port)

def worker():
    while not queue.empty():
        port = queue.get()
        if port_scan(port):
            print(f'port {port} is open')
            open_ports.append(port)


fill_q(start, finish)

thread_list = []
for t in range(threads):
    thread= threading.Thread(target=worker)
    thread_list.append(thread)

for t in thread_list:
    t.start()

for t in thread_list:
    t.join()

print(f'the open ports are {open_ports}')