# MoneyPrinter Turbo - Quick Start 🚀

Hướng dẫn nhanh để chạy ứng dụng trong 5 phút.

## ⚡ TL;DR - Chạy ngay

```bash
# Terminal 1 - Backend
cd "MoneyPrinterTurbo - Gemini voice"
venv\Scripts\activate
python main.py

# Terminal 2 - Frontend  
cd "MoneyPrinterTurbo - Gemini voice\frontend"
npm run dev

# Truy cập: http://localhost:3000
```

## 📋 Prerequisites

- ✅ Python 3.11+
- ✅ Node.js 18+
- ✅ Code đã clone
- ✅ Dependencies đã cài đặt

## 🔧 Setup một lần

### Backend:
```bash
cd "MoneyPrinterTurbo - Gemini voice"
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
pip install google-auth google-auth-oauthlib PyJWT httpx
cp config.example.toml config.toml
```

### Frontend:
```bash
cd frontend
npm install
cp .env.example .env
# Edit .env với Google Client ID
```

## 🏃‍♂️ Daily Workflow

### 1. Start Backend (Terminal 1):
```bash
cd "E:\Python\Tool\Auto Gen AI Video\MoneyPrinterTurbo - Gemini voice"
venv\Scripts\activate
python main.py
```
**Kết quả**: Server chạy trên http://127.0.0.1:8080

### 2. Start Frontend (Terminal 2):
```bash
cd "E:\Python\Tool\Auto Gen AI Video\MoneyPrinterTurbo - Gemini voice\frontend"
npm run dev
```
**Kết quả**: App chạy trên http://localhost:3000

### 3. Access App:
- **Frontend**: http://localhost:3000
- **API Docs**: http://localhost:8080/docs

## 🔐 Test Accounts

```
Admin: admin@example.com / password
User: user@example.com / password
Google OAuth: Tài khoản Google thực
```

## 🔧 Common Commands

### Backend:
```bash
# Start
python main.py

# Stop  
Ctrl + C

# Logs
# Hiển thị trong terminal
```

### Frontend:
```bash
# Start
npm run dev

# Stop
Ctrl + C

# Build
npm run build
```

## 🐛 Quick Fixes

### Port conflicts:
```bash
# Kill process on port 8080
netstat -ano | findstr :8080
taskkill /PID <PID> /F

# Kill process on port 3000
netstat -ano | findstr :3000
taskkill /PID <PID> /F
```

### Environment issues:
```bash
# Backend
venv\Scripts\activate
pip install -r requirements.txt

# Frontend
rm -rf node_modules
npm install
```

### Google OAuth errors:
- Check `VITE_GOOGLE_CLIENT_ID` in frontend/.env
- Restart frontend after .env changes
- Verify redirect URIs in Google Console

## 📁 Project Structure

```
MoneyPrinterTurbo/
├── app/                 # Backend FastAPI
├── frontend/           # Frontend Vue.js
├── main.py            # Backend entry
├── config.toml        # Backend config
└── requirements.txt   # Python deps
```

## 🌐 URLs

| Service | URL | Description |
|---------|-----|-------------|
| Frontend | http://localhost:3000 | Main app |
| Backend | http://localhost:8080 | API server |
| API Docs | http://localhost:8080/docs | Swagger UI |
| Redoc | http://localhost:8080/redoc | Alternative docs |

## 🎯 Features

### ✅ Implemented:
- Google OAuth authentication
- User/Admin dashboards
- Credit management
- Video generation interface
- Responsive design with dark mode
- Role-based access control

### 🔄 In Progress:
- Real video generation
- Payment integration
- File upload
- WebSocket updates

## 🚀 Production

### Build:
```bash
# Frontend
cd frontend
npm run build

# Backend
# Use main.py directly
```

### Deploy:
- Frontend: Serve `frontend/dist/` 
- Backend: Run `python main.py`
- Configure reverse proxy for API

## 📞 Support

### Debug:
- Backend logs: Terminal output
- Frontend logs: Browser DevTools
- API testing: http://localhost:8080/docs

### Common Issues:
1. **CORS errors**: Check backend CORS config
2. **Auth errors**: Verify Google OAuth setup
3. **Port conflicts**: Kill existing processes
4. **Module errors**: Reinstall dependencies

## 🎉 Success Checklist

- [ ] Backend running on port 8080
- [ ] Frontend running on port 3000
- [ ] Can access login page
- [ ] Email login works
- [ ] Google OAuth works
- [ ] Dashboard loads correctly
- [ ] Admin panel accessible (admin account)

**🎊 Congratulations! Your MoneyPrinter Turbo is ready!**

---

**Need detailed help?** Check `SETUP_GUIDE.md` and `RUN_GUIDE.md`
