import json
import re
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from http.server import BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

def extract_pdf_url(url):
    """Extract direct PDF URL from a selfstudys.com page."""

    # URL Sanitization: strip fragments and queries
    url = url.split('#')[0].split('?')[0]

    # Normalize to viewer URL
    if "/books/" in url:
        viewer_url = url.replace("/books/", "/advance-pdf-viewer/")
    elif "/advance-pdf-viewer/" in url:
        viewer_url = url
    else:
        return None, None, "<blockquote><span style='font-family: monospace; color: orange;'>[ERROR] Is that even a selfstudys.com link? Basic mistake, human! 🙄</span></blockquote>"

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                      "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.5",
        "Referer": "https://www.selfstudys.com/",
    }

    try:
        session = requests.Session()
        retries = Retry(total=3, backoff_factor=1, status_forcelist=[500, 502, 503, 504])
        session.mount('http://', HTTPAdapter(max_retries=retries))
        session.mount('https://', HTTPAdapter(max_retries=retries))

        resp = session.get(viewer_url, headers=headers, timeout=(10, 30))
        resp.raise_for_status()
        html = resp.text
    except requests.exceptions.Timeout:
        return None, None, "<blockquote><span style='font-family: monospace; color: orange;'>[TIMEOUT] They are practically sleeping over there. Too slow! 🐢💤</span></blockquote>"
    except Exception as e:
        return None, None, f"<blockquote><span style='font-family: monospace; color: red;'>[ERROR] They blocked my entry! Curse them! 🛑 ({str(e)})</span></blockquote>"

    # Extract PDF URL with multiple patterns
    pdf_url = None

    # Pattern 1: pdf_path in API data
    match = re.search(r'pdf_path:\s*"([^"]+)"', html)
    if match:
        pdf_url = match.group(1)

    # Pattern 2: downloadFile() call
    if not pdf_url:
        match = re.search(r'downloadFile\(\s*"([^"]+)"\s*\)', html)
        if match:
            pdf_url = match.group(1)

    # Pattern 3: sitepdfs in any context
    if not pdf_url:
        match = re.search(r'(https?://[^"\']+/sitepdfs/[^"\']+)', html)
        if match:
            pdf_url = match.group(1)

    if not pdf_url:
        return None, None, "<blockquote><span style='font-family: monospace; color: red;'>[ERROR] Drat! I couldn't find the PDF URL. They must have changed the locks! 🔒</span></blockquote>"

    # Extract title
    title = "SelfStudys Document"
    title_match = re.search(r'<title>(.*?)</title>', html, re.IGNORECASE)
    if title_match:
        title = title_match.group(1).strip()
        # Clean up common suffixes
        for suffix in [" PDF Free Download", " - SelfStudys"]:
            title = title.replace(suffix, "")

    return pdf_url, title, None


class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        params = parse_qs(parsed.query)

        url = params.get("url", [None])[0]

        # CORS headers
        cors_headers = {
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Methods": "GET, OPTIONS",
            "Access-Control-Allow-Headers": "Content-Type",
        }

        if not url:
            self.send_response(400)
            self.send_header("Content-Type", "application/json")
            for k, v in cors_headers.items():
                self.send_header(k, v)
            self.end_headers()
            self.wfile.write(json.dumps({
                "error": "<blockquote><span style='font-family: Comic Sans MS; color: orange;'>Oops! Missing 'url' parameter. Try again, human! 🙄</span></blockquote>"
            }).encode())
            return

        # Validate URL
        if "selfstudys.com" not in url:
            self.send_response(400)
            self.send_header("Content-Type", "application/json")
            for k, v in cors_headers.items():
                self.send_header(k, v)
            self.end_headers()
            self.wfile.write(json.dumps({
                "error": "<blockquote><span style='font-family: Comic Sans MS; color: orange;'>[ERROR] Is that even a selfstudys.com link? Basic mistake! 🤡</span></blockquote>"
            }).encode())
            return

        pdf_url, title, error = extract_pdf_url(url)

        if error:
            self.send_response(500)
            self.send_header("Content-Type", "application/json")
            for k, v in cors_headers.items():
                self.send_header(k, v)
            self.end_headers()
            self.wfile.write(json.dumps({"error": error}).encode())
            return

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Cache-Control", "s-maxage=3600, stale-while-revalidate")
        for k, v in cors_headers.items():
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(json.dumps({
            "pdf_url": pdf_url,
            "title": title,
        }).encode())

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()
