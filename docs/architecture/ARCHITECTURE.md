# MoneyPrinter NoCost - Architecture Documentation

## 🏗️ **System Architecture**

MoneyPrinter NoCost follows a modern, layered architecture that separates concerns and promotes maintainability, scalability, and testability.

## 📐 **Architectural Layers**

### **1. API Layer** (`backend/api/`)
- **Purpose**: Handles HTTP requests and responses
- **Components**: FastAPI endpoints, middleware, routing
- **Responsibilities**:
  - Request validation and serialization
  - Authentication and authorization
  - Rate limiting and CORS
  - API versioning

### **2. Core Layer** (`backend/core/`)
- **Purpose**: Contains business logic and domain models
- **Components**: Services, models, utilities, exceptions
- **Responsibilities**:
  - Business rule implementation
  - Data validation and transformation
  - Domain model definitions
  - Cross-cutting concerns (logging, caching)

### **3. Infrastructure Layer** (`backend/infrastructure/`)
- **Purpose**: Handles external integrations and technical concerns
- **Components**: Database connections, external APIs, caching
- **Responsibilities**:
  - Data persistence
  - External service integration
  - Caching mechanisms
  - File storage

## 🔄 **Data Flow**

```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│   Frontend  │───▶│  API Layer  │───▶│ Core Layer  │───▶│Infrastructure│
│  (Vue.js)   │    │ (FastAPI)   │    │ (Services)  │    │ (External)  │
└─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘
       ▲                   ▲                   ▲                   ▲
       │                   │                   │                   │
       │            ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
       │            │ Middleware  │    │   Models    │    │  Providers  │
       │            │ (Auth/CORS) │    │ (Schemas)   │    │ (AI/Media)  │
       │            └─────────────┘    └─────────────┘    └─────────────┘
       │
       └─────────────────────────────────────────────────────────────────
                              Response
```

## 🧩 **Component Architecture**

### **API Endpoints** (`backend/api/v1/endpoints/`)
```python
# Example: Video endpoint
@router.post("/generate")
async def generate_video(
    request: VideoRequest,
    current_user: User = Depends(get_current_user)
) -> VideoResponse:
    # 1. Validate request
    # 2. Call service layer
    # 3. Return response
```

### **Service Layer** (`backend/core/services/`)
```python
# Example: Video service
class VideoService:
    def __init__(self, llm_service, tts_service, material_service):
        self.llm_service = llm_service
        self.tts_service = tts_service
        self.material_service = material_service
    
    async def generate_video(self, request: VideoRequest) -> Video:
        # 1. Generate script using LLM
        # 2. Generate voice using TTS
        # 3. Fetch video materials
        # 4. Compose final video
```

### **Infrastructure Providers** (`backend/infrastructure/external/providers/`)
```python
# Example: Gemini provider
class GeminiProvider(BaseLLMProvider):
    async def generate_text(self, prompt: str) -> str:
        # Implementation for Gemini API
        
class PexelsProvider(BaseMediaProvider):
    async def search_videos(self, query: str) -> List[Video]:
        # Implementation for Pexels API
```

## 🔌 **Dependency Injection**

The system uses FastAPI's dependency injection for loose coupling:

```python
# Dependencies
def get_llm_service() -> LLMService:
    return LLMService(provider=get_gemini_provider())

def get_video_service() -> VideoService:
    return VideoService(
        llm_service=get_llm_service(),
        tts_service=get_tts_service(),
        material_service=get_material_service()
    )

# Endpoint
@router.post("/generate")
async def generate_video(
    request: VideoRequest,
    video_service: VideoService = Depends(get_video_service)
):
    return await video_service.generate_video(request)
```

## 🗄️ **Data Architecture**

### **Database Models** (`backend/core/models/database/`)
- User management
- Video metadata
- Task tracking
- Credit system

### **API Schemas** (`backend/core/models/schemas/`)
- Request/response models
- Validation rules
- Serialization logic

### **Enums and Constants** (`backend/core/models/enums/`)
- Video types and formats
- Provider configurations
- Status codes

## 🔐 **Security Architecture**

### **Authentication Flow**
1. Google OAuth integration
2. JWT token generation
3. Token validation middleware
4. Role-based access control

### **Authorization Layers**
- Endpoint-level permissions
- Resource-level access control
- Admin-only operations

## 🚀 **Scalability Considerations**

### **Horizontal Scaling**
- Stateless service design
- External session storage (Redis)
- Load balancer compatibility

### **Vertical Scaling**
- Async/await throughout
- Connection pooling
- Resource optimization

### **Caching Strategy**
- Redis for session data
- In-memory caching for frequently accessed data
- CDN for static assets

## 🧪 **Testing Architecture**

### **Test Pyramid**
```
        ┌─────────────┐
        │     E2E     │  ← Few, high-level tests
        │   Tests     │
        └─────────────┘
      ┌─────────────────┐
      │  Integration    │  ← Medium number of tests
      │     Tests       │
      └─────────────────┘
    ┌─────────────────────┐
    │    Unit Tests       │  ← Many, fast tests
    └─────────────────────┘
```

### **Test Structure**
- `tests/unit/` - Service and model tests
- `tests/integration/` - API and database tests
- `tests/e2e/` - Full workflow tests

## 📊 **Monitoring and Observability**

### **Logging Strategy**
- Structured logging with Loguru
- Request/response logging
- Error tracking and alerting

### **Metrics Collection**
- API response times
- Success/failure rates
- Resource utilization

## 🔄 **CI/CD Architecture**

### **Pipeline Stages**
1. **Lint & Format** - Code quality checks
2. **Test** - Unit and integration tests
3. **Build** - Docker image creation
4. **Deploy** - Environment deployment

### **Environment Strategy**
- **Development** - Local development
- **Staging** - Pre-production testing
- **Production** - Live environment

## 🐳 **Deployment Architecture**

### **Containerization**
```dockerfile
# Multi-stage build
FROM node:18 AS frontend-build
# Build frontend

FROM python:3.11-slim AS backend
# Setup backend

FROM nginx:alpine AS production
# Serve static files and proxy API
```

### **Service Composition**
```yaml
# docker-compose.yml
services:
  backend:
    build: ./docker/Dockerfile.backend
  frontend:
    build: ./docker/Dockerfile.frontend
  redis:
    image: redis:alpine
  nginx:
    image: nginx:alpine
```

## 🔧 **Configuration Management**

### **Environment-based Configuration**
- `.env` files for secrets
- `config.toml` for application settings
- Environment variable overrides

### **Feature Flags**
- Provider switching
- Experimental features
- A/B testing capabilities

## 📈 **Performance Optimization**

### **Backend Optimizations**
- Async processing for I/O operations
- Connection pooling for databases
- Caching for expensive operations

### **Frontend Optimizations**
- Code splitting and lazy loading
- Asset optimization
- CDN integration

## 🔮 **Future Architecture Considerations**

### **Microservices Migration**
- Service decomposition strategy
- API gateway implementation
- Service mesh adoption

### **Event-Driven Architecture**
- Message queue integration
- Event sourcing patterns
- CQRS implementation

### **Cloud-Native Features**
- Kubernetes deployment
- Auto-scaling capabilities
- Serverless functions
