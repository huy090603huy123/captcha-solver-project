# -*- coding: utf-8 -*-
from flask import Flask, request, jsonify
from flask_cors import CORS
import easyocr
from PIL import Image
from io import BytesIO
import base64
import numpy as np

# --- PHẦN CẤU HÌNH ---

# Khởi tạo EasyOCR reader (tiếng Anh và số)
reader = easyocr.Reader(['en'])

# --- PHẦN LOGIC CỐT LÕI (OCR) ---

def solve_captcha_from_image(pil_image):
    """
    Hàm chính để giải CAPTCHA từ ảnh PIL bằng EasyOCR.
    """
    try:
        # Chuyển ảnh PIL sang numpy
        img_np = np.array(pil_image)

        # Gọi EasyOCR để nhận dạng
        results = reader.readtext(img_np)

        # Ghép kết quả lại thành chuỗi
        text = "".join([res[1] for res in results])

        # Làm sạch kết quả
        text = text.strip().lower()
        text = text.replace(" ", "")   # ⚡ Bỏ hết khoảng trắng dư thừa

        return text

    except Exception as e:
        print(f"Lỗi trong quá trình xử lý ảnh: {e}")
        return ""


# --- PHẦN SERVER (FLASK API) ---

app = Flask(__name__)
CORS(app)  # Cho phép gọi API từ extension

@app.route('/solve', methods=['POST'])
def solve():
    """
    Endpoint nhận ảnh base64, giải CAPTCHA và trả kết quả.
    """
    try:
        data = request.get_json()
        if 'image_data' not in data:
            return jsonify({'error': 'Không tìm thấy dữ liệu ảnh.'}), 400

        # Giải mã base64 -> bytes
        image_data = data['image_data'].split(',')[1]
        image_bytes = base64.b64decode(image_data)

        # Mở ảnh bằng Pillow
        pil_image = Image.open(BytesIO(image_bytes))

        # Gọi hàm giải CAPTCHA
        solution = solve_captcha_from_image(pil_image)

        print(f"Nhận được ảnh, kết quả: '{solution}'")

        return jsonify({'solution': solution})

    except Exception as e:
        print(f"Lỗi tại endpoint /solve: {e}")
        return jsonify({'error': 'Lỗi server nội bộ.'}), 500


# --- KHỞI CHẠY SERVER ---

if __name__ == '__main__':
    print("==============================================")
    print("🚀 Backend server (EasyOCR) đang khởi chạy...")
    print("🖥️  Lắng nghe tại: http://127.0.0.1:5000")
    print("ℹ️  Nhấn CTRL+C để dừng server.")
    print("‼️  Hãy để cửa sổ terminal này chạy ngầm khi bạn sử dụng extension.")
    print("==============================================")

    app.run(host='0.0.0.0', port=5000)
