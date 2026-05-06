import os
import webbrowser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

PORT = 8000
WEB_DIR = os.path.dirname(__file__)
os.chdir(WEB_DIR)

if __name__ == '__main__':
    url = f'http://localhost:{PORT}/index.html'
    print(f'Serving Water Intake Tracker at {url}')
    print('Press Ctrl+C to stop.')
    webbrowser.open(url)

    with ThreadingHTTPServer(('', PORT), SimpleHTTPRequestHandler) as httpd:
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print('\nServer stopped.')
