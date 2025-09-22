import socket
import threading

def serve_client(client_socket):
    print("Client Connected!")
    data_chunk = b'A' * 1024 * 1024 # 1MB of data
    try:
        while True:
            client_socket.sendall(data_chunk)
    except (ConnectionResetError, BrokenPipeError):
        print("Client Disconnected.")
    finally:
        client_socket.close()

def start_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind(('0.0.0.0', 5000))
    server_socket.listen(5)
    print("Server listening on port 5000...")
    while True:
        client_socket, addr = server_socket.accept()
        client_handler = threading.Thread(target=serve_client, args=(client_socket,))
        client_handler.start()

if __name__ == "__main__":
    start_server()

