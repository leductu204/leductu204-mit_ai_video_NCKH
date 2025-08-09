# MoneyPrinterTurbo - Web UI Documentation

## Overview

MoneyPrinterTurbo provides multiple web interface options for users who prefer graphical interfaces over API integration. The application includes both a Streamlit-based web UI and an optional Vue.js frontend.

## Web UI Architecture

### Available Interfaces
1. **Streamlit Web UI** (`webui/`): Primary user interface
2. **Vue.js Frontend** (`frontend/`): Modern SPA interface (optional)
3. **FastAPI Docs** (`/docs`): Interactive API documentation

## Streamlit Web UI (`webui/`)

### Main Application (`Main.py`)

The Streamlit interface provides a user-friendly way to generate videos without technical knowledge.

#### Key Features
- **Simple Form Interface**: Easy-to-use input forms
- **Real-time Progress**: Live updates during video generation
- **Configuration Management**: Visual configuration editor
- **File Management**: Upload and manage custom assets
- **Preview Capabilities**: Preview generated content before download

#### Interface Sections

##### 1. Video Generation Form
```python
# Main input fields
video_subject = st.text_input("Video Topic")
video_aspect = st.selectbox("Video Format", ["9:16", "16:9", "1:1"])
voice_selection = st.selectbox("Voice", available_voices)
language = st.selectbox("Language", supported_languages)
```

##### 2. Advanced Settings
- **Script Customization**: Manual script input or AI generation
- **Voice Settings**: Rate, volume, and voice selection
- **Video Settings**: Clip duration, transition effects
- **Subtitle Options**: Position, font, colors
- **Background Music**: Upload custom or use random

##### 3. Progress Monitoring
```python
# Progress display
progress_bar = st.progress(0)
status_text = st.empty()
result_container = st.empty()

# Real-time updates
while task_status != "completed":
    current_progress = get_task_progress(task_id)
    progress_bar.progress(current_progress)
    status_text.text(f"Status: {task_status}")
```

##### 4. Results Display
- **Video Preview**: Embedded video player
- **Download Options**: Direct download links
- **Task History**: Previous generation results
- **Sharing Options**: Social media sharing capabilities

### Configuration Interface

#### Visual Config Editor
The web UI provides a visual interface for editing configuration settings:

```python
# Configuration sections
with st.expander("LLM Settings"):
    llm_provider = st.selectbox("Provider", llm_providers)
    api_key = st.text_input("API Key", type="password")
    model_name = st.text_input("Model Name")

with st.expander("Video Source Settings"):
    video_source = st.selectbox("Source", ["pexels", "pixabay"])
    api_keys = st.text_area("API Keys (one per line)")

with st.expander("Voice Settings"):
    voice_provider = st.selectbox("Provider", ["edge", "gemini"])
    default_voice = st.selectbox("Default Voice", available_voices)
```

#### Settings Persistence
- **Auto-save**: Configuration changes saved automatically
- **Validation**: Real-time validation of settings
- **Reset Options**: Restore default configurations
- **Export/Import**: Backup and restore configurations

### File Management Interface

#### Asset Upload
```python
# Background music upload
uploaded_bgm = st.file_uploader(
    "Upload Background Music", 
    type=['mp3', 'wav', 'ogg']
)

# Font upload
uploaded_font = st.file_uploader(
    "Upload Custom Font",
    type=['ttf', 'otf']
)

# Video material upload
uploaded_videos = st.file_uploader(
    "Upload Video Materials",
    type=['mp4', 'avi', 'mov'],
    accept_multiple_files=True
)
```

#### Asset Management
- **File Browser**: Navigate uploaded assets
- **Preview**: Preview audio and video files
- **Organization**: Categorize and tag assets
- **Cleanup**: Remove unused files

### Startup Scripts

#### Windows (`webui.bat`)
```batch
@echo off
cd /d "%~dp0"
if not exist venv (
    python -m venv venv
)
call venv\Scripts\activate
pip install -r requirements.txt
streamlit run webui/Main.py --server.port 8501
pause
```

#### Linux/Mac (`webui.sh`)
```bash
#!/bin/bash
cd "$(dirname "$0")"
if [ ! -d "venv" ]; then
    python3 -m venv venv
fi
source venv/bin/activate
pip install -r requirements.txt
streamlit run webui/Main.py --server.port 8501
```

## Vue.js Frontend (`frontend/`)

### Modern SPA Interface

The Vue.js frontend provides a more modern, responsive user experience.

#### Project Structure
```
frontend/
├── package.json          # Node.js dependencies
├── vite.config.js        # Vite build configuration
├── tailwind.config.js    # Tailwind CSS configuration
├── index.html            # Main HTML template
└── src/
    ├── components/       # Vue components
    ├── views/           # Page views
    ├── stores/          # State management
    ├── router/          # Vue Router configuration
    └── assets/          # Static assets
```

#### Key Features
- **Responsive Design**: Mobile-first responsive layout
- **Real-time Updates**: WebSocket integration for live progress
- **Modern UI**: Clean, intuitive interface design
- **Component-based**: Reusable Vue.js components
- **State Management**: Centralized application state

