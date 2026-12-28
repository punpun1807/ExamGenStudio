"""Launch the local application and open its dashboard."""
import threading
import webbrowser
from urllib.request import urlopen
from urllib.error import URLError

import uvicorn

if __name__ == "__main__":
    url = "http://127.0.0.1:8765"
    try:
        with urlopen(url + "/api/overview", timeout=2) as response:
            running = response.status == 200
    except (URLError, TimeoutError, OSError):
        running = False
    if running:
        webbrowser.open(url)
    else:
        threading.Timer(2, lambda: webbrowser.open(url)).start()
        uvicorn.run("backend.main:app", host="127.0.0.1", port=8765)
