# MoneyPrinterTurbo - Configuration Guide

## Overview

MoneyPrinterTurbo uses a TOML-based configuration system that allows flexible setup for different deployment scenarios. The main configuration file is `config.toml`, which is automatically created from `config.example.toml` on first run.

## Configuration File Structure

### Main Configuration Sections

```toml
[app]          # Core application settings
[whisper]      # Whisper speech recognition settings
[proxy]        # Proxy configuration for API access
[azure]        # Azure-specific services configuration
```

## Core Application Settings (`[app]` section)

### Video Source Configuration

```toml
# Video material source provider
video_source = "pexels"  # Options: "pexels" or "pixabay"

# Pexels API Keys (supports multiple keys for rate limiting)
pexels_api_keys = ["your_pexels_api_key_1", "your_pexels_api_key_2"]

# Pixabay API Keys (supports multiple keys for rate limiting)
pixabay_api_keys = ["your_pixabay_api_key_1", "your_pixabay_api_key_2"]
```

**Required API Keys:**
- **Pexels**: Register at https://www.pexels.com/api/
- **Pixabay**: Register at https://pixabay.com/api/docs/

### LLM Provider Configuration

MoneyPrinterTurbo supports multiple Large Language Model providers:

```toml
# Supported providers: openai, moonshot, oneapi, g4f, azure, qwen, gemini, deepseek
llm_provider = "gemini"  # Choose your preferred provider
```

#### OpenAI Configuration
```toml
openai_api_key = "your_openai_api_key"
openai_base_url = ""  # Optional: custom endpoint
openai_model_name = "gpt-4-turbo"
```

#### Google Gemini Configuration (Recommended)
```toml
gemini_api_key = "your_gemini_api_key"
gemini_model_name = "gemini-2.0-flash-exp"  # or "gemini-1.5-flash"
```

#### Moonshot Configuration
```toml
moonshot_api_key = "your_moonshot_api_key"
moonshot_base_url = "https://api.moonshot.cn/v1"
moonshot_model_name = "moonshot-v1-8k"
```

#### Azure OpenAI Configuration
```toml
azure_api_key = "your_azure_api_key"
azure_base_url = "your_azure_endpoint"
azure_model_name = "gpt-35-turbo"  # Your deployment name
azure_api_version = "2024-02-15-preview"
```

#### Qwen Configuration
```toml
qwen_api_key = "your_qwen_api_key"
qwen_model_name = "qwen-max"
```

#### DeepSeek Configuration
```toml
deepseek_api_key = "your_deepseek_api_key"
deepseek_base_url = "https://api.deepseek.com"
deepseek_model_name = "deepseek-chat"
```

#### G4F Configuration (Free Alternative)
```toml
g4f_model_name = "gpt-3.5-turbo"  # No API key required
```

### Voice and Subtitle Configuration

```toml
# Subtitle provider: "edge" or "whisper"
subtitle_provider = "edge"
```

### System Path Configuration

#### ImageMagick Path (Windows)
```toml
# Required for text rendering on Windows
imagemagick_path = "C:\\Program Files (x86)\\ImageMagick-7.1.1-Q16\\magick.exe"
```

#### FFMPEG Path (Optional)
```toml
# Usually auto-detected, set only if needed
ffmpeg_path = "C:\\Users\\username\\Downloads\\ffmpeg.exe"
```

### Storage Configuration

```toml
# Video material storage location
material_directory = ""  # Default: ./storage/cache_videos
# material_directory = "/custom/path"  # Custom directory
# material_directory = "task"  # Per-task storage (no sharing)
```

### Server Configuration

```toml
# API endpoint for external access
endpoint = ""  # Default: current server address
# endpoint = "https://yourdomain.com"  # For production deployment

# Task management
max_concurrent_tasks = 5  # Maximum simultaneous video generations
```

### Redis Configuration (Optional)

```toml
# Enable Redis for distributed task management
enable_redis = false
redis_host = "localhost"
redis_port = 6379
redis_db = 0
redis_password = ""
```

### UI Configuration

```toml
# Hide configuration panel in WebUI
hide_config = false
```

## Whisper Configuration (`[whisper]` section)

Used when `subtitle_provider = "whisper"`:

```toml
[whisper]
model_size = "large-v3"  # Recommended: "large-v3"
device = "CPU"           # Options: "CPU" or "cuda"
compute_type = "int8"    # Options: "int8", "float16", "int8_float16"
```

**Performance Options:**
- **GPU with FP16**: `device="cuda"`, `compute_type="float16"`
- **GPU with INT8**: `device="cuda"`, `compute_type="int8_float16"`
- **CPU with INT8**: `device="cpu"`, `compute_type="int8"`

## Proxy Configuration (`[proxy]` section)

For accessing external APIs through proxy:

```toml
[proxy]
http = "http://username:password@proxy:port"
https = "http://username:password@proxy:port"
```

## Azure Services Configuration (`[azure]` section)

For Azure Speech services:

```toml
[azure]
speech_key = "your_azure_speech_key"
speech_region = "your_azure_region"
```

## Environment Variables

The application supports environment variables for sensitive configuration. Create a `.env` file in the project root:

```bash
# Copy the example file
cp .env.example .env
```

### Required Environment Variables (`.env` file)

```env
# Google OAuth Configuration (required for authentication)
GOOGLE_CLIENT_ID=your_google_client_id_here
GOOGLE_CLIENT_SECRET=your_google_client_secret_here

# JWT Secret (generate a secure random string)
JWT_SECRET=your-jwt-secret-key-here

# OAuth Redirect URI (adjust for your deployment)
OAUTH_REDIRECT_URI=http://127.0.0.1:3000/authorize

# Application Environment
APP_ENV=development
```

### System Environment Variables

The application also supports system environment variable overrides:

```bash
# ImageMagick binary path
export IMAGEMAGICK_BINARY="/path/to/magick"

# FFMPEG binary path
export IMAGEIO_FFMPEG_EXE="/path/to/ffmpeg"
```

## Server Configuration

### Basic Server Settings

The application server configuration is defined in the main configuration:

```toml
listen_host = "0.0.0.0"      # Server bind address
listen_port = 8080           # Server port
project_name = "MoneyPrinterTurbo"
project_version = "1.2.2"
log_level = "DEBUG"          # Logging level
reload_debug = false         # Auto-reload for development
```

## Dependency Requirements

### Core Dependencies

The application requires the following Python packages (see `requirements.txt`):

```
moviepy==2.1.1              # Video processing
streamlit==1.40.2            # Web UI framework
edge_tts==6.1.19             # Text-to-speech
fastapi==0.115.6             # API framework
uvicorn==0.32.1              # ASGI server
openai==1.56.1               # OpenAI API client
google.generativeai==0.8.3   # Google Gemini API
loguru==0.7.2                # Logging
redis==5.2.0                 # Redis client (optional)
```

### System Dependencies

- **Python 3.8+**: Required runtime
- **FFMPEG**: Video processing (auto-downloaded if not found)
- **ImageMagick**: Text rendering (manual installation required on Windows)

## Configuration Best Practices

### Security
1. **Never commit API keys** to version control
2. **Use environment variables** for sensitive data in production
3. **Rotate API keys** regularly for external services
4. **Limit API key permissions** where possible

### Performance
1. **Use multiple API keys** for rate limiting avoidance
2. **Enable Redis** for distributed deployments
3. **Adjust concurrent task limits** based on system resources
4. **Use appropriate Whisper settings** for your hardware

### Storage
1. **Configure appropriate storage paths** for your deployment
2. **Set up regular cleanup** for temporary files
3. **Monitor disk usage** for video materials cache
4. **Use shared storage** for multi-instance deployments

### Monitoring
1. **Set appropriate log levels** for your environment
2. **Monitor API usage** and rate limits
3. **Track task completion rates** and errors
4. **Set up health checks** for production deployments

## Troubleshooting Common Configuration Issues

### API Key Issues
- Verify API keys are correctly formatted and active
- Check API key permissions and quotas
- Ensure proper escaping in TOML format

### Path Issues
- Use forward slashes or escaped backslashes in paths
- Verify file permissions for specified paths
- Check that required binaries are executable

### Network Issues
- Configure proxy settings if behind corporate firewall
- Verify external API endpoints are accessible
- Check DNS resolution for API domains

This configuration system provides flexibility while maintaining security and performance for various deployment scenarios.