#### Development Setup
```bash
cd frontend
npm install
npm run dev  # Development server
npm run build  # Production build
```

#### Component Architecture
```javascript
// Main video generation component
<template>
  <div class="video-generator">
    <VideoForm @submit="createVideo" />
    <ProgressTracker :task-id="currentTaskId" />
    <ResultsDisplay :results="generationResults" />
  </div>
</template>

<script>
import VideoForm from './components/VideoForm.vue'
import ProgressTracker from './components/ProgressTracker.vue'
import ResultsDisplay from './components/ResultsDisplay.vue'

export default {
  components: {
    VideoForm,
    ProgressTracker,
    ResultsDisplay
  },
  // Component logic
}
</script>
```

### API Integration

#### HTTP Client Setup
```javascript
// API client configuration
import axios from 'axios'

const apiClient = axios.create({
  baseURL: process.env.VUE_APP_API_BASE_URL || 'http://localhost:8080',
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json'
  }
})

// Request interceptor for authentication
apiClient.interceptors.request.use(config => {
  const token = localStorage.getItem('auth_token')
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})
```

#### WebSocket Integration
```javascript
// Real-time progress updates
class TaskProgressSocket {
  constructor(taskId) {
    this.taskId = taskId
    this.ws = new WebSocket(`ws://localhost:8080/ws/tasks/${taskId}`)
    this.setupEventHandlers()
  }
  
  setupEventHandlers() {
    this.ws.onmessage = (event) => {
      const update = JSON.parse(event.data)
      this.onProgressUpdate(update)
    }
    
    this.ws.onerror = (error) => {
      console.error('WebSocket error:', error)
    }
  }
  
  onProgressUpdate(update) {
    // Update UI with progress information
    this.$emit('progress-update', update)
  }
}
```

## User Interface Features

### Video Generation Workflow

#### Step 1: Input Configuration
- **Topic Input**: Text field for video subject
- **Format Selection**: Aspect ratio dropdown
- **Language Selection**: Supported language options
- **Voice Selection**: Available TTS voices

#### Step 2: Advanced Options
- **Script Options**: Auto-generate or manual input
- **Material Options**: Source selection and custom uploads
- **Audio Options**: Voice settings and background music
- **Visual Options**: Subtitle styling and positioning

#### Step 3: Generation Process
- **Progress Tracking**: Real-time progress bar
- **Step Indicators**: Current processing step
- **Time Estimates**: Estimated completion time
- **Cancel Option**: Ability to cancel generation

#### Step 4: Results and Download
- **Video Preview**: Embedded video player
- **Download Options**: Multiple format options
- **Sharing**: Direct sharing to social platforms
- **History**: Access to previous generations

### User Experience Features

#### Responsive Design
- **Mobile Support**: Optimized for mobile devices
- **Tablet Support**: Touch-friendly interface
- **Desktop Support**: Full-featured desktop experience

#### Accessibility
- **Keyboard Navigation**: Full keyboard accessibility
- **Screen Reader Support**: ARIA labels and descriptions
- **High Contrast**: Support for high contrast themes
- **Font Scaling**: Adjustable font sizes

#### Internationalization
- **Multi-language UI**: Interface available in multiple languages
- **RTL Support**: Right-to-left language support
- **Locale-specific**: Date, time, and number formatting

### Error Handling and User Feedback

#### Error Display
```javascript
// Error notification system
const showError = (message, details = null) => {
  toast.error({
    title: 'Generation Failed',
    message: message,
    details: details,
    duration: 5000,
    actions: [
      { label: 'Retry', action: retryGeneration },
      { label: 'Report', action: reportError }
    ]
  })
}
```

#### Success Feedback
- **Completion Notifications**: Success messages with results
- **Progress Celebrations**: Milestone achievement indicators
- **Sharing Prompts**: Encourage sharing of successful generations

#### Loading States
- **Skeleton Screens**: Placeholder content during loading
- **Progress Indicators**: Visual progress representation
- **Estimated Times**: Time remaining estimates

## Deployment and Configuration

### Streamlit Deployment
```python
# Streamlit configuration
[server]
port = 8501
address = "0.0.0.0"
enableCORS = true
enableXsrfProtection = false

[theme]
primaryColor = "#FF6B6B"
backgroundColor = "#FFFFFF"
secondaryBackgroundColor = "#F0F2F6"
textColor = "#262730"
```

### Vue.js Production Build
```bash
# Build for production
npm run build

# Serve with nginx
server {
    listen 80;
    server_name yourdomain.com;
    
    location / {
        root /path/to/frontend/dist;
        try_files $uri $uri/ /index.html;
    }
    
    location /api/ {
        proxy_pass http://localhost:8080;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### Environment Configuration
```javascript
// Environment variables
VUE_APP_API_BASE_URL=http://localhost:8080
VUE_APP_WS_BASE_URL=ws://localhost:8080
VUE_APP_ENABLE_ANALYTICS=false
VUE_APP_SENTRY_DSN=your_sentry_dsn
```

This comprehensive web interface system provides users with multiple options for interacting with MoneyPrinterTurbo, from simple form-based interfaces to modern, responsive web applications.
