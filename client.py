import socket
import threading
import sys

HOST = '127.0.0.1'
PORT = 65400

def receive_messages(client_socket):
    """Receive messages from server"""
    try:
        while True:
            data = client_socket.recv(1024)
            if data:
                message = data.decode('utf-8')
                print(f"[Received]: {message}")
            else:
                break
    except:
        pass

def start_client():
    """Start TCP client"""
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        client_socket.connect((HOST, PORT))
        print(f"Connected to server at {HOST}:{PORT}")

        # Start receiving thread
        receive_thread = threading.Thread(target=receive_messages, args=(client_socket,), daemon=True)
        receive_thread.start()

        # Send messages from main thread
        while True:
            try:
                message = input()
                if message:
                    client_socket.sendall(message.encode('utf-8'))
                    print(f"[Sent]: {message}")
            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"Error: {e}")
                break

    except ConnectionRefusedError:
        print(f"Could not connect to server at {HOST}:{PORT}")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        client_socket.close()
        print("Connection closed.")

if __name__ == "__main__":
    start_client()
