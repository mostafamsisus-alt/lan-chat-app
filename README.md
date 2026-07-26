#LAN Chat Application

A real-time multi-user text chat application built with Python using a server-client architecture and TCP sockets.

## Features

- Real-time messaging between multiple users
- Multi-user communication over a local area network (LAN)
- Username-based chat
- TCP socket communication
- Threading to handle multiple clients
- Server broadcasts messages to connected clients
- Safe client disconnection handling

## Requirements

- Python 3
- Two or more computers connected to the same local network

## How to Run

### 1. Start the Server

Open a terminal in the project folder and run:

```bash
python server.py

The server listens on port 5000.

2. Find the Server IP Address

On Windows, run:

ipconfig

Find the IPv4 Address of the computer running the server.

Example:

192.168.1.10
3. Connect a Client

On the same computer:

python client.py 127.0.0.1 5000

On another computer connected to the same LAN:

python client.py 192.168.1.10 5000

Replace 192.168.1.10 with the actual IP address of the server computer.

How the Application Works

The server creates a TCP socket and listens for incoming client connections.

When a client connects, the server creates a separate thread to handle that client. The client first sends a username to the server.

After that, the client can send chat messages. The server receives each message, adds the sender's username, and broadcasts the message to all connected clients.

The client also uses a separate receiving thread. This allows it to receive messages while the user is typing.

Network Architecture
Client 1 ─────┐
              │
Client 2 ───> Server ───> Broadcasts messages
              │
Client 3 ─────┘
Socket and Message Routing

The application uses TCP sockets for reliable communication.

The server binds to:

0.0.0.0:5000

This allows it to listen for connections on all network interfaces.

Each client connects to the server using the server's IP address and port 5000.

When a message arrives:

The client sends the message through its TCP socket.
The server receives the message.
The server identifies the sender using the stored username.
The server broadcasts the message to all connected clients.
Technologies
Python
TCP Sockets
Threading
Client-Server Architecture
Local Area Network (LAN)
