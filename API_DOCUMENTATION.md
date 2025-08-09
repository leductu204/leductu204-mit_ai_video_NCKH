# MoneyPrinterTurbo - API Documentation

## Overview

MoneyPrinterTurbo provides a comprehensive RESTful API built with FastAPI. The API enables programmatic access to all video generation features, making it suitable for integration with other applications and automated workflows.

## API Architecture

### Base URL
```
http://localhost:8080  # Default local deployment
https://yourdomain.com # Production deployment
```

### API Versioning
- **Current Version**: v1
- **Base Path**: `/api/v1/`
- **Documentation**: Available at `/docs` (Swagger UI)

## Authentication

Currently, the API supports optional authentication:
- **Development**: No authentication required by default
- **Production**: Token-based authentication available
- **Configuration**: Controlled via `auth_controller.py`

## Core API Endpoints

### 1. Video Generation API

#### Create Video Generation Task
```http
POST /videos
Content-Type: application/json

{
  "video_subject": "The benefits of renewable energy",
  "video_aspect": "9:16",
  "voice_name": "zh-CN-XiaoxiaoNeural",
  "video_language": "en",
  "subtitle_enabled": true,
  "bgm_type": "random",
  "bgm_volume": 0.2
}
```

**Request Parameters:**
- `video_subject` (required): Topic or theme for the video
- `video_script` (optional): Pre-written script (if not provided, will be generated)
- `video_terms` (optional): Keywords for material search
- `video_aspect` (optional): Video format - "16:9", "9:16", or "1:1"
- `video_concat_mode` (optional): "random" or "sequential"
- `video_clip_duration` (optional): Duration per clip in seconds
- `video_count` (optional): Number of videos to generate
- `voice_name` (optional): TTS voice identifier
- `voice_rate` (optional): Speech rate (0.5-2.0)
- `voice_volume` (optional): Voice volume (0.0-1.0)
- `subtitle_enabled` (optional): Enable/disable subtitles
- `bgm_type` (optional): Background music type
- `bgm_volume` (optional): Background music volume

**Response:**
```json
{
  "task_id": "uuid-string",
  "status": "processing",
  "message": "Video generation started",
  "created_at": "2024-01-01T12:00:00Z"
}
```

#### Get Task Status
```http
GET /videos/{task_id}
```

**Response:**
```json
{
  "task_id": "uuid-string",
  "status": "completed",
  "progress": 100,
  "video_url": "http://localhost:8080/videos/uuid-string/final.mp4",
  "created_at": "2024-01-01T12:00:00Z",
  "completed_at": "2024-01-01T12:05:00Z",
  "duration": 45.2,
  "file_size": 15728640
}
```

**Status Values:**
- `pending`: Task queued for processing
- `processing`: Video generation in progress
- `completed`: Video successfully generated
- `failed`: Generation failed with error

#### Download Generated Video
```http
GET /videos/{task_id}/download
```

Returns the generated video file as a binary stream.

#### Delete Task
```http
DELETE /videos/{task_id}
```

Removes task and associated files from the system.

### 2. Voice and Audio API

#### List Available Voices
```http
GET /voices
```

**Response:**
```json
{
  "voices": [
    {
      "name": "zh-CN-XiaoxiaoNeural",
      "language": "zh-CN",
      "gender": "Female",
      "provider": "edge"
    },
    {
      "name": "en-US-JennyNeural",
      "language": "en-US", 
      "gender": "Female",
      "provider": "edge"
    }
  ]
}
```

#### Generate Audio Only
```http
POST /audio
Content-Type: application/json

{
  "text": "Hello, this is a test audio generation.",
  "voice_name": "en-US-JennyNeural",
  "voice_rate": 1.0,
  "voice_volume": 1.0
}
```

**Response:**
```json
{
  "audio_url": "http://localhost:8080/audio/uuid-string.mp3",
  "duration": 3.5,
  "file_size": 56320
}
```

### 3. LLM Services API

#### Generate Video Script
```http
POST /llm/script
Content-Type: application/json

{
  "video_subject": "Climate change solutions",
  "language": "en",
  "paragraph_number": 3,
  "min_chars": 500,
  "max_chars": 1000
}
```

**Response:**
```json
{
  "script": "Climate change is one of the most pressing challenges...",
  "word_count": 156,
  "estimated_duration": 45.2
}
```

#### Extract Keywords
```http
POST /llm/terms
Content-Type: application/json

{
  "video_subject": "Renewable energy",
  "video_script": "Solar panels and wind turbines are...",
  "amount": 5
}
```

**Response:**
```json
{
  "terms": [
    "solar panels",
    "wind turbines", 
    "renewable energy",
    "clean technology",
    "sustainable power"
  ]
}
```

### 4. Background Music API

#### Upload Custom BGM
```http
POST /bgm/upload
Content-Type: multipart/form-data

file: [audio file]
```

**Response:**
```json
{
  "bgm_id": "uuid-string",
  "filename": "custom_music.mp3",
  "duration": 120.5,
  "file_size": 1920000
}
```

