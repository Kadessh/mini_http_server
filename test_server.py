import socket

HOST = "127.0.0.1"
PORT = 8080

# 1. Create a socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# 2. Bind to address and port
server_socket.bind((HOST, PORT))

# 3. Listen for 1 connection
server_socket.listen(1)
print(f"Server running on {HOST}:{PORT}")

# 4. Accept a client connection
client_socket, client_address = server_socket.accept()
print(f"Connection from {client_address}")

# 5. Receive data
data = client_socket.recv(1024)
print("Received:", data.decode(errors="ignore"))

# 6. Send a response back
client_socket.sendall(b"Hello")

# 7. Close the connection
client_socket.close()
server_socket.close()
