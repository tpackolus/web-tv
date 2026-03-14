from flask import Flask, render_template, request, jsonify
import os
import json
import uuid
from werkzeug.utils import secure_filename

app = Flask(__name__)

UPLOAD_FOLDER = os.path.join('static', 'files')
TEXT_STORAGE = 'texty.json'
DURATION_STORAGE = 'durations.json'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp', 'mp4', 'webm', 'ogg'}

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 200 * 1024 * 1024  # 200 MB limit

# Load and save durations
def load_durations():
    if os.path.exists(DURATION_STORAGE):
        with open(DURATION_STORAGE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}

def save_durations(data):
    with open(DURATION_STORAGE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

FILE_DURATIONS = load_durations()

def load_texts():
    if os.path.exists(TEXT_STORAGE):
        with open(TEXT_STORAGE, 'r', encoding='utf-8') as f:
            items = json.load(f)
            for item in items:
                if "id" not in item:
                    item["id"] = str(uuid.uuid4())
            return items
    return []

TEXT_ITEMS = load_texts()

def save_texts():
    with open(TEXT_STORAGE, 'w', encoding='utf-8') as f:
        json.dump(TEXT_ITEMS, f, ensure_ascii=False, indent=2)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/admin')
def admin():
    return render_template('admin.html')

@app.route('/files')
def list_files():
    result = list(TEXT_ITEMS)
    for fname in os.listdir(UPLOAD_FOLDER):
        if allowed_file(fname):
            ext = fname.rsplit('.', 1)[1].lower()
            typ = 'video' if ext in ['mp4', 'webm', 'ogg'] else 'image'
            result.append({
                "type": typ,
                "data": f"/static/files/{fname}",
                "duration": FILE_DURATIONS.get(fname)
            })
    return jsonify(result)

@app.route('/upload', methods=['POST'])
def upload():
    uploaded_files = request.files.getlist("files[]")
    durations = request.form.getlist("durations[]")
    texts = request.form.getlist("texts[]")
    text_durations = request.form.getlist("text_durations[]")
    saved_items = []

    for index, file in enumerate(uploaded_files):
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)

            ext = filename.rsplit('.', 1)[1].lower()
            filetype = 'video' if ext in ['mp4', 'webm', 'ogg'] else 'image'

            if filetype == 'image' and index < len(durations):
                FILE_DURATIONS[filename] = int(durations[index])

            item = {
                "type": filetype,
                "data": f"/static/files/{filename}",
                "duration": FILE_DURATIONS.get(filename)
            }
            saved_items.append(item)

    for i, text in enumerate(texts):
        if text.strip():
            try:
                duration = int(text_durations[i]) if i < len(text_durations) else 10
            except (ValueError, IndexError):
                duration = 10
            text_item = {
                "id": str(uuid.uuid4()),
                "type": "text",
                "data": text.strip(),
                "duration": duration
            }
            TEXT_ITEMS.append(text_item)
            saved_items.append(text_item)

    save_texts()
    save_durations(FILE_DURATIONS)
    return jsonify(saved_items)

@app.route('/update-duration', methods=['POST'])
def update_duration():
    data = request.json
    duration = data.get("duration")

    filename = data.get("filename")
    if filename and isinstance(duration, int):
        FILE_DURATIONS[filename] = duration
        save_durations(FILE_DURATIONS)
        return jsonify(success=True)

    text_id = data.get("id")
    if text_id and isinstance(duration, int):
        for item in TEXT_ITEMS:
            if item.get("id") == text_id:
                item["duration"] = duration
                save_texts()
                return jsonify(success=True)

    return jsonify(success=False), 400

@app.route('/delete', methods=['POST'])
def delete():
    data = request.json

    if 'filename' in data:
        filepath = os.path.join(UPLOAD_FOLDER, data['filename'])
        if os.path.exists(filepath):
            os.remove(filepath)
            FILE_DURATIONS.pop(data['filename'], None)
            save_durations(FILE_DURATIONS)
            return jsonify(success=True)

    if 'id' in data:
        global TEXT_ITEMS
        before = len(TEXT_ITEMS)
        TEXT_ITEMS = [t for t in TEXT_ITEMS if t.get("id") != data["id"]]
        if len(TEXT_ITEMS) != before:
            save_texts()
            return jsonify(success=True)

    return jsonify(success=False), 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
