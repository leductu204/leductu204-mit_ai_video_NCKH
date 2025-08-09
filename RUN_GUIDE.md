# MoneyPrinter Turbo - Hướng dẫn chạy code 🏃‍♂️

Hướng dẫn chi tiết từng bước để chạy Frontend và Backend của MoneyPrinter Turbo.

## 🎯 Mục tiêu

Sau khi hoàn thành hướng dẫn này, bạn sẽ có:
- ✅ Backend FastAPI chạy trên port 8080
- ✅ Frontend Vue.js chạy trên port 3000  
- ✅ Google OAuth authentication hoạt động
- ✅ Giao diện web đầy đủ tính năng

## 📋 Checklist trước khi bắt đầu

- [ ] Python 3.11+ đã cài đặt
- [ ] Node.js 18+ và npm đã cài đặt
- [ ] Git đã cài đặt
- [ ] Code đã được clone về máy
- [ ] Google OAuth credentials đã được tạo

## 🚀 Bước 1: Chuẩn bị môi trường

### 1.1 Kiểm tra phiên bản

```bash
# Kiểm tra Python
python --version
# Kết quả mong đợi: Python 3.11.x hoặc cao hơn

# Kiểm tra Node.js
node --version
# Kết quả mong đợi: v18.x.x hoặc cao hơn

# Kiểm tra npm
npm --version
# Kết quả mong đợi: 8.x.x hoặc cao hơn
```

### 1.2 Điều hướng đến thư mục project

```bash
cd "E:\Python\Tool\Auto Gen AI Video\MoneyPrinterTurbo - Gemini voice"
```

## 🐍 Bước 2: Cài đặt và chạy Backend

### 2.1 Kích hoạt virtual environment

```bash
# Windows
venv\Scripts\activate

# macOS/Linux  
source venv/bin/activate

# Kiểm tra virtual environment đã active
# Prompt sẽ hiển thị (venv) ở đầu
```

### 2.2 Cài đặt dependencies (nếu chưa có)

```bash
# Cài đặt packages cơ bản
pip install -r requirements.txt

# Cài đặt thêm cho Google OAuth
pip install google-auth google-auth-oauthlib PyJWT httpx
```

### 2.3 Kiểm tra cấu hình

```bash
# Kiểm tra file config.toml tồn tại
ls config.toml

# Nếu không có, copy từ example
cp config.example.toml config.toml
```

### 2.4 Chạy Backend

```bash
# Chạy server
python main.py

# Kết quả mong đợi:
# 2025-08-01 11:28:50 | INFO | "./main.py:7": <module> - start server, docs: http://127.0.0.1:8080/docs
# 2025-08-01 11:28:56 | INFO | "./app\asgi.py:82": startup_event - startup event
```

### 2.5 Kiểm tra Backend hoạt động

Mở browser và truy cập:
- **API Docs**: http://127.0.0.1:8080/docs
- **Health Check**: http://127.0.0.1:8080/ping

## 🎨 Bước 3: Cài đặt và chạy Frontend

### 3.1 Mở terminal mới

**Quan trọng**: Giữ terminal Backend chạy, mở terminal mới cho Frontend.

```bash
# Điều hướng đến thư mục frontend
cd "E:\Python\Tool\Auto Gen AI Video\MoneyPrinterTurbo - Gemini voice\frontend"
```

### 3.2 Cài đặt dependencies (nếu chưa có)

```bash
# Cài đặt packages
npm install

# Kết quả mong đợi:
# added xxx packages, and audited xxx packages in xxs
```

### 3.3 Cấu hình environment

```bash
# Kiểm tra file .env
type .env

# Nếu không có, copy từ example
copy .env.example .env

# Chỉnh sửa .env với Google Client ID
notepad .env
```

**Nội dung .env:**
```env
# Google OAuth Configuration
VITE_GOOGLE_CLIENT_ID=946728822396-h7uk2lag3t0ra75iliao1peq3732n3v3.apps.googleusercontent.com

# API Configuration  
VITE_API_BASE_URL=http://localhost:8080/api

# Application Configuration
VITE_APP_NAME=MoneyPrinter Turbo
VITE_APP_VERSION=1.0.0
```

### 3.4 Chạy Frontend

```bash
# Chạy development server
npm run dev

# Kết quả mong đợi:
# VITE v5.4.19  ready in 656 ms
# ➜  Local:   http://localhost:3000/
# ➜  Network: use --host to expose
```

### 3.5 Kiểm tra Frontend hoạt động

