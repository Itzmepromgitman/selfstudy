"""
SelfStudys PDF Extractor
Snatches PDFs from selfstudys.com
"""

import requests
import re
import os
import sys
import io

# Fix Windows console encoding
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')


def banner():
    print("""
    <blockquote>
    <span style="font-family: 'Comic Sans MS', cursive; color: #ff00ff; font-weight: bold;">
    ========================================
      🦇 SelfStudys PDF Snatcher v1.0 🦇
      Drop a URL, get a PDF. Let's steal some knowledge! 😈
    ========================================
    </span>
    </blockquote>
    """)


def extract_pdf(url):
    """Extracts and downloads PDF from a selfstudys.com URL."""

    # Normalize URL to viewer format
    if "/books/" in url:
        viewer_url = url.replace("/books/", "/advance-pdf-viewer/")
    elif "/advance-pdf-viewer/" in url:
        viewer_url = url
    else:
        print("  <blockquote><span style='font-family: monospace; color: red;'>[ERROR] Is that even a selfstudys.com link? Basic mistake, human! 🙄</span></blockquote>")
        return None

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                      "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.5",
        "Referer": "https://www.selfstudys.com/",
        "Connection": "keep-alive",
    }

    # Step 1: Fetch the viewer page
    print("  <blockquote><span style='font-family: cursive; color: #00ffff;'>[*] Sneaking into the viewer page... 🕵️‍♂️</span></blockquote>")
    try:
        session = requests.Session()
        resp = session.get(viewer_url, headers=headers, timeout=(10, 30))
        resp.raise_for_status()
        html = resp.text
        print(f"  <blockquote><span style='font-family: fantasy; color: #00ff00;'>[OK] Got the goods! ({len(html)} bytes of secrets) 🤫</span></blockquote>")
    except requests.exceptions.Timeout:
        print("  <blockquote><span style='font-family: monospace; color: orange;'>[TIMEOUT] They are practically sleeping over there. Too slow! 🐢💤</span></blockquote>")
        return None
    except Exception as e:
        print(f"  <blockquote><span style='font-family: monospace; color: red;'>[ERROR] They blocked my entry! Curse them! 🛑 ({e})</span></blockquote>")
        return None

    # Step 2: Extract the PDF URL
    print("  <blockquote><span style='font-family: cursive; color: #ff00ff;'>[*] Sniffing around for that sweet PDF link... 🐺</span></blockquote>")

    pdf_url = None

    # Pattern 1: pdf_path in API data
    match = re.search(r'pdf_path:\s*"([^"]+)"', html)
    if match:
        pdf_url = match.group(1)
        print(f"  <blockquote><span style='color: #00ff00;'>[FOUND] Aha! Caught it via pdf_path! Bingo! 🎯</span></blockquote>")

    # Pattern 2: downloadFile() call
    if not pdf_url:
        match = re.search(r'downloadFile\(\s*"([^"]+)"\s*\)', html)
        if match:
            pdf_url = match.group(1)
            print(f"  <blockquote><span style='color: #00ff00;'>[FOUND] Hooked it from downloadFile()! They can't hide it! 🎣</span></blockquote>")

    # Pattern 3: sitepdfs in any context
    if not pdf_url:
        match = re.search(r'(https?://[^"\']+/sitepdfs/[^"\']+)', html)
        if match:
            pdf_url = match.group(1)
            print(f"  <blockquote><span style='color: #00ff00;'>[FOUND] Sucked it right out of the sitepdfs pattern! 🧛‍♂️</span></blockquote>")

    if not pdf_url:
        print("  <blockquote><span style='font-family: monospace; color: red;'>[ERROR] Drat! I couldn't find the PDF URL. They must have changed the locks! 🔒</span></blockquote>")
        return None

    print(f"  <blockquote><span style='font-style: italic; color: #ffff00;'>[*] PDF URL isolated: {pdf_url} 😈</span></blockquote>")

    # Step 3: Determine filename
    title_match = re.search(r'<title>(.*?)</title>', html, re.IGNORECASE)
    if title_match:
        raw_title = title_match.group(1).strip()
        filename = re.sub(r'[\\/*?:"<>|]', '', raw_title).replace(' ', '_')
        filename = filename[:80] + ".pdf"
    else:
        filename = "selfstudys_stolen_document.pdf"

    print(f"  <blockquote><span style='color: #00ffff;'>[*] Saving our loot as: {filename} 💰</span></blockquote>")

    # Step 4: Download the PDF
    print("  <blockquote><span style='color: #ff00ff;'>[*] Now, we extract it completely... mwahaha! 😈</span></blockquote>")
    dl_headers = headers.copy()
    dl_headers["Referer"] = viewer_url

    try:
        pdf_resp = session.get(pdf_url, headers=dl_headers, stream=True, timeout=(10, 120))
        print(f"  <blockquote><span style='color: gray;'>[*] Server yielded with status: {pdf_resp.status_code} 🧟‍♂️</span></blockquote>")
        pdf_resp.raise_for_status()

        content_length = pdf_resp.headers.get('Content-Length')
        if content_length:
            total_size = int(content_length)
            print(f"  <blockquote><span style='color: cyan;'>[*] Payload size: {total_size / 1024 / 1024:.2f} MB of pure knowledge 📚</span></blockquote>")
        else:
            total_size = None

        downloaded = 0
        with open(filename, 'wb') as f:
            for chunk in pdf_resp.iter_content(chunk_size=65536):
                if chunk:
                    f.write(chunk)
                    downloaded += len(chunk)
                    if total_size:
                        pct = (downloaded / total_size) * 100
                        print(f"\r  [PROGRESS] {pct:.1f}%  ({downloaded//1024} KB / {total_size//1024} KB) 🦇", end='', flush=True)
                    else:
                        print(f"\r  [PROGRESS] {downloaded//1024} KB consumed... 🧛‍♂️", end='', flush=True)

        print()  # newline after progress
        final_size = os.path.getsize(filename)
        if final_size > 0:
            print(f"  <blockquote><span style='font-family: fantasy; color: #00ff00;'>[DONE] Stole {final_size / 1024:.1f} KB -> {filename} 💎</span></blockquote>")
            print(f"  <blockquote><span style='color: gray;'>[PATH] Hid it here: {os.path.abspath(filename)} 🤫</span></blockquote>")
            return filename
        else:
            print("  <blockquote><span style='color: red;'>[ERROR] Empty file! We've been duped! 😡</span></blockquote>")
            os.remove(filename)
            return None

    except requests.exceptions.Timeout:
        print("  <blockquote><span style='color: orange;'>[TIMEOUT] Our escape vehicle stalled. Download timed out. 🚲</span></blockquote>")
        return None
    except Exception as e:
        print(f"  <blockquote><span style='color: red;'>[ERROR] The heist failed mid-extraction! {e} 🧨</span></blockquote>")
        return None


if __name__ == "__main__":
    banner()

    if len(sys.argv) > 1:
        target_url = sys.argv[1]
    else:
        target_url = "https://www.selfstudys.com/books/jee-previous-year-paper/english/year-wise/2026/jee-main-24-jan-2026-paper-shift-1/1208089"
        print(f"  <blockquote><span style='color: cyan;'>[*] Too lazy to provide a URL? Fine, using my default target:</span><br/>      {target_url} 🙄</blockquote>\n")

    result = extract_pdf(target_url)

    if result:
        print("\n  <blockquote><span style='font-family: Comic Sans MS; font-weight: bold; color: #00ff00;'>[SUCCESS] Muahaha! Your PDF is secured. Go ace that exam and show them who's boss! 😈🎓✨</span></blockquote>")
    else:
        print("\n  <blockquote><span style='font-family: monospace; color: red;'>[FAILED] The mission is a bust. Fall back to manual browser extraction! abort! abort! 🚨💥</span></blockquote>")
