# MoneyPrinterTurbo - Environment Setup Guide

## Overview

MoneyPrinterTurbo now uses a **single `.env` file** for all configuration, including sensitive data like API keys. This approach provides better security and easier management.

## Quick Setup

### 1. Copy Environment Template
```bash
cp .env.example .env
```

### 2. Edit Configuration
Open `.env` file and fill in your actual values:

```env
# ===== GOOGLE OAUTH CONFIGURATION =====
GOOGLE_CLIENT_ID=your_actual_google_client_id
GOOGLE_CLIENT_SECRET=your_actual_google_client_secret

# ===== API KEYS =====
PEXELS_API_KEYS=your_pexels_api_key
GEMINI_API_KEY=your_gemini_api_key
OPENAI_API_KEY=your_openai_api_key

# ===== SYSTEM PATHS =====
IMAGEMAGICK_PATH=C:\\Program Files\\ImageMagick-7.1.1-Q16
FFMPEG_PATH=C:\\path\\to\\your\\ffmpeg.exe
```

## Configuration Structure

### Single File Approach
- **`.env`**: Contains ALL configuration (API keys, paths, settings)
- **`config.toml`**: Contains only non-sensitive defaults
- **Frontend**: Reads from same `.env` file (VITE_ prefixed variables)

### Benefits
✅ **Single source of truth** for all configuration  
✅ **Better security** - sensitive data in one place  
✅ **Easier deployment** - just copy one .env file  
✅ **Environment-specific** - different .env for dev/staging/prod  
✅ **Git-safe** - .env is automatically ignored  

## Required API Keys

### Essential Keys
```env
# Google OAuth (required for authentication)
GOOGLE_CLIENT_ID=your_google_client_id
GOOGLE_CLIENT_SECRET=your_google_client_secret

# Video Materials (at least one required)
PEXELS_API_KEYS=your_pexels_key
# OR
PIXABAY_API_KEYS=your_pixabay_key

# LLM Provider (at least one required)
GEMINI_API_KEY=your_gemini_key
# OR
OPENAI_API_KEY=your_openai_key
```

### Optional Keys
```env
# Additional LLM providers
MOONSHOT_API_KEY=your_moonshot_key
AZURE_API_KEY=your_azure_key
QWEN_API_KEY=your_qwen_key
DEEPSEEK_API_KEY=your_deepseek_key
```

## System Paths

### Windows
```env
IMAGEMAGICK_PATH=C:\\Program Files\\ImageMagick-7.1.1-Q16
FFMPEG_PATH=C:\\path\\to\\ffmpeg.exe
```

### Linux/Mac
```env
IMAGEMAGICK_PATH=/usr/bin/convert
FFMPEG_PATH=/usr/bin/ffmpeg
```

## Frontend Configuration

The frontend automatically reads from the same `.env` file using variables prefixed with `VITE_`:

```env
# Frontend variables (automatically used by Vue.js)
VITE_GOOGLE_CLIENT_ID=your_google_client_id
VITE_API_BASE_URL=http://localhost:8080/api
VITE_APP_NAME=MoneyPrinter Turbo
VITE_APP_VERSION=1.0.0
```

## Environment-Specific Setup

### Development
```env
APP_ENV=development
VITE_API_BASE_URL=http://localhost:8080/api
OAUTH_REDIRECT_URI=http://127.0.0.1:3000/authorize
```

### Production
```env
APP_ENV=production
VITE_API_BASE_URL=https://yourdomain.com/api
OAUTH_REDIRECT_URI=https://yourdomain.com/authorize
```

### Cloudflare Tunnel
```env
VITE_API_BASE_URL=https://your-tunnel.trycloudflare.com/api
OAUTH_REDIRECT_URI=https://your-tunnel.trycloudflare.com/authorize
```

## Security Best Practices

### ✅ Do
- Keep `.env` file private and never commit to Git
- Use different `.env` files for different environments
- Regularly rotate API keys
- Use environment variables in production deployments
- Backup your `.env` file securely

### ❌ Don't
- Never commit `.env` file to version control
- Don't share `.env` file in public channels
- Don't hardcode secrets in source code
- Don't use production keys in development

## Troubleshooting

### Common Issues

#### 1. API Keys Not Working
```bash
# Check if environment variables are loaded
python -c "import os; print(os.getenv('GEMINI_API_KEY'))"
```

#### 2. Frontend Can't Connect
```bash
# Verify VITE_ variables are set
npm run dev
# Check browser console for API URL
```

#### 3. Path Issues
```bash
# Test ImageMagick path
"C:\Program Files\ImageMagick-7.1.1-Q16\magick.exe" -version

# Test FFMPEG path
"C:\path\to\ffmpeg.exe" -version
```

## Migration from Old Setup

If you're upgrading from the old multi-file configuration:

### 1. Backup Current Config
```bash
cp config.toml config.toml.backup
cp frontend/.env frontend/.env.backup
```

### 2. Create New .env
```bash
cp .env.example .env
# Fill in your values from old config files
```

### 3. Verify Setup
```bash
# Test backend
python main.py

# Test frontend
cd frontend
npm run dev
```

## Support

If you encounter issues:
1. Check this guide first
2. Verify all required API keys are set
3. Check file paths are correct for your system
4. Review logs for specific error messages

The new single-file configuration makes MoneyPrinterTurbo easier to deploy and more secure!
