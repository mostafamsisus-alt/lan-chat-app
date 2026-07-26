import argparse
import socket
import sys
import threading


def parse_args():
    """Read the server address and port from the command line."""
    parser = argparse.ArgumentParser(description="Simple LAN chat client")
    parser.add_argument("host", help="IP address of the chat server")
    parser.add_argument("port", type=int, help="Port number of the chat server")
    return parser.parse_args()


def receive_messages(client_socket):
    """Listen for messages from the server and print them."""
    while True:
        try:
            message = client_socket.recv(1024).decode("utf-8")
            if not message:
                print("\nDisconnected from server.")
                break
            print(message, end="")
        except (ConnectionResetError, OSError):
            print("\nConnection closed.")
            break


def main():
    """Connect to the chat server, send messages, and receive replies."""
    args = parse_args()

    try:
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client_socket.connect((args.host, args.port))
    except ConnectionRefusedError:
        print("Could not connect to the server. Make sure the server is running.")
        sys.exit(1)

    username = input("Enter your username: ").strip()
    if not username:
        username = "Guest"

    # The server expects the first message from the client to be the username.
    client_socket.sendall(username.encode("utf-8"))

    # Use a separate thread so incoming messages can be received while the user types.
    receive_thread = threading.Thread(
        target=receive_messages,
        args=(client_socket,),
        daemon=True,
    )
    receive_thread.start()

    print("Connected! Type a message and press Enter. Type 'quit' to leave.\n")

    while True:
        try:
            message = input()
        except EOFError:
            break

        if message.strip().lower() == "quit":
            break

        if message:
            client_socket.sendall(message.encode("utf-8"))

    client_socket.close()
    print("Disconnected.")


if __name__ == "__main__":
    main()
