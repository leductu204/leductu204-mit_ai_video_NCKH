# MoneyPrinterTurbo - Code Structure Summary

## Directory Tree with Explanations

```
MoneyPrinterTurbo/
├── main.py                     # Application entry point (FastAPI server)
├── config.toml                 # Main configuration file
├── config.example.toml         # Configuration template
├── requirements.txt            # Python dependencies
├── Dockerfile                  # Docker containerization
├── docker-compose.yml          # Docker Compose configuration
├── webui.sh / webui.bat       # Web UI startup scripts
│
├── app/                        # Core application package
│   ├── __init__.py
│   ├── asgi.py                # FastAPI application factory
│   ├── router.py              # Main API router configuration
│   │
│   ├── config/                # Configuration management
│   │   ├── __init__.py
│   │   └── config.py          # TOML config loader and validation
│   │
│   ├── controllers/           # API endpoint handlers (MVC Controllers)
│   │   ├── base.py           # Base controller with common functionality
│   │   ├── auth_controller.py # Authentication endpoints
│   │   ├── admin_controller.py# Administrative endpoints
│   │   ├── ping.py           # Health check endpoints
│   │   │
│   │   ├── manager/          # Task management systems
│   │   │   ├── base_manager.py    # Abstract task manager interface
│   │   │   ├── memory_manager.py  # In-memory task management
│   │   │   └── redis_manager.py   # Redis-based task management
│   │   │
│   │   └── v1/               # API version 1 endpoints
│   │       ├── base.py       # V1 base router configuration
│   │       ├── video.py      # Video generation endpoints
│   │       ├── llm.py        # LLM service endpoints
│   │       └── admin.py      # Admin endpoints
│   │
│   ├── models/               # Data models and schemas
│   │   ├── __init__.py
│   │   ├── schema.py         # Pydantic models for API validation
│   │   ├── const.py          # Application constants and enums
│   │   ├── exception.py      # Custom exception classes
│   │   └── credit_pricing.py # Credit system models
│   │
│   ├── services/             # Business logic layer
│   │   ├── __init__.py
│   │   ├── llm.py           # LLM integration service
│   │   ├── voice.py         # Text-to-speech service
│   │   ├── video.py         # Video composition service
│   │   ├── material.py      # Video material sourcing service
│   │   ├── subtitle.py      # Subtitle generation service
│   │   ├── task.py          # Task orchestration service
│   │   ├── state.py         # Task state management
│   │   │
│   │   └── utils/           # Service utilities
│   │       └── video_effects.py # Video effect implementations
│   │
│   └── utils/               # General utilities
│       └── utils.py         # Common utility functions
│
├── webui/                   # Streamlit web interface
│   ├── Main.py             # Streamlit main application
│   ├── ffmpeg_settings.py  # FFMPEG configuration for WebUI
│   └── i18n/               # Internationalization files
│
├── frontend/               # Vue.js frontend (optional)
│   ├── package.json        # Node.js dependencies
│   ├── vite.config.js      # Vite build configuration
│   ├── index.html          # Main HTML template
│   └── src/                # Vue.js source code
│
├── storage/                # Generated content storage
│   ├── cache_videos/       # Downloaded video materials cache
│   ├── converted_videos/   # Processed video files
│   ├── local_videos/       # User-uploaded videos
│   ├── tasks/              # Task-specific generated content
│   ├── temp/               # Temporary processing files
│   └── temp_fix/           # Temporary fix files
│
├── resource/               # Static resources
│   ├── fonts/              # Font files for text rendering
│   ├── public/             # Public assets
│   └── songs/              # Background music files
│
├── docs/                   # Documentation and assets
│   ├── api.jpg             # API interface screenshot
│   ├── webui.jpg           # Web UI screenshot
│   └── voice-list.txt      # Available voice list
│
└── sites/                  # Documentation site (VitePress)
    ├── package.json        # Site dependencies
    ├── tsconfig.json       # TypeScript configuration
    └── docs/               # Documentation source
```

## Key Classes and Their Responsibilities

### Service Layer Classes

#### LLM Service (`app/services/llm.py`)
- **Purpose**: Manages integration with multiple Large Language Model providers
- **Key Functions**:
  - `_generate_response()`: Core LLM response generation
  - `generate_script()`: Video script generation
  - `generate_terms()`: Keyword extraction for video search
- **Supported Providers**: OpenAI, Gemini, Moonshot, Qwen, DeepSeek, Azure OpenAI, G4F

#### Voice Service (`app/services/voice.py`)
- **Purpose**: Handles text-to-speech conversion and audio processing
- **Key Functions**:
  - `get_all_voices()`: Retrieve available TTS voices
  - `tts_generate()`: Generate speech audio from text
  - `get_audio_duration()`: Calculate audio timing for synchronization
