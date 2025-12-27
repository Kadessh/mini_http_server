import socket
import os
from datetime import datetime
import config
import threading

def log_request(method: str, path: str, status_code: int) -> None:
    """Append a simple log entry to the log file."""
    os.makedirs(os.path.dirname(config.LOG_FILE), exist_ok=True)
    line = f"{datetime.now().isoformat()} {method} {path} {status_code}\n"
    with open(config.LOG_FILE, "a", encoding="utf-8") as f:
        f.write(line)

def build_http_response(status_code:int, body: bytes, content_type: str = "text/html") -> bytes:
    """Build a simple HTTP response."""
    reason = {
        200: "OK",
        404: "Not Found",
        500: "Internal Server Error",
    }.get(status_code, "OK")

    headers = [
        f"HTTP/1.1 {status_code} {reason}",
        f"Content-Length:{len(body)}",
        f"Content-Type: {content_type}",
        "Connection: close",
        "",
        ""
    ]
    header_bytes = "\r\n".join(headers).encode("utf-8")
    return header_bytes + body

def get_content_type(path: str) -> str:
    """Very simple content type detection."""
    if path.endswith(".html"):
        return "text/html"
    elif path.endswith(".css"):
        return "text/css"
    elif path.endswith(".js"):
        return "application/javascript"
    elif path.endswith(".jpg") or path.endswith(".jpeg"):
        return "image/jpeg"
    elif path.endswith(".png"):
        return "image/png"
    return "application/octet-stream"

def handle_client_connection(client_socket: socket.socket) -> None:
    try: # reads the raw http request
        raw_request = client_socket.recv(4096)
        if not raw_request:
            return
        
        try: #decode for parsing
            request_text = raw_request.decode("utf-8")
        except UnicodeDecodeError:
            return
        
        # split into lines and extract the request line.
        lines = request_text.split("\r\n")
        request_line = lines[0]
        parts = request_line.split(" ")
        if len(parts) != 3:
            body = b"<h1>400 Bad Request</h1>"
            response = build_http_response(400, body)
            client_socket.sendall(response)
            return
        method, path, http_version = parts

        if method != "GET":
            body = b"<h1>405 Method Not Allowed</h1>"
            response = build_http_response(405, body)
            client_socket.sendall(response)
            log_request(method, path, 405)
            return
        
        # map "/" to "/index.html"
        if path == "/":
            path = "/index.html"

        # build absolute file path
        safe_path = path.lstrip("/") # removes the leading /
        file_path = os.path.join(config.WEB_ROOT,safe_path)

        # check if path is a directory and show an index of files.
        if os.path.isdir(file_path):
            items = os.listdir(file_path)
            list_items = ""
            for name in items:
                # append name to current path
                item_url = path.rstrip("/") + "/" + name
                list_items += f'<li><a href="{item_url}">{name}</a></li>\n'

            html = f"""<!DOCTYPE html>
<html>
<head>
  <meta charset="utf-8">
  <title>Index of {path}</title>
</head>
<body>
  <h1>Index of {path}</h1>
  <ul>
    {list_items}
  </ul>
</body>
</html>
"""
            body = html.encode("utf-8")
            response = build_http_response(200, body, "text/html")
            client_socket.sendall(response)
            log_request(method, path, 200)
            return

        # try to open and read the file
        if not os.path.isfile(file_path):
            not_found_path = os.path.join(config.WEB_ROOT, "404.html")
            if os.path.isfile(not_found_path):
                with open(not_found_path, "rb") as f:
                    body = f.read()
            else:
                body = b"<h1>404 Not Found</h1>"
            response = build_http_response(404, body, "text/html")
            client_socket.sendall(response)
            log_request(method, path, 404)
            return

        # read the file content
        with open(file_path, "rb") as f:
            body = f.read()

        content_type = get_content_type(file_path)
        response = build_http_response(200, body, content_type)
        client_socket.sendall(response)
        log_request(method, path, 200)

    except Exception as e:
        print("Error handling request:", e)
        try:
            body = b"<h1>500 Internal Server Error</h1>"
            response = build_http_response(500, body)
            client_socket.sendall(response)
        except Exception:
            pass
    finally:
        client_socket.close()

def run_server() -> None:
    # create socket
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        # reuse address
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        # bind to host and port
        server_socket.bind((config.HOST, config.PORT))
        #listen for connections
        server_socket.listen(5)
        print(f"Serving HTTP on {config.HOST}:{config.PORT} ...")
        while True:
            # accept a client connection
            client_socket, client_addr = server_socket.accept()
            print(f"Connection from {client_addr}")
            # start a new thread to handle the client
            thread = threading.Thread(target=handle_client_connection, args=(client_socket,), daemon=True)
            thread.start()

if __name__ == "__main__":
    run_server() 