import socket

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
s.bind(('0.0.0.0', 12345))
s.listen(5)
print("Socket server is running and waiting for connections...", flush=True)

while True:
    conn, addr = s.accept()
    with conn:
        data = conn.recv(1024).decode('utf-8', errors='replace')
        print(f"Received from {addr}: {data}", flush=True)
        conn.sendall(f"Echo: {data}".encode('utf-8'))