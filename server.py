import socket
import threading
import sys

HOST = '127.0.0.1'
PORT = 65400

def handle_client(client_socket, client_address):
    """Handle incoming client connection"""
    try:
        while True:
            try:
                data = client_socket.recv(1024)
                if data:
                    message = data.decode('utf-8')
                    print(f"[Received]: {message}")
                else:
                    break
            except Exception as e:
                print(f"Error receiving data: {e}")
                break
    except KeyboardInterrupt:
        pass
    finally:
        client_socket.close()
        print(f"Connection closed by client.")

def start_server():
    """Start TCP server"""
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    try:
        server_socket.bind((HOST, PORT))
        server_socket.listen(1)
        print(f"Listening on {HOST}:{PORT}")

        while True:
            try:
                client_socket, client_address = server_socket.accept()
                print(f"Connected to {client_address}")

                # Handle client in a separate thread for simultaneous communication
                client_thread = threading.Thread(target=handle_client, args=(client_socket, client_address))
                client_thread.daemon = True
                client_thread.start()

                # Main thread can also send messages
                threading.Thread(target=send_messages, args=(client_socket, client_address), daemon=True).start()

            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"Error: {e}")
                break
    except KeyboardInterrupt:
        print("\nServer shutting down...")
    finally:
        server_socket.close()
        print("Server socket closed.")

def send_messages(client_socket, client_address):
    """Send messages to client"""
    try:
        while True:
            message = input()
            if message:
                client_socket.sendall(message.encode('utf-8'))
                print(f"[Sent]: {message}")
    except:
        pass

if __name__ == "__main__":
    start_server()
