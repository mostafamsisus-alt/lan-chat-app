import os
import socket
import threading

# Listen on all network interfaces and use a default port of 5000.
HOST = "0.0.0.0"
PORT = int(os.environ.get("PORT", "5000"))

# Store connected clients as {username: client_socket}.
# We use a lock so multiple threads can safely update the dictionary.
clients = {}
clients_lock = threading.Lock()


def remove_client(client_socket):
    """Remove a client from the shared list and close the socket safely."""
    with clients_lock:
        for username, sock in list(clients.items()):
            if sock == client_socket:
                del clients[username]
                break

    try:
        client_socket.close()
    except OSError:
        pass


def broadcast(message):
    """Send a message to every connected client."""
    with clients_lock:
        connected_clients = list(clients.items())

    for username, client_socket in connected_clients:
        try:
            client_socket.sendall(message.encode("utf-8"))
        except (BrokenPipeError, ConnectionResetError, OSError):
            # If a client has disconnected, remove it and move on.
            remove_client(client_socket)


def handle_client(client_socket, client_address):
    """Handle all messages for one connected client."""
    username = None

    try:
        # The first message from the client should be their username.
        username = client_socket.recv(1024).decode("utf-8").strip()

        if not username:
            username = f"Guest-{client_address[1]}"

        with clients_lock:
            clients[username] = client_socket

        welcome_message = f"Server: Welcome {username}! Type a message to chat.\n"
        client_socket.sendall(welcome_message.encode("utf-8"))

        join_message = f"Server: {username} joined the chat.\n"
        broadcast(join_message)

        while True:
            message = client_socket.recv(1024)
            if not message:
                break

            text = message.decode("utf-8").strip()
            if not text:
                continue

            full_message = f"{username}: {text}\n"
            broadcast(full_message)

    except (ConnectionResetError, BrokenPipeError, OSError):
        # A disconnect or broken pipe is expected sometimes.
        pass
    finally:
        if username:
            remove_client(client_socket)
            leave_message = f"Server: {username} left the chat.\n"
            broadcast(leave_message)


def main():
    """Start the chat server and accept new client connections."""
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen(5)

    print(f"Server listening on {HOST}:{PORT}")

    try:
        while True:
            client_socket, client_address = server.accept()
            print(f"Connected by {client_address}")

            # Each client gets its own thread so many people can chat together.
            thread = threading.Thread(
                target=handle_client,
                args=(client_socket, client_address),
                daemon=True,
            )
            thread.start()
    except KeyboardInterrupt:
        print("\nServer is shutting down.")
    finally:
        server.close()


if __name__ == "__main__":
    main()
