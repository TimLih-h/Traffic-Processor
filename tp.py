#!/usr/bin/env python3
import json
import random
import time
import threading
import socket
from http.server import HTTPServer, BaseHTTPRequestHandler
import requests

SERVER_URL = "http://<SERVER_IP_HERE>:8000/packets"   
TP_HOST = "0.0.0.0"                            
TP_PORT = 8081

class PingHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/ping':
            self.send_response(200)
            self.send_header('Content-type', 'text/plain')
            self.end_headers()
            self.wfile.write(b'TP online')
        else:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b'Not found')
    

def do_analysis():
    while True:
        data = {
            "in_packets": random.randint(100, 5000),
            "out_packets": random.randint(100, 5000)
        }
        try:
            resp = requests.post(SERVER_URL, json=data, timeout=2)
            print(f"[Stats] Sent {data}, the reply {resp.status_code}")
        except Exception as e:
            print(f"[Stats] Error: {e}")
        time.sleep(1)

def start():
    server = HTTPServer((TP_HOST, TP_PORT), PingHandler)
    print(f"HTTP ping server listening on port {TP_PORT}")
    server.serve_forever()

if __name__ == "__main__":
    if "<SERVER_IP_HERE>" in SERVER_URL:
        print("ERROR: Set the server's IP in tp.py")
        exit(1)
    http_thread = threading.Thread(target=start, daemon=True)
    http_thread.start()
    do_analysis()
