
# 🖼️ Flask Slideshow Web App with Admin Panel

This is a Flask-based web application that runs a fullscreen slideshow displaying uploaded images, videos, and formatted text. It includes an admin panel for uploading and managing content.

---

## 🌐 Access

When the app is running, open these URLs in your browser:

- **Slideshow page:** [http://10.10.6.25:5000](http://10.10.6.25:5000)
- **Admin panel:** [http://10.10.6.25:5000/admin](http://10.10.6.25:5000/admin)

---

## 🚀 Features

- Fullscreen slideshow on `/`
- Admin interface on `/admin`
- Supports:
  - 🖼️ Images: `.jpg`, `.jpeg`, `.png`, `.gif`, `.webp`
  - 🎬 Videos: `.mp4`, `.webm`, `.ogg`
  - ✏️ Formatted text (rich HTML via Quill editor)
- Slide behavior:
  - Images/Text: shown for 10 seconds
  - Videos: play completely before advancing
- Live clock (top-left)
- Reload countdown (top-right)
- Slide countdown (bottom-right)
- Slide index + type (bottom-left)
- Auto refresh every 30 minutes

---

## 📁 Project Structure

```
slideshow_app/
│
├── app.py
├── texty.json                # Stored rich text content
│
├── static/
│   ├── css/
│   │   └── style.css         # Styling for slideshow
│   └── files/                # Uploaded media files
│
└── templates/
    ├── index.html            # Slideshow page
    └── admin.html            # Admin upload panel
```

---

## ⚙️ Installation

### 1. Clone & enter the project

```bash
git clone <repo-url>
cd slideshow_app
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

### 4. Run the Flask app

```bash
python app.py
```

---

## 🔐 Admin Panel

Open [http://10.10.6.25:5000/admin](http://10.10.6.25:5000/admin) to:

- Upload multiple images or videos
- Add formatted text
- Preview existing content
- Delete media or text

---

## 📃 License

MIT – free to use and modify.

---

## 👨‍💻 Author

Created with ❤️ using Flask, HTML, JavaScript and Bootstrap.
