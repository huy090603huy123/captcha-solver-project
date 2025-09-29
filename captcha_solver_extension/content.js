// Hàm chuyển đổi ảnh trên trang web thành dữ liệu Base64
function imageToBase64(imgElement) {
    const canvas = document.createElement('canvas');
    canvas.width = imgElement.naturalWidth;
    canvas.height = imgElement.naturalHeight;
    const ctx = canvas.getContext('2d');
    ctx.drawImage(imgElement, 0, 0);
    return canvas.toDataURL('image/png');
}

// Lắng nghe tin nhắn từ popup.js
chrome.runtime.onMessage.addListener((request, sender, sendResponse) => {
    if (request.action === "solve_captcha") {
        const captchaImg = document.getElementById('imgcaptchaB');
        const captchaInput = document.getElementById('ipCaptchaB');

        if (!captchaImg || !captchaInput) {
            sendResponse({ status: 'Không tìm thấy CAPTCHA.' });
            return;
        }

        const imageData = imageToBase64(captchaImg);

        // Gửi ảnh đến server Python
        fetch('http://127.0.0.1:5000/solve', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ image_data: imageData })
        })
        .then(response => response.json())
        .then(data => {
            if (data.solution) {
                captchaInput.value = data.solution;
                sendResponse({ status: 'Đã điền kết quả!' });
            } else {
                sendResponse({ status: 'Giải thất bại.' });
            }
        })
        .catch(error => {
            console.error('Error:', error);
            sendResponse({ status: 'Lỗi kết nối Backend.' });
        });
        
        // return true để giữ kênh tin nhắn mở cho phản hồi bất đồng bộ
        return true; 
    }
});