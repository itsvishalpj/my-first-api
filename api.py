from http.server import BaseHTTPRequestHandler, HTTPServer
import json

class MyHandler(BaseHTTPRequestHandler):
    
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "application/json")
        self.end_headers()
        
        data = {"message": "GET working"}
        self.wfile.write(json.dumps(data).encode())

    def do_POST(self):
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length)
        
        self.send_response(200)
        self.send_header("Content-type", "application/json")
        self.end_headers()
        
        response = {"received": post_data.decode()}
        self.wfile.write(json.dumps(response).encode())

server = HTTPServer(("0.0.0.0", 8000), MyHandler)
print("Server running...")
server.serve_forever()