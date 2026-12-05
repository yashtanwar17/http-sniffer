from http.server import BaseHTTPRequestHandler, HTTPServer
import urllib.parse

HTML_FORM = """
<!DOCTYPE html>
<html>
<head><title>CorpNet Portal (HTTP)</title></head>
<body style="font-family: sans-serif; margin: 50px;">
  <h2>Employee Login</h2>
  <form method="POST" action="/login">
    <label>Username:</label><br>
    <input type="text" name="username" required><br><br>
    <label>Password:</label><br>
    <input type="password" name="password" required><br><br>
    <button type="submit">Login</button>
  </form>
</body>
</html>
"""

class LoginHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(HTML_FORM.encode("utf-8"))

    def do_POST(self):
        content_length = int(self.headers.get("Content-Length", 0))
        post_data = self.rfile.read(content_length).decode("utf-8")
        parsed = urllib.parse.parse_qs(post_data)

        username = parsed.get("username", [""])[0]
        print(f"[Server] Received login attempt for user: {username}")

        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(f"<h3>Welcome, {username}!</h3>".encode("utf-8"))

if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 8080), LoginHandler)
    print("[*] Vulnerable HTTP server running on http://127.0.0.1:8080")
    server.serve_forever()
