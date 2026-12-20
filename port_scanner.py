import socket
import threading

target = "127.0.0.1"
threads=[]
port =135

def scan_port(port):
    s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    s.settimeout(0.5)

    result=s.connect_ex((target,port))
    if result == 0:
        print("Port",port,"is open")
    s.close()

for port in range(1, 1025):
    t = threading.Thread(target=scan_port, args=(port,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()