#### List Available BGM
```http
GET /bgm
```

**Response:**
```json
{
  "bgm_files": [
    {
      "id": "random",
      "name": "Random Selection",
      "type": "system"
    },
    {
      "id": "uuid-string",
      "name": "custom_music.mp3",
      "type": "uploaded",
      "duration": 120.5
    }
  ]
}
```

### 5. Task Management API

#### List All Tasks
```http
GET /tasks?status=completed&limit=10&offset=0
```

**Query Parameters:**
- `status` (optional): Filter by task status
- `limit` (optional): Number of results per page
- `offset` (optional): Pagination offset

**Response:**
```json
{
  "tasks": [
    {
      "task_id": "uuid-string",
      "status": "completed",
      "video_subject": "Renewable energy",
      "created_at": "2024-01-01T12:00:00Z",
      "video_url": "http://localhost:8080/videos/uuid-string/final.mp4"
    }
  ],
  "total": 25,
  "limit": 10,
  "offset": 0
}
```

#### Bulk Task Operations
```http
POST /tasks/bulk-delete
Content-Type: application/json

{
  "task_ids": ["uuid-1", "uuid-2", "uuid-3"],
  "confirm": true
}
```

### 6. System Information API

#### Health Check
```http
GET /ping
```

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2024-01-01T12:00:00Z",
  "version": "1.2.2"
}
```

#### System Status
```http
GET /status
```

**Response:**
```json
{
  "system": {
    "cpu_usage": 45.2,
    "memory_usage": 67.8,
    "disk_usage": 23.1
  },
  "tasks": {
    "active": 3,
    "queued": 7,
    "completed_today": 42
  },
  "services": {
    "llm_provider": "gemini",
    "voice_provider": "edge",
    "video_source": "pexels"
  }
}
```

## Error Handling

### Standard Error Response
```json
{
  "error": {
    "code": "INVALID_REQUEST",
    "message": "Video subject is required",
    "details": {
      "field": "video_subject",
      "value": null
    }
  },
  "timestamp": "2024-01-01T12:00:00Z"
}
```

### Common Error Codes
- `INVALID_REQUEST`: Malformed request or missing required fields
- `TASK_NOT_FOUND`: Requested task ID does not exist
- `GENERATION_FAILED`: Video generation process failed
- `QUOTA_EXCEEDED`: API rate limit or quota exceeded
- `SERVICE_UNAVAILABLE`: External service (LLM, TTS, etc.) unavailable

## Rate Limiting

### Default Limits
- **Video Generation**: 10 requests per minute per IP
- **Script Generation**: 20 requests per minute per IP
- **Voice Generation**: 30 requests per minute per IP

### Rate Limit Headers
```http
X-RateLimit-Limit: 10
X-RateLimit-Remaining: 7
X-RateLimit-Reset: 1640995200
```

## WebSocket API (Real-time Updates)

### Task Progress Updates
```javascript
const ws = new WebSocket('ws://localhost:8080/ws/tasks/{task_id}');

ws.onmessage = function(event) {
  const update = JSON.parse(event.data);
  console.log('Progress:', update.progress);
  console.log('Status:', update.status);
};
```

### Progress Event Format
```json
{
  "task_id": "uuid-string",
  "status": "processing",
  "progress": 65,
  "current_step": "video_composition",
  "estimated_remaining": 45
}
```

## SDK and Client Libraries

### Python SDK Example
```python
import requests

class MoneyPrinterClient:
    def __init__(self, base_url="http://localhost:8080"):
        self.base_url = base_url
    
    def create_video(self, subject, **kwargs):
        data = {"video_subject": subject, **kwargs}
        response = requests.post(f"{self.base_url}/videos", json=data)
        return response.json()
    
    def get_task_status(self, task_id):
        response = requests.get(f"{self.base_url}/videos/{task_id}")
        return response.json()

# Usage
client = MoneyPrinterClient()
task = client.create_video("The future of AI")
print(f"Task ID: {task['task_id']}")
```

### JavaScript SDK Example
```javascript
class MoneyPrinterAPI {
  constructor(baseURL = 'http://localhost:8080') {
    this.baseURL = baseURL;
  }
  
  async createVideo(subject, options = {}) {
    const response = await fetch(`${this.baseURL}/videos`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ video_subject: subject, ...options })
    });
    return response.json();
  }
  
  async getTaskStatus(taskId) {
    const response = await fetch(`${this.baseURL}/videos/${taskId}`);
    return response.json();
  }
}

// Usage
const api = new MoneyPrinterAPI();
const task = await api.createVideo('Space exploration');
console.log('Task ID:', task.task_id);
```

## API Documentation Access

### Interactive Documentation
- **Swagger UI**: `http://localhost:8080/docs`
- **ReDoc**: `http://localhost:8080/redoc`
- **OpenAPI Spec**: `http://localhost:8080/openapi.json`

### Postman Collection
A complete Postman collection is available for testing all API endpoints with example requests and responses.

This API provides comprehensive access to MoneyPrinterTurbo's video generation capabilities, enabling seamless integration with external applications and automated workflows.
