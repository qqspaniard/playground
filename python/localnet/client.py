import socket
import time

def start_client():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        client_socket.connect(('127.0.0.1', 5000))
        start_time = time.time()
        bytes_received = 0
        while True:
            data = client_socket.recv(4096)
            if not data:
                break
            bytes_received += len(data)

            elapsed_time = time.time() - start_time
            if elapsed_time > 5:
                mbps = (bytes_received / elapsed_time) * 8 / (1024 * 1024)
                print(f"Current bandwidth usage: {mbps:.2f} Mbps")
                start_time = time.time()
                bytes_received = 0
    except ConnectionRefusedError:
        print("Could not connect to the server. Make sure the server program is running.")
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        client_socket.close()

if __name__ == "__main__":
    start_client()
