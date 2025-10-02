import ssl
import socket
import os

def client():
    file_name = "testfile.txt"  # Example file to send

    # Print the current working directory
    print("Current directory:", os.getcwd())

    # Check if the file exists
    if not os.path.isfile(file_name):
        print(f"File {file_name} does not exist!")
        return
    
    try:
        # Create SSL context
        context = ssl.create_default_context(ssl.Purpose.SERVER_AUTH)
        
        # Connect to the server
        with socket.create_connection(('localhost', 65432)) as sock:
            with context.wrap_socket(sock, server_hostname='localhost') as ssock:
                print(f"Connected to the server at localhost:65432")
                
                # Send the file name to the server
                ssock.sendall(file_name.encode())
                
                # Open and send the file in chunks
                with open(file_name, 'rb') as f:
                    while chunk := f.read(1024):
                        ssock.sendall(chunk)
                
                print(f"File {file_name} sent successfully.")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    client()
