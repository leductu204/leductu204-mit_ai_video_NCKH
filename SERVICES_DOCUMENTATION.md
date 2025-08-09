# MoneyPrinterTurbo - Services Module Documentation

## Overview

The services module (`app/services/`) contains the core business logic for MoneyPrinterTurbo. Each service handles a specific aspect of the video generation pipeline, from script creation to final video composition.

## Service Architecture

### Service Dependencies
```
Task Service (Orchestrator)
├── LLM Service (Script & Keywords)
├── Material Service (Video Sourcing)
├── Voice Service (Audio Generation)
├── Video Service (Composition)
├── Subtitle Service (Text Overlay)
└── State Service (Progress Tracking)
```

## Core Services

### 1. LLM Service (`llm.py`)

**Purpose**: Integrates with multiple Large Language Model providers for content generation.

#### Key Functions

##### `_generate_response(prompt: str) -> str`
- Core function for LLM interaction
- Handles provider-specific authentication and API calls
- Supports retry logic and error handling

##### `generate_script(video_subject, language, paragraph_number, min_chars=None, max_chars=None) -> str`
- Generates engaging video scripts based on topics
- Supports multiple languages and customizable length
- Uses optimized prompts for video content creation

##### `generate_terms(video_subject, video_script, amount=5) -> List[str]`
- Extracts relevant keywords for video material search
- Analyzes script content to identify visual concepts
- Returns prioritized list of search terms

#### Supported Providers
- **OpenAI**: GPT-3.5, GPT-4 models
- **Google Gemini**: Gemini 1.5 Flash, Gemini 2.0 Flash
- **Moonshot**: Chinese LLM provider
- **Qwen**: Alibaba's Tongyi Qianwen
- **DeepSeek**: DeepSeek Chat models
- **Azure OpenAI**: Enterprise OpenAI deployment
- **G4F**: Free GPT alternative
- **Ollama**: Local LLM deployment

#### Configuration Example
```python
# Provider selection in config.toml
llm_provider = "gemini"
gemini_api_key = "your_api_key"
gemini_model_name = "gemini-2.0-flash-exp"
```

### 2. Voice Service (`voice.py`)

**Purpose**: Handles text-to-speech conversion and audio processing.

#### Key Functions

##### `get_all_voices() -> List[Dict]`
- Returns available TTS voices from all providers
- Includes voice metadata (language, gender, style)
- Supports filtering by language and characteristics

##### `tts_generate(text, voice_name, voice_rate=1.0, voice_volume=1.0) -> Tuple[str, float]`
- Converts text to speech audio
- Returns audio file path and duration
- Supports voice customization (rate, volume)

##### `get_audio_duration(sub_maker) -> float`
- Calculates total audio duration from subtitle data
- Used for video timing synchronization
- Handles edge cases and error conditions

#### Supported TTS Providers
- **Edge TTS**: Microsoft's cloud TTS service
  - High-quality voices in multiple languages
  - No API key required
  - Built-in subtitle timing
- **Gemini TTS**: Google's TTS via Gemini API
  - Natural-sounding voices
  - Requires Gemini API key
  - Advanced voice synthesis

#### Voice Selection
```python
# Available voice categories
voices = {
    "edge": ["zh-CN-XiaoxiaoNeural", "en-US-JennyNeural", ...],
    "gemini": ["en-US-Journey-D", "en-US-Journey-F", ...]
}
```

### 3. Video Service (`video.py`)

**Purpose**: Core video composition and rendering engine.

#### Key Functions

##### `generate_video(task_id, params) -> str`
- Main video generation orchestrator
- Combines all video elements (clips, audio, subtitles)
- Handles aspect ratio conversion and scaling
- Returns path to final video file

##### `combine_videos(combined_video_path, video_paths, video_aspect, video_concat_mode, video_transition_mode, max_clip_duration, threads=2) -> str`
- Merges multiple video clips into single video
- Supports different concatenation modes (random, sequential)
- Applies transition effects between clips
- Optimizes for specified aspect ratio

##### `add_subtitles(video_path, subtitle_path, output_path, font_path, font_size, primary_color, outline_color, outline_width, alignment) -> str`
- Overlays subtitles on video
- Supports custom fonts and styling
- Handles subtitle positioning and timing
- Applies text effects (outline, shadow)

##### `add_background_music(video_path, audio_path, output_path, background_volume=0.1) -> str`
- Mixes background music with video audio
- Balances voice and music volumes
- Handles audio synchronization
- Supports fade in/out effects

#### Video Processing Features
- **Aspect Ratio Support**: 16:9 (landscape), 9:16 (portrait), 1:1 (square)
- **Transition Effects**: Fade, slide, shuffle transitions
- **Text Rendering**: Custom fonts, colors, positioning
- **Audio Mixing**: Voice, music, and effects balancing
- **Performance Optimization**: Multi-threaded processing