Mở browser và truy cập:
- **Frontend**: http://localhost:3000

## 🔐 Bước 4: Test Authentication

### 4.1 Test Email/Password Login

1. Truy cập http://localhost:3000
2. Nhập credentials:
   - **Admin**: admin@example.com / password
   - **User**: user@example.com / password
3. Click "Sign in"
4. Kiểm tra redirect đến Dashboard

### 4.2 Test Google OAuth

1. Click "Continue with Google"
2. Chọn tài khoản Google
3. Authorize ứng dụng
4. Kiểm tra redirect đến Dashboard

## 📊 Bước 5: Kiểm tra tính năng

### 5.1 User Dashboard

- ✅ Hiển thị credit balance
- ✅ Form tạo video
- ✅ Video history
- ✅ Profile settings

### 5.2 Admin Panel (với admin account)

- ✅ User management
- ✅ System statistics  
- ✅ Settings configuration
- ✅ Credit allocation

## 🔧 Commands thường dùng

### Backend Commands:

```bash
# Start backend
python main.py

# Stop backend
Ctrl + C

# Restart backend
Ctrl + C
python main.py

# Check logs
# Logs hiển thị trực tiếp trong terminal

# Install new package
pip install package_name
pip freeze > requirements.txt
```

### Frontend Commands:

```bash
# Start frontend
npm run dev

# Stop frontend  
Ctrl + C

# Restart frontend
Ctrl + C
npm run dev

# Build for production
npm run build

# Install new package
npm install package_name
```

## 🐛 Troubleshooting

### Backend Issues:

#### Port 8080 đã được sử dụng:
```bash
# Windows - Kill process
netstat -ano | findstr :8080
taskkill /PID <PID> /F

# Hoặc thay đổi port trong config.toml
[app]
listen_port = 8081
```

#### Module not found:
```bash
# Reinstall dependencies
pip install -r requirements.txt
pip install google-auth google-auth-oauthlib PyJWT httpx
```

#### Config file error:
```bash
# Copy lại config
cp config.example.toml config.toml
# Chỉnh sửa các API keys cần thiết
```

### Frontend Issues:

#### Port 3000 đã được sử dụng:
```bash
# Vite sẽ tự động chọn port khác (3001, 3002...)
# Hoặc kill process:
netstat -ano | findstr :3000
taskkill /PID <PID> /F
```

#### Environment variables không load:
```bash
# Restart frontend sau khi sửa .env
Ctrl + C
npm run dev
```

#### Dependencies error:
```bash
# Clear cache và reinstall
rm -rf node_modules
rm package-lock.json
npm install
```

### Google OAuth Issues:

#### "Missing required parameter client_id":
- Kiểm tra `VITE_GOOGLE_CLIENT_ID` trong .env
- Restart frontend sau khi sửa .env

#### "Unauthorized redirect URI":
- Kiểm tra redirect URIs trong Google Console
- Đảm bảo có: http://localhost:3000/authorize

## 📱 Truy cập ứng dụng

### URLs chính:
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8080  
- **API Documentation**: http://localhost:8080/docs
- **Alternative API Docs**: http://localhost:8080/redoc

### Test Accounts:
```
Admin Account:
Email: admin@example.com
Password: password

User Account:  
Email: user@example.com
Password: password

Google OAuth:
Sử dụng tài khoản Google thực của bạn
```

## 🔄 Workflow thường ngày

### Khởi động hàng ngày:

1. **Terminal 1 - Backend:**
   ```bash
   cd "E:\Python\Tool\Auto Gen AI Video\MoneyPrinterTurbo - Gemini voice"
   venv\Scripts\activate
   python main.py
   ```

2. **Terminal 2 - Frontend:**
   ```bash
   cd "E:\Python\Tool\Auto Gen AI Video\MoneyPrinterTurbo - Gemini voice\frontend"
   npm run dev
   ```

3. **Truy cập**: http://localhost:3000

### Tắt ứng dụng:
- Nhấn `Ctrl + C` trong cả 2 terminals
- Đóng browser tabs

## 🎉 Hoàn thành!

Bây giờ bạn đã có:
- ✅ Backend FastAPI với Google OAuth
- ✅ Frontend Vue.js với UI hiện đại
- ✅ Authentication system hoạt động
- ✅ Admin panel đầy đủ tính năng
- ✅ API documentation

**Next Steps:**
- Tùy chỉnh UI theo ý thích
- Thêm tính năng mới
- Deploy lên production
- Tích hợp payment gateway
