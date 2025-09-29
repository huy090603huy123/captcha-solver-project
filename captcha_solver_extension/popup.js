document.getElementById('solve-button').addEventListener('click', () => {
    const status = document.getElementById('status');
    status.textContent = 'Đang xử lý...';

    // Gửi tin nhắn đến content.js để yêu cầu giải CAPTCHA
    chrome.tabs.query({ active: true, currentWindow: true }, (tabs) => {
        chrome.tabs.sendMessage(tabs[0].id, { action: "solve_captcha" }, (response) => {
            if (chrome.runtime.lastError) {
                status.textContent = 'Lỗi: Không thể kết nối với trang.';
            } else if (response && response.status) {
                status.textContent = response.status;
            }
        });
    });
});