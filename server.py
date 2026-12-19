import http.server
import socketserver

PORT = 8080
with socketserver.TCPServer(("", PORT), http.server.SimpleHTTPRequestHandler) as server:
    print(f"Сервер запущен на порту {PORT}", flush=True)
    server.serve_forever()
