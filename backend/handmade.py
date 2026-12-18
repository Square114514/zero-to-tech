import json
from http.server import BaseHTTPRequestHandler, HTTPServer

profile = {
    "heroTitle": "floptropica",
    "heroSubtitle": "smack my ass like a drum",
}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        print(self.headers)
        print(self.client_address)
        if self.path == "/api/profile":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            body = json.dumps(
                profile, ensure_ascii=False
            )  # ensure_ascii=False：让中文原样输出
            self.wfile.write(body.encode("utf-8"))
        else:
            self.send_response(404)
            self.end_headers()


print("后端已启动：http://localhost:8000/api/profile")
HTTPServer(("", 8000), Handler).serve_forever()
