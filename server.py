import socket
import threading
import json

HOST, PORT = '127.0.0.1', 8888
MENU = {'espresso': 350, 'latte': 500, 'cappuccino': 450, 'mocha': 550, 'americano': 300}
lock = threading.Lock()
order_count = 0


def process_message(message, address):
    global order_count
    message = message.strip().lower()
    if message in ('hi', 'hello', 'hey'):
        return "Welcome to Coffee Corner! Type 'menu' to view available coffees."
    if message == 'menu':
        return 'COFFEE MENU\n' + '\n'.join(f'{k.title()} - Rs. {v}' for k, v in MENU.items()) + '\n\nTo order, type: order latte 2'
    parts = message.split()
    if parts and parts[0] == 'order':
        if len(parts) != 3:
            return 'Invalid format. Use: order latte 2'
        coffee = parts[1]
        if coffee not in MENU:
            return "Coffee not available. Type 'menu'."
        try:
            quantity = int(parts[2])
        except ValueError:
            return 'Please enter a valid quantity.'
        if quantity <= 0:
            return 'Quantity must be greater than zero.'
        total = MENU[coffee] * quantity
        with lock:
            order_count += 1
            order_id = order_count
            print(f'\n=============================================\nNEW ORDER #{order_id:03d}\n=============================================\nClient   : {address}\nCoffee   : {coffee.title()}\nQuantity : {quantity}\nTotal    : Rs. {total}\nStatus   : Confirmed\n=============================================', flush=True)
        return f'Order #{order_id:03d} Confirmed!\nCoffee: {coffee.title()}\nQuantity: {quantity}\nTotal: Rs. {total}\nThank you for your order!'
    if message in ('bye', 'exit'):
        return 'Thank you for visiting Coffee Corner!'
    return "Sorry, I did not understand.\nType 'menu' or 'order latte 2'."


def handle_client(connection, address):
    print(f'[CONNECTED] {address}', flush=True)
    try:
        with connection:
            connection.settimeout(10)
            with connection.makefile('r', encoding='utf-8') as reader:
                line = reader.readline(8192)
                if line:
                    message = json.loads(line)
                    print(f'[MESSAGE] {address}: {message}', flush=True)
                    response = process_message(message, address)
                    connection.sendall((json.dumps(response) + '\n').encode('utf-8'))
    except (OSError, ValueError, AttributeError) as error:
        print(f'[ERROR] {error}', flush=True)
    finally:
        print(f'[DISCONNECTED] {address}', flush=True)


def start_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((HOST, PORT))
        server.listen()
        print(f'=============================================\n        COFFEE SHOP TCP SERVER\n=============================================\nHost   : {HOST}\nPort   : {PORT}\nStatus : Running\nWaiting for customer orders...\n=============================================', flush=True)
        while True:
            connection, address = server.accept()
            threading.Thread(target=handle_client, args=(connection, address), daemon=True).start()


if __name__ == '__main__':
    try:
        start_server()
    except KeyboardInterrupt:
        print('\nServer stopped.')
