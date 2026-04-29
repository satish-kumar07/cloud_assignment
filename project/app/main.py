import os
import time
import uuid
from flask import Flask, request, jsonify
from werkzeug.utils import secure_filename
from .utils import upload_to_s3

MAX_SIZE = 2 * 1024 * 1024  # 2MB

ALLOWED_EXT = {'.jpg', '.jpeg', '.png'}

def create_app(listen_port=None):
    app = Flask(__name__)
    app.config['MAX_CONTENT_LENGTH'] = MAX_SIZE

    @app.route('/health', methods=['GET'])
    def health():
        return jsonify({'status': 'ok', 'port': listen_port or os.getenv('PORT') or 3000})

    @app.route('/upload', methods=['POST'])
    def upload():
        if 'file' not in request.files:
            return jsonify({'error': 'No file part'}), 400

        f = request.files['file']
        if f.filename == '':
            return jsonify({'error': 'No selected file'}), 400

        filename = secure_filename(f.filename)
        ext = (os.path.splitext(filename)[1] or '').lower()
        if ext not in ALLOWED_EXT:
            return jsonify({'error': 'Unsupported file extension'}), 400

        if not f.mimetype.startswith('image/'):
            return jsonify({'error': 'Only image files are allowed'}), 400

        data = f.read()
        if len(data) > MAX_SIZE:
            return jsonify({'error': 'File too large. Max 2MB allowed.'}), 400

        bucket = os.getenv('S3_BUCKET')
        if not bucket:
            return jsonify({'error': 'S3_BUCKET not configured'}), 500

        key = f"{int(time.time())}-{uuid.uuid4()}{ext}"

        try:
            upload_to_s3(bucket=bucket, key=key, body=data, content_type=f.mimetype)
            url = f"https://{bucket}.s3.amazonaws.com/{key}"
            print(f"[{listen_port or os.getenv('PORT')}] Uploaded {key}")
            return jsonify({'url': url})
        except Exception as e:
            print('upload error', e)
            return jsonify({'error': str(e)}), 500

    return app


def start(port=None):
    p = int(port or os.getenv('PORT', 3000))
    app = create_app(p)
    app.run(host='0.0.0.0', port=p)


if __name__ == '__main__':
    start()
