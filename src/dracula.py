# Python 3 server example
import json
import random
from http.server import BaseHTTPRequestHandler, HTTPServer

hostName = "localhost"
serverPort = 8001
data = []

class MyServer(BaseHTTPRequestHandler):
    def do_GET(self):
        i = random.randrange(0, len(data))
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(bytes(data[i], "utf-8"))

if __name__ == "__main__":        
    webServer = HTTPServer((hostName, serverPort), MyServer)
    print("Server started http://%s:%s" % (hostName, serverPort))

    try:
        with open('../data/draculaflow.json') as f:
            data = json.load(f)
    except FileNotFoundError:
        with open('./data/draculaflow.json') as f:
            data = json.load(f)

    try:
        webServer.serve_forever()
    except KeyboardInterrupt:
        pass

    webServer.server_close()
    print("Server stopped.")
