import socket, threading

SERVER_HOST = 'server'   # ต้องตรงกับชื่อ service ใน docker-compose
SERVER_PORT = 65432

def receive_messages(sock):
    while True:
        try:
            msg = sock.recv(1024).decode('utf-8')
            if not msg:
                break
            print(f"\nReceived: {msg}")
        except OSError:
            break
    print("Disconnected from server.")

def start_client():
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect((SERVER_HOST, SERVER_PORT))
    print("Connected to server.")
    threading.Thread(target=receive_messages, args=(sock,), daemon=True).start()
    while True:
        msg = input("Enter message: ")
        sock.send(msg.encode('utf-8'))

if __name__ == "__main__":
    start_client()