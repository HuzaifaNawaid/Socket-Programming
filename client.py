import socket
import json

HOST, PORT = '127.0.0.1', 8888


def send_message(message):
    try:
        with socket.create_connection((HOST, PORT), timeout=5) as client:
            client.sendall((json.dumps(message) + '\n').encode('utf-8'))
            with client.makefile('r', encoding='utf-8') as reader:
                response = reader.readline()
            return json.loads(response) if response else 'Server returned no response.'
    except ConnectionRefusedError:
        return 'Unable to connect to server. Please start server.py first.'
    except (OSError, ValueError) as error:
        return f'Connection error: {error}'
