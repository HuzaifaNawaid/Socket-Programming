# Coffee Shop Chatbot

Open this folder in VS Code. In the terminal run:

    python -m pip install -r requirements.txt
    python server.py

Keep that terminal running. Open a second terminal in the same folder:

    python -m streamlit run app.py --server.address 0.0.0.0 --server.port 8501

Open http://localhost:8501 on your laptop. Try `menu`, `order latte 2`, `order mocha 3`, `order tea 2`, and `order latte 0`.

For mobile testing, connect both devices to the same trusted Wi-Fi. Run `ipconfig` on Windows and find the Wi-Fi IPv4 address. Open http://YOUR-LAPTOP-IP:8501 on your phone. Allow Streamlit through the private-network firewall if needed. Place orders from both devices and capture the chat and server terminal screenshots.

The browser connects to Streamlit over HTTP; Streamlit connects to the TCP server on localhost:8888. Each browser has separate chat history. TCP messages use newline-delimited JSON to preserve multiline replies. Orders are logged in the terminal; IDs reset when the server restarts. Do not expose this demo to the public internet.
