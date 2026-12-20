import socket
import threading

target = input("Enter target IP: ")
start_port=int(input("Start port: "))
end_port=int(input("End port: "))
threads=[]
#port =135

def scan_port(port):
    s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    s.settimeout(0.5)

    result=s.connect_ex((target,port))

    if result == 0:
        print("Port", port, "is open")
        try:
            s.send(b"Hello\r\n")
            banner=s.recv(1024).decode().strip()
            print(" Banner:",banner)
        except:
            pass
    s.close()

for port in range(start_port, end_port+1):
    t = threading.Thread(target=scan_port, args=(port,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()