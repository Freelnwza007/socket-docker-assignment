import socket, threading

HOST, PORT = '0.0.0.0', 65432
clients = []

def broadcast(message, sender):
    for c in clients:
        if c is not sender:
            try:
                c.send(message.encode('utf-8'))
            except OSError:
                pass

def handle_client(conn, addr):
    print(f"Client {addr} connected.", flush=True)
    while True:
        try:
            msg = conn.recv(1024).decode('utf-8')
            if not msg:
                break
            print(f"Message from {addr}: {msg}", flush=True)
            broadcast(msg, conn)
        except OSError:
            break
    print(f"Client {addr} disconnected.", flush=True)
    if conn in clients:
        clients.remove(conn)
    conn.close()

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen()
    print(f"Server started on {HOST}:{PORT}", flush=True)
    while True:
        conn, addr = server.accept()
        clients.append(conn)
        threading.Thread(target=handle_client, args=(conn, addr), daemon=True).start()

if __name__ == "__main__":
    start_server()