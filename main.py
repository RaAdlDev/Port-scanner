import socket
import argparse


parser = argparse.ArgumentParser()
parser.add_argument("-p", help="define the port scanning range")
parser.add_argument("target", help="define the target")
args = parser.parse_args()

range_args = args.p.split("-")
start = int(range_args[0])

finish= int(range_args[1])

target = args.target

def port_scan(port):
    try:

        socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        socket.create_connection((target, port))
        return True
    except:
        return False 


for port in range(start, finish):
    result = port_scan(port)
    if result:
        print(port)
    else:
        print("closed: ", port)