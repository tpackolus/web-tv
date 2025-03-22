
# 🖼️ Slideshow Web App (Flask)

This is a Flask-based web application that runs a fullscreen slideshow displaying uploaded images, videos, and formatted text.

---

## 🌐 Access

Once the server is running, visit:

**[http://10.10.6.25](http://10.10.6.25)**  
(*no port needed if using NGINX reverse proxy*)

---

## 🚀 Features

- Fullscreen slideshow at `/`
- Upload via admin panel at `/admin`
- Shows:
  - 🖼️ Images (`.jpg`, `.png`, `.gif`, `.webp`)
  - 🎬 Videos (`.mp4`, `.webm`, `.ogg`)
  - ✏️ Rich text content
- Slide duration:
  - Images/Text: 10s
  - Videos: plays full length
- Countdown to next slide
- Auto page refresh every 30 minutes
- Displays:
  - current time/date (top-left)
  - slide counter (bottom-left)
  - content type (bottom-left)
  - time to reload (top-right)
  - time to next slide (bottom-right)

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
│   │   └── style.css         # Styling
│   └── files/                # Uploaded media
│
└── templates/
    └── index.html            # Main slideshow page
```

---

## ⚙️ Installation

### 1. Clone & enter project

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

### 4. Run Flask app

```bash
python app.py
```

> Visit [http://10.10.6.25:5000](http://10.10.6.25:5000) or set up NGINX to serve it on port 80.

---

## ✅ Optional: Use NGINX to remove :5000

Set up NGINX reverse proxy to map `http://10.10.6.25` to `http://localhost:5000`.

---

## 📃 License

MIT – free to use and modify.

---

## 👨‍💻 Author

Created with ❤️ for internal slideshow use over LAN.