- **Supported TTS**: Edge TTS, Gemini TTS

#### Video Service (`app/services/video.py`)
- **Purpose**: Core video composition and rendering engine
- **Key Functions**:
  - `generate_video()`: Main video generation orchestrator
  - `combine_videos()`: Merge multiple video clips
  - `add_subtitles()`: Overlay subtitles on video
  - `add_background_music()`: Mix background audio
- **Dependencies**: MoviePy, FFMPEG, ImageMagick

#### Material Service (`app/services/material.py`)
- **Purpose**: Sources and manages video materials from external APIs
- **Key Functions**:
  - `search_videos_pexels()`: Search Pexels for video clips
  - `search_videos_pixabay()`: Search Pixabay for video clips
  - `download_video()`: Download and cache video materials
- **Features**: API key rotation, rate limiting, caching

#### Task Service (`app/services/task.py`)
- **Purpose**: Orchestrates the complete video generation workflow
- **Key Functions**:
  - `generate_script()`: Script generation step
  - `generate_terms()`: Keyword generation step
  - `generate_materials()`: Material sourcing step
  - `generate_audio()`: Voice generation step
  - `generate_video()`: Final video composition step

### Controller Layer Classes

#### Video Controller (`app/controllers/v1/video.py`)
- **Purpose**: REST API endpoints for video generation
- **Key Endpoints**:
  - `POST /videos`: Create new video generation task
  - `GET /videos/{task_id}`: Get task status and results
  - `GET /voices`: List available TTS voices
  - `POST /audio`: Generate audio-only content

#### LLM Controller (`app/controllers/v1/llm.py`)
- **Purpose**: Direct access to LLM services
- **Key Endpoints**:
  - `POST /llm/script`: Generate video script
  - `POST /llm/terms`: Extract keywords

### Data Models

#### VideoParams (`app/models/schema.py`)
- **Purpose**: Main request model for video generation
- **Key Fields**:
  - `video_subject`: Topic or theme for the video
  - `video_aspect`: Video format (16:9, 9:16, 1:1)
  - `voice_name`: Selected TTS voice
  - `video_materials`: Optional pre-selected materials

#### MaterialInfo (`app/models/schema.py`)
- **Purpose**: Represents video material metadata
- **Key Fields**:
  - `provider`: Source platform (pexels, pixabay)
  - `url`: Download URL for the material
  - `duration`: Video clip duration in seconds

## Important Functions and Their Purposes

### Core Workflow Functions

1. **Script Generation** (`llm.generate_script()`)
   - Generates engaging video narratives based on user topics
   - Supports multiple languages and customizable length
   - Uses advanced prompting techniques for quality content

2. **Material Sourcing** (`material.search_videos_*()`)
   - Searches external APIs for relevant video content
   - Implements intelligent filtering based on duration and quality
   - Handles API rate limiting and key rotation

3. **Voice Synthesis** (`voice.tts_generate()`)
   - Converts text to natural-sounding speech
   - Provides timing information for subtitle synchronization
   - Supports multiple voice options and languages

4. **Video Composition** (`video.generate_video()`)
   - Combines all elements into final video
   - Handles aspect ratio conversion and scaling
   - Applies transitions, effects, and overlays

### Utility Functions

1. **Configuration Management** (`config.load_config()`)
   - Loads and validates TOML configuration
   - Handles environment-specific settings
   - Manages API key security

2. **Task State Management** (`state.py`)
   - Tracks video generation progress
   - Provides real-time status updates
   - Handles error recovery and cleanup

3. **File Management** (`utils.py`)
   - Organizes generated content storage
   - Manages temporary file cleanup
   - Handles file path resolution

## Data Flow Between Components

### Video Generation Pipeline
1. **Request Processing**: Controller validates input and creates task
2. **Script Generation**: LLM service creates video narrative
3. **Keyword Extraction**: LLM service identifies search terms
4. **Material Collection**: Material service downloads video clips
5. **Voice Generation**: Voice service creates audio narration
6. **Video Assembly**: Video service combines all elements
7. **Response Delivery**: Controller returns final video URL

### State Management Flow
1. **Task Creation**: Initial task state stored in memory/Redis
2. **Progress Updates**: Each service updates task status
3. **Error Handling**: Failed tasks marked with error details
4. **Cleanup**: Completed tasks cleaned up after retention period

### Configuration Flow
1. **Startup**: Configuration loaded from TOML file
2. **Validation**: Settings validated and defaults applied
3. **Service Initialization**: Services configured with loaded settings
4. **Runtime Updates**: Some settings can be updated without restart

This modular architecture ensures clean separation of concerns, making the codebase maintainable and extensible for future enhancements.
