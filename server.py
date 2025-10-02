import ssl
import socket

def server():
    print("Starting server...")

    # Create SSL context
    context = ssl.create_default_context(ssl.Purpose.CLIENT_AUTH)
    
    # Load SSL certificate and key
    try:
        context.load_cert_chain(certfile="server.crt", keyfile="server.key")
        print("SSL certificates loaded successfully.")
    except Exception as e:
        print(f"Error loading certificates: {e}")
        return

    # Set up the server socket
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind(('localhost', 65432))  # Listen on localhost and port 65432
        sock.listen(1)  # Max number of queued connections
        print("Server is ready to accept connections...")

        # Wrap the socket with SSL
        with context.wrap_socket(sock, server_side=True) as ssock:
            conn, addr = ssock.accept()  # Accept incoming connection
            print(f"Connection established with {addr}")
            
            with conn:
                # Receive the file name
                file_name = conn.recv(1024).decode()
                print(f"Receiving file: {file_name}")
                
                # Save the received file
                with open(f"received_{file_name}", 'wb') as f:
                    while True:
                        data = conn.recv(1024)
                        if not data:
                            break
                        f.write(data)  # Write the received data to the file
                print(f"File {file_name} received successfully.")

if __name__ == "__main__":
    server()
