
# 🖼️ Slideshow Web App with Admin Panel

This is a simple Flask-based web application that allows uploading and displaying **images, videos, GIFs, and formatted text** as a fullscreen slideshow. It includes an **admin interface** for managing content.

---

## 🚀 Features

- ✅ Fullscreen responsive slideshow (`index.html`)
- ⌛ 10s display for images/text, videos play until finished
- ⏱ Countdown timer for current slide and page reload
- 🔄 Automatic page refresh every 30 minutes
- 🖤 Dark-themed Admin Panel (`/admin`)
- 📝 Upload formatted text with [Quill.js](https://quilljs.com)
- 📸 Upload multiple images/videos
- ❌ Delete media and text from admin
- 💾 Texts stored in `texty.json`
- 🔐 Flask backend with `/files`, `/upload`, `/delete` endpoints

---

## 📁 Project Structure

```
project/
│
├── app.py                 # Flask backend
├── texty.json             # Stored formatted texts (created automatically)
│
├── templates/
│   ├── index.html         # Slideshow viewer
│   └── admin.html         # Admin panel
│
├── static/
│   └── files/             # Uploaded media (images, videos)
```

---

## ⚙️ Setup Instructions

### 1. Clone or Download

```bash
git clone <your-repo-url>
cd project
```

### 2. Create virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install flask
```

### 4. Run the app

```bash
python app.py
```

Then open in your browser:

- [http://localhost:5000/](http://localhost:5000/) → slideshow
- [http://localhost:5000/admin](http://localhost:5000/admin) → admin panel

---

## 🔧 Configuration

If you're deploying to a server, you can modify `app.py`:

```python
app.run(host='0.0.0.0', port=5000, debug=False)
```

Make sure your firewall allows the port.

---

## 🔐 Optional Improvements

- Add password protection for `/admin`
- Store metadata (title, author, time)
- Convert to database (SQLite or PostgreSQL)
- Add drag & drop or image previews

---

## 📸 Supported Formats

- Images: `.jpg`, `.jpeg`, `.png`, `.gif`, `.webp`
- Videos: `.mp4`, `.webm`, `.ogg`
- Text: HTML formatted using Quill.js

---

## 📃 License

MIT License – feel free to modify and use!

---

## 👨‍💻 Authors

Made with ❤️ using Flask, HTML, JS and Bootstrap.
