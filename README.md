<p align="center">
  <img src="https://img.shields.io/badge/SelfStudy-Downloader-8b5cf6?style=for-the-badge&logo=bookstack&logoColor=white" alt="SelfStudy Downloader"/>
</p>

<h1 align="center">🦇 SelfStudy Downloader 🧛‍♂️</h1>

<p align="center">
  <b><blockquote><span style="font-family: 'Comic Sans MS', cursive; color: #8b5cf6;">Steal PDFs from SelfStudys.com instantly — no signup, no fuss. Let's get that knowledge! 😈</span></blockquote></b>
</p>

<p align="center">
  <a href="https://selfstudy-itzmepromgitman.vercel.app"><img src="https://img.shields.io/badge/Live%20Demo-Visit%20Site-06b6d4?style=flat-square&logo=vercel" alt="Live Demo"/></a>
  <img src="https://img.shields.io/badge/Python-3.9+-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/Deploy-Vercel-000?style=flat-square&logo=vercel" alt="Vercel"/>
  <img src="https://img.shields.io/github/license/itzmepromgitman/selfstudy?style=flat-square" alt="License"/>
</p>

---

## ⚡ What is this?

**SelfStudy Downloader** is a sleek web app that sneaks into [selfstudys.com](https://www.selfstudys.com)'s servers and smuggles out the direct PDF links with a single click. No more jumping through hoops, forced signups, or giving up your email address. Just paste the URL and boom — the loot is yours. 🥷

> <span style="font-style: italic; color: #a78bfa;">Built for students who just want the damn PDF without the corporate runaround! 🧨</span>

---

## 🚀 Features

| Feature | Description |
|---------|-------------|
| 🔗 **One-Click Heist** | Paste URL → Click Download → Done |
| 🧠 **Smart Extraction** | 3 fallback regex patterns to outsmart their security |
| ⚡ **Serverless API** | Vercel Python runtime with aggressive caching |
| 🌙 **Premium Dark UI** | Glassmorphism, gradients, micro-animations |
| 📱 **Responsive** | Steal PDFs on mobile, tablet, or desktop |
| 🔓 **No Traces** | No accounts, no emails, totally anonymous |

---

## 🛠️ Tech Stack

- **Frontend:** Vanilla HTML/CSS/JS (single-file, no build step)
- **Backend:** Python serverless function on Vercel
- **Styling:** Custom CSS with glassmorphism + gradient accents
- **Font:** [Inter](https://fonts.google.com/specimen/Inter) + [JetBrains Mono](https://fonts.google.com/specimen/JetBrains+Mono)

---

## 📁 Project Structure

```
selfstudy/
├── api/
│   └── extract.py        # Serverless PDF extraction API
├── index.html            # Frontend (dark-themed UI)
├── vercel.json           # Vercel routing config
├── requirements.txt      # Python dependencies
├── .gitignore
└── README.md
```

---

## 🧪 How Our Heist Works

```
User drops the selfstudys.com target URL
        │
        ▼
Frontend initiates GET /api/extract?url=<url>
        │
        ▼
API sneaks in and fetches the viewer page HTML
        │
        ▼
Extracts direct PDF URL via 3 fallback regex attacks:
  1. pdf_path: "..."       (Primary breach)
  2. downloadFile("...")   (Fallback attack)
  3. /sitepdfs/ pattern    (Last resort scrape)
        │
        ▼
Returns { pdf_url, title } → Browser seizes the PDF 💎
```

---

## 🚀 Deploy Your Own

### One-Click Deploy

[![Deploy with Vercel](https://vercel.com/button)](https://vercel.com/new/clone?repository-url=https://github.com/itzmepromgitman/selfstudy)

### Manual Deploy

```bash
# Clone the repo
git clone https://github.com/itzmepromgitman/selfstudy.git
cd selfstudy

# Install Vercel CLI (if you don't have it)
npm i -g vercel

# Deploy
vercel
```

---

## 📡 API Reference

### `GET /api/extract`

Extract the direct PDF download URL from a selfstudys.com page.

**Query Parameters:**

| Param | Type | Required | Description |
|-------|------|----------|-------------|
| `url` | string | ✅ | Full selfstudys.com URL |

**Success Response (200):**
```json
{
  "pdf_url": "https://www.selfstudys.com/sitepdfs/abc123",
  "title": "JEE Mains 2026 Shift 1 Question Paper Jan 24 with Solutions"
}
```

**Error Responses (400/500):**
*Note: Because our bot is a bit cheeky, error responses contain HTML formatted `<span style="...">` tags inside `<blockquote>` for frontend display.*
```json
{
  "error": "<blockquote><span style='font-family: Comic Sans MS; color: orange;'>[ERROR] Is that even a selfstudys.com link? Basic mistake! 🤡</span></blockquote>"
}
```

**Example:**
```bash
curl "https://your-app.vercel.app/api/extract?url=https://www.selfstudys.com/books/jee-previous-year-paper/english/year-wise/2026/jee-main-24-jan-2026-paper-shift-1/1208089"
```

---

## 🤝 Contributing

Contributions are welcome! Feel free to open issues or submit PRs.

```bash
# Fork & clone
git clone https://github.com/YOUR_USERNAME/selfstudy.git

# Make changes, then
git add .
git commit -m "feat: your awesome feature"
git push origin main
```

---

## ⚠️ Disclaimer

This tool is for **educational purposes only**. It simply automates what a user can do manually in a browser. We are not affiliated with SelfStudys.com. Please respect their terms of service.

---

## 📜 License

MIT License — do whatever you want with it.

---

<p align="center">
  Made with 💜 by <a href="https://github.com/itzmepromgitman">@itzmepromgitman</a>
</p>
