    Mini HTTP Server (Python)

A lightweight HTTP server built from scratch using Python sockets

     Overview

This project is a custom-built HTTP server implemented in pure Python using raw sockets, without relying on high-level web frameworks like Flask or Django. The goal of this project is to gain a deep understanding of:
    - How HTTP works at the protocol level
    - How web servers handle client connections
    - File serving, request parsing, and response construction
    - Core networking and security concepts
This project serves as Project 1 in my cybersecurity-focused learning roadmap and lays the groundwork for later projects such as packet sniffers, intrusion detection systems, and secure servers.

  Features
- TCP socket–based server
    - Uses Python’s socket module
    - Manually accepts and handles client connections

- HTTP request parsing
    - Parses the HTTP request line (GET /path HTTP/1.1)
    - Supports basic HTTP/1.1 behavior

- Static file serving
    - Serves HTML, CSS, JavaScript, and image files
    - Files are served from a dedicated www/ directory

- Proper HTTP responses
    - Returns correct status codes:
        . 200 OK
        . 404 Not Found
        . 405 Method Not Allowed
        . 500 Internal Server Error
Includes appropriate headers (Content-Length, Content-Type, etc.)

- Multi-threaded request handling
    - Each client connection is handled in its own thread
    - Allows multiple clients to connect concurrently

- Custom 404 page
    - Serves a 404.html file when a resource is not found

- Request logging
    - Logs every request with timestamp, path, and status code
    - Useful for monitoring and security analysis

- Directory indexing
    - Automatically generates an HTML index page when a directory is requested
    - Similar to Apache/Nginx directory listings

     Technologies Used
- Python 3
- socket (low-level networking)
- threading
- OS filesystem APIs
- macOS / Linux compatible

     Project Structure

mini_http_server/
│
├── server.py           # main HTTP server implementation
├── config.py           # server configuration
├── logs/
│   └── access.log      # request logs
├── www/
│   ├── index.html      # default home page
│   ├── 404.html        # custom 404 page
│   ├── style.css       # optional CSS
│   ├── script.js       # optional JS
│   └── files/          # example directory for indexing
└── README.md


     Configuration
Server settings are defined in config.py:
    . HOST = "127.0.0.1"
    . PORT = 8080
    . WEB_ROOT = "www"
    . LOG_FILE = "logs/access.log"

    How to Run
1. Clone the repository
    git clone https://github.com/<your-username>/mini_http_server.git
    cd mini_http_server

2. Run the server
    python3 server.py
    You should see:
        Serving HTTP on 127.0.0.1:8080 ...

     Usage
Open a web browser and visit:
    - http://127.0.0.1:8080/

Try:
    /index.html
    /style.css
    /does-not-exist.html
    /files/ (directory listing)

     Logging
Each request is logged to logs/access.log in the following format:
    - 2025-01-12T15:04:21 GET /index.html 200
    - 2025-01-12T15:04:25 GET /does-not-exist.html 404
This mimics real-world web server logging and is useful for:
    - Monitoring traffic
    - Detecting anomalies
    - Security analysis

     How It Works (High-Level)
- The server creates a TCP socket and listens on a specified port
- Incoming connections are accepted
- Each connection is handled in a separate thread
- The HTTP request is parsed manually
- Requested files are mapped to the filesystem
- An HTTP response is constructed and returned
- The request is logged and the connection is closed

     Cybersecurity Relevance
This project demonstrates core skills required in cybersecurity:
    . Understanding how HTTP traffic is structured
    . Knowing how servers parse and respond to requests
    . Exposure to common misconfiguration risks
    . Foundation for:
        - Secure web servers
        - Intrusion detection systems
        - Traffic analysis tools
        - Web vulnerability testing
By building the server manually, this project avoids abstraction and focuses on protocol-level understanding, which is critical for security work.

     Future Improvements
Planned enhancements include:
 - Support for POST requests
 - HTTPS (TLS) support
 - Rate limiting / DoS protection
 - Access control rules
 - MIME type auto-detection
 - Improved error handling
 - Security hardening

     Author
Kadesh Folusho Yahaya
Email: <kadeshyahaya@gmail.com>
GitHub: <https://github.com/Kadessh>
