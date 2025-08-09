# MoneyPrinterTurbo - Project Overview

## Main Purpose and Functionality

MoneyPrinterTurbo is an automated AI-powered video generation application that creates high-quality short videos from simple text prompts. The application takes a video topic or keywords as input and automatically generates:

- **Video Scripts**: AI-generated narratives based on the provided topic
- **Video Materials**: Automatically sourced video clips from platforms like Pexels and Pixabay
- **Voice Narration**: Text-to-speech conversion using various TTS providers
- **Subtitles**: Automatically generated and synchronized subtitles
- **Background Music**: Optional background music integration
- **Final Video**: Complete video composition with all elements combined

## Key Features and Capabilities

### Core Video Generation
- **Automated Script Generation**: Uses multiple LLM providers (OpenAI, Gemini, Moonshot, etc.) to create engaging video scripts
- **Multi-Source Material Collection**: Integrates with Pexels and Pixabay APIs for high-quality video footage
- **Advanced Voice Synthesis**: Supports Edge TTS and Gemini TTS for natural-sounding narration
- **Intelligent Subtitle Generation**: Automatic subtitle creation with customizable positioning and styling
- **Background Music Integration**: Random or custom background music with volume control

### Technical Features
- **Multiple Video Aspects**: Support for landscape (16:9), portrait (9:16), and square (1:1) formats
- **Flexible Video Composition**: Random or sequential video clip arrangement
- **Advanced Text Rendering**: Customizable fonts, colors, and text effects
- **Video Transitions**: Support for various transition effects between clips
- **Concurrent Processing**: Multi-threaded video generation with configurable limits

### API and Interface Options
- **RESTful API**: Complete FastAPI-based backend for programmatic access
- **Web Interface**: Streamlit-based user-friendly web UI
- **Task Management**: Redis-based or in-memory task state management
- **File Management**: Organized storage system for generated content

## High-Level Architecture Overview

### Application Structure
```
MoneyPrinterTurbo/
├── app/                    # Core application logic
│   ├── controllers/        # API endpoint handlers
│   ├── services/          # Business logic services
│   ├── models/            # Data models and schemas
│   ├── config/            # Configuration management
│   └── utils/             # Utility functions
├── webui/                 # Streamlit web interface
├── frontend/              # Vue.js frontend (optional)
├── storage/               # Generated content storage
├── resource/              # Static resources (fonts, music)
└── docs/                  # Documentation
```

### Core Components

#### 1. **Service Layer** (`app/services/`)
- **LLM Service** (`llm.py`): Handles script and keyword generation using various AI providers
- **Voice Service** (`voice.py`): Manages text-to-speech conversion and audio processing
- **Video Service** (`video.py`): Handles video composition, effects, and rendering
- **Material Service** (`material.py`): Manages video material sourcing from external APIs
- **Task Service** (`task.py`): Orchestrates the complete video generation workflow
- **Subtitle Service** (`subtitle.py`): Handles subtitle generation and synchronization

#### 2. **Controller Layer** (`app/controllers/`)
- **Video Controller** (`v1/video.py`): Main API endpoints for video generation
- **LLM Controller** (`v1/llm.py`): Endpoints for script and keyword generation
- **Admin Controller** (`admin_controller.py`): Administrative functions
- **Auth Controller** (`auth_controller.py`): Authentication and authorization

#### 3. **Data Models** (`app/models/`)
- **Schema** (`schema.py`): Pydantic models for request/response validation
- **Constants** (`const.py`): Application constants and enums
- **Exceptions** (`exception.py`): Custom exception handling

#### 4. **Configuration System** (`app/config/`)
- **Config Management** (`config.py`): TOML-based configuration loading and validation
- **Environment Variables**: Support for various deployment environments
- **API Key Management**: Secure handling of multiple API keys

### Data Flow Architecture

1. **Input Processing**: User provides video topic/keywords via API or Web UI
2. **Script Generation**: LLM service generates video script based on input
3. **Keyword Extraction**: AI extracts relevant search terms for material sourcing
4. **Material Collection**: Material service searches and downloads video clips
5. **Voice Generation**: Voice service converts script to audio with timing information
6. **Video Composition**: Video service combines materials, audio, and subtitles
7. **Output Delivery**: Final video is stored and made available for download

### Integration Points

#### External APIs
- **LLM Providers**: OpenAI, Google Gemini, Moonshot, Qwen, DeepSeek, Azure OpenAI
- **Video Sources**: Pexels API, Pixabay API
- **Voice Services**: Edge TTS, Gemini TTS
- **Optional Services**: Redis for state management, Whisper for subtitle generation

#### Storage Systems
- **Local Storage**: File-based storage for videos, audio, and temporary files
- **Task Storage**: Persistent task state management
- **Cache Management**: Efficient caching of downloaded materials

### Scalability Features
- **Concurrent Task Processing**: Configurable limits for simultaneous video generation
- **API Rate Limiting**: Built-in handling of external API rate limits
- **Resource Management**: Automatic cleanup and memory management
- **Modular Architecture**: Easy to extend with new providers and features

This architecture ensures MoneyPrinterTurbo can efficiently generate high-quality videos while maintaining flexibility for different use cases and deployment scenarios.