### 4. Material Service (`material.py`)

**Purpose**: Sources and manages video materials from external APIs.

#### Key Functions

##### `search_videos_pexels(search_term, minimum_duration, video_aspect) -> List[MaterialInfo]`
- Searches Pexels API for relevant video clips
- Filters by duration, aspect ratio, and quality
- Handles API rate limiting and key rotation
- Returns structured material information

##### `search_videos_pixabay(search_term, minimum_duration, video_aspect) -> List[MaterialInfo]`
- Searches Pixabay API for video content
- Similar functionality to Pexels search
- Alternative source for material diversity

##### `download_video(material_info, save_dir) -> str`
- Downloads video materials to local storage
- Implements caching to avoid re-downloads
- Handles download failures and retries
- Manages storage organization

#### Material Management Features
- **Multi-Source Support**: Pexels and Pixabay integration
- **Intelligent Caching**: Avoids duplicate downloads
- **Quality Filtering**: Ensures minimum duration and resolution
- **API Key Rotation**: Prevents rate limiting issues

### 5. Task Service (`task.py`)

**Purpose**: Orchestrates the complete video generation workflow.

#### Key Functions

##### `generate_script(task_id, params) -> str`
- First step in video generation pipeline
- Calls LLM service for script creation
- Updates task state with progress
- Handles script validation and fallbacks

##### `generate_terms(task_id, params, video_script) -> List[str]`
- Extracts keywords from generated script
- Uses LLM service for intelligent term extraction
- Validates and filters search terms
- Updates task progress

##### `generate_materials(task_id, params, video_terms) -> List[MaterialInfo]`
- Sources video materials based on keywords
- Calls material service for content search
- Handles material selection and validation
- Manages download and caching

##### `generate_audio(task_id, params, video_script) -> Tuple[str, float]`
- Converts script to audio narration
- Uses voice service for TTS generation
- Handles audio processing and optimization
- Returns audio path and timing information

##### `generate_video(task_id, params, video_script, video_terms, video_materials, audio_file, audio_duration) -> str`
- Final video composition step
- Combines all elements using video service
- Handles final rendering and optimization
- Returns completed video path

#### Workflow Management
- **State Tracking**: Progress updates throughout pipeline
- **Error Handling**: Graceful failure recovery
- **Resource Management**: Cleanup of temporary files
- **Concurrent Processing**: Supports multiple simultaneous tasks

### 6. Subtitle Service (`subtitle.py`)

**Purpose**: Handles subtitle generation and synchronization.

#### Key Functions
- **Subtitle Generation**: Creates timed subtitles from audio
- **Format Support**: SRT, VTT subtitle formats
- **Synchronization**: Aligns text with audio timing
- **Styling**: Applies visual formatting to subtitles

### 7. State Service (`state.py`)

**Purpose**: Manages task state and progress tracking.

#### Key Functions
- **Task Creation**: Initializes new video generation tasks
- **Progress Updates**: Tracks completion of pipeline steps
- **Error Logging**: Records failures and error details
- **Cleanup**: Manages task lifecycle and resource cleanup

#### State Management Options
- **In-Memory**: Fast, single-instance deployment
- **Redis**: Distributed, multi-instance deployment
- **Persistence**: Task state survives application restarts

## Service Integration Patterns

### Error Handling
```python
try:
    result = service_function(params)
    sm.state.update_task(task_id, state=const.TASK_STATE_SUCCESS)
    return result
except Exception as e:
    sm.state.update_task(task_id, state=const.TASK_STATE_FAILED, error=str(e))
    logger.error(f"Service error: {e}")
    raise
```

### Progress Tracking
```python
# Update task progress
sm.state.update_task(task_id, state=const.TASK_STATE_PROCESSING, progress=50)

# Add step completion
sm.state.update_task(task_id, completed_steps=["script", "materials"])
```

### Resource Management
```python
# Cleanup temporary files
def cleanup_task_files(task_id):
    task_dir = utils.task_dir(task_id)
    if os.path.exists(task_dir):
        shutil.rmtree(task_dir)
```

## Performance Considerations

### Optimization Strategies
1. **Caching**: Video materials cached to avoid re-downloads
2. **Parallel Processing**: Multiple video clips processed simultaneously
3. **Memory Management**: Large video files processed in chunks
4. **API Rate Limiting**: Intelligent request throttling

### Scalability Features
1. **Concurrent Tasks**: Configurable limits for simultaneous processing
2. **Resource Monitoring**: Memory and CPU usage tracking
3. **Load Balancing**: Redis-based task distribution
4. **Cleanup Automation**: Automatic removal of old files

This service architecture provides a robust, scalable foundation for automated video generation while maintaining clean separation of concerns and extensibility for future enhancements.
