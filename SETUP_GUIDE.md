# MoneyPrinter Turbo - Complete Setup Guide 🚀

Hướng dẫn chi tiết cài đặt và chạy MoneyPrinter Turbo với Frontend Vue.js và Backend FastAPI.

## 📋 Tổng quan

MoneyPrinter Turbo bao gồm:
- **Backend**: FastAPI với Google OAuth authentication
- **Frontend**: Vue.js với Tailwind CSS và Google OAuth
- **Features**: AI video generation, user management, admin panel

## 🔧 Yêu cầu hệ thống

### Phần mềm cần thiết:
- **Python 3.11+** 
- **Node.js 18+** và npm
- **Git**
- **ImageMagick** (cho xử lý video)
- **FFmpeg** (tự động tải xuống)

### Cấu hình tối thiểu:
- CPU: 4 cores+
- RAM: 8GB+
- Disk: 10GB+ free space
- OS: Windows 10+, macOS 11+, Ubuntu 20+

## 📁 Cấu trúc Project

```
MoneyPrinterTurbo/
├── app/                    # Backend FastAPI
│   ├── controllers/        # API controllers
│   ├── services/          # Business logic
│   ├── models/            # Data models
│   └── config/            # Configuration
├── frontend/              # Frontend Vue.js
│   ├── src/
│   │   ├── components/    # Vue components
│   │   ├── views/         # Pages
│   │   ├── stores/        # Pinia stores
│   │   └── services/      # API services
│   └── package.json
├── main.py               # Backend entry point
├── config.toml          # Main configuration
├── requirements.txt     # Python dependencies
└── README.md
```

## 🚀 Cài đặt nhanh

### 1. Clone Repository

```bash
git clone https://github.com/harry0703/MoneyPrinterTurbo.git
cd MoneyPrinterTurbo
```

### 2. Cài đặt Backend

```bash
# Tạo virtual environment
python -m venv venv

# Kích hoạt virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Cài đặt dependencies
pip install -r requirements.txt

# Cài đặt thêm cho Google OAuth
pip install google-auth google-auth-oauthlib PyJWT httpx
```

### 3. Cài đặt Frontend

```bash
cd frontend
npm install
cd ..
```

### 4. Cấu hình

#### Backend Configuration:
```bash
# Copy config example
cp config.example.toml config.toml
# Chỉnh sửa config.toml với API keys của bạn
```

#### Frontend Configuration:
```bash
cd frontend
cp .env.example .env
# Chỉnh sửa .env với Google Client ID
cd ..
```

### 5. Chạy ứng dụng

#### Terminal 1 - Backend:
```bash
python main.py
```

#### Terminal 2 - Frontend:
```bash
cd frontend
npm run dev
```

## 🔑 Cấu hình Google OAuth

### 1. Tạo Google Cloud Project

1. Truy cập [Google Cloud Console](https://console.cloud.google.com/)
2. Tạo project mới hoặc chọn project có sẵn
3. Enable **Google+ API** và **Google OAuth2 API**

### 2. Tạo OAuth Credentials

1. Vào **APIs & Services** → **Credentials**
2. Click **Create Credentials** → **OAuth 2.0 Client IDs**
3. Chọn **Web application**
4. Thêm **Authorized JavaScript origins**:
   ```
   http://localhost:3000
   http://127.0.0.1:3000
   ```
5. Thêm **Authorized redirect URIs**:
   ```
   http://localhost:3000/authorize
   http://127.0.0.1:3000/authorize
   ```

### 3. Cập nhật Configuration

#### Frontend (.env):
```env
VITE_GOOGLE_CLIENT_ID=your_google_client_id_here
VITE_API_BASE_URL=http://localhost:8080/api
```

#### Backend (auth_controller.py):
```python
GOOGLE_CLIENT_ID = "your_google_client_id_here"
GOOGLE_CLIENT_SECRET = "your_google_client_secret_here"
```

## 🌐 Truy cập ứng dụng

### URLs:
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8080
- **API Docs**: http://localhost:8080/docs

### Test Accounts:
- **Admin**: admin@example.com / password
- **User**: user@example.com / password
- **Google OAuth**: Sử dụng tài khoản Google thực

## 📊 Tính năng chính

### User Features:
- ✅ Google OAuth authentication
- ✅ Credit management system
- ✅ AI video generation
- ✅ Video history and downloads
- ✅ Responsive design with dark mode

### Admin Features:
- ✅ User management
- ✅ Credit allocation
- ✅ System statistics
- ✅ Settings configuration
- ✅ Role-based access control

## 🔧 Development Commands

### Backend:
```bash
# Start development server
python main.py

# Install new package
pip install package_name
pip freeze > requirements.txt
```

### Frontend:
```bash
# Development server
npm run dev

# Build for production
npm run build

# Lint code
npm run lint

# Install new package
npm install package_name
```

## 🐳 Docker Deployment

### Using Docker Compose:
```bash
docker-compose up -d
```

### Manual Docker:
```bash
# Build backend
docker build -t moneyprinter-backend .

# Build frontend
cd frontend
docker build -t moneyprinter-frontend .

# Run containers
docker run -p 8080:8080 moneyprinter-backend
docker run -p 3000:3000 moneyprinter-frontend
```

## 🔍 Troubleshooting

### Common Issues:

#### 1. Port already in use:
```bash
# Kill process on port
# Windows:
netstat -ano | findstr :8080
taskkill /PID <PID> /F

# macOS/Linux:
lsof -ti:8080 | xargs kill -9
```

#### 2. CORS errors:
- Kiểm tra backend CORS configuration
- Đảm bảo frontend URL được whitelist

#### 3. Google OAuth errors:
- Kiểm tra Client ID trong .env
- Verify redirect URIs trong Google Console
- Đảm bảo domain được authorize

#### 4. Module not found:
```bash
# Backend
pip install -r requirements.txt

# Frontend
cd frontend && npm install
```

## 📝 API Endpoints

### Authentication:
- `POST /api/auth/login` - Email/password login
- `POST /api/auth/google` - Google OAuth login
- `GET /api/auth/me` - Get current user
- `POST /api/auth/logout` - Logout

### Video Generation:
- `POST /api/videos/generate` - Generate video
- `GET /api/videos/history` - Get video history
- `GET /api/videos/{id}` - Get video details

### Admin:
- `GET /api/admin/stats` - Dashboard statistics
- `GET /api/admin/users` - Get all users
- `PUT /api/admin/users/{id}` - Update user
- `POST /api/admin/users/{id}/credits` - Add credits

## 🚀 Production Deployment

### 1. Build Frontend:
```bash
cd frontend
npm run build
```

### 2. Configure Web Server:
- Serve frontend from `frontend/dist/`
- Proxy API requests to backend
- Configure SSL certificates

### 3. Environment Variables:
```bash
# Production .env
VITE_API_BASE_URL=https://your-domain.com/api
VITE_GOOGLE_CLIENT_ID=your_production_client_id
```

## 📞 Support

### Logs Location:
- Backend: Console output
- Frontend: Browser DevTools Console

### Debug Mode:
```bash
# Backend debug
python main.py --reload

# Frontend debug
npm run dev -- --debug
```

### Common Commands:
```bash
# Restart services
# Backend: Ctrl+C then python main.py
# Frontend: Ctrl+C then npm run dev

# Clear cache
# Backend: rm -rf __pycache__
# Frontend: rm -rf node_modules && npm install
```

## 📄 License

This project follows the MoneyPrinterTurbo license terms.
