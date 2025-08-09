# MoneyPrinter NoCost - Development Guide

## 🚀 **Getting Started**

### **Prerequisites**
- Python 3.8+ 
- Node.js 16+
- Git
- Docker (optional)

### **Quick Setup**
```bash
# Clone repository
git clone https://github.com/leductu204/money_printer_nocost.git
cd money_printer_nocost

# Setup backend
pip install -r requirements.txt

# Setup frontend
cd frontend
npm install
cd ..

# Configure environment
cp config/.env.example .env
# Edit .env with your API keys

# Run application
python backend/main.py  # Backend
cd frontend && npm run dev  # Frontend
```

## 📁 **Project Structure**

### **Backend Structure**
```
backend/
├── api/v1/endpoints/     # API controllers
├── core/
│   ├── services/         # Business logic
│   ├── models/           # Data models
│   ├── utils/            # Utilities
│   └── exceptions/       # Custom exceptions
├── infrastructure/       # External integrations
├── config/              # Configuration
└── main.py              # Entry point
```

### **Development Workflow**
```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│   Feature   │───▶│    Test     │───▶│   Deploy    │
│ Development │    │   & Review  │    │             │
└─────────────┘    └─────────────┘    └─────────────┘
```

## 🛠️ **Development Tools**

### **Code Quality**
```bash
# Format code
black backend/
isort backend/

# Lint code
flake8 backend/
mypy backend/

# Run all quality checks
pre-commit run --all-files
```

### **Testing**
```bash
# Unit tests
pytest tests/unit/

# Integration tests  
pytest tests/integration/

# Coverage report
pytest --cov=backend tests/
```

## 🏗️ **Adding New Features**

### **1. API Endpoint**
```python
# backend/api/v1/endpoints/new_feature.py
from fastapi import APIRouter, Depends
from backend.core.services.new_service import NewService

router = APIRouter()

@router.post("/new-endpoint")
async def new_endpoint(
    request: NewRequest,
    service: NewService = Depends(get_new_service)
):
    return await service.process(request)
```

### **2. Service Layer**
```python
# backend/core/services/new_service.py
from backend.core.models.schemas.new_schema import NewRequest
from backend.infrastructure.external.providers.new_provider import NewProvider

class NewService:
    def __init__(self, provider: NewProvider):
        self.provider = provider
    
    async def process(self, request: NewRequest):
        # Business logic here
        return await self.provider.execute(request)
```

### **3. Data Models**
```python
# backend/core/models/schemas/new_schema.py
from pydantic import BaseModel, Field

class NewRequest(BaseModel):
    field1: str = Field(..., description="Required field")
    field2: int = Field(default=10, ge=1, le=100)
    
class NewResponse(BaseModel):
    result: str
    status: str
```

### **4. Infrastructure Provider**
```python
# backend/infrastructure/external/providers/new_provider.py
from backend.infrastructure.external.providers.base_provider import BaseProvider

class NewProvider(BaseProvider):
    async def execute(self, request):
        # External API integration
        pass
```

## 🧪 **Testing Guidelines**

### **Unit Tests**
```python
# tests/unit/services/test_new_service.py
import pytest
from backend.core.services.new_service import NewService

class TestNewService:
    @pytest.fixture
    def service(self):
        return NewService(mock_provider)
    
    async def test_process_success(self, service):
        result = await service.process(valid_request)
        assert result.status == "success"
```

### **Integration Tests**
```python
# tests/integration/api/test_new_endpoint.py
import pytest
from httpx import AsyncClient

async def test_new_endpoint(client: AsyncClient):
    response = await client.post("/api/v1/new-endpoint", json={
        "field1": "test",
        "field2": 5
    })
    assert response.status_code == 200
```

## 🔧 **Configuration Management**

### **Environment Variables**
```bash
# .env file structure
# Required
GOOGLE_CLIENT_ID=your_client_id
GEMINI_API_KEY=your_api_key

# Optional
DEBUG=true
LOG_LEVEL=INFO
```

### **Adding New Configuration**
```python
# backend/config/settings.py
def get_new_setting():
    return os.getenv("NEW_SETTING", "default_value")
```

## 📊 **Logging and Debugging**

### **Logging Setup**
```python
from loguru import logger

# In service methods
logger.info("Processing request", extra={"user_id": user.id})
logger.error("Failed to process", extra={"error": str(e)})
```

### **Debug Mode**
```bash
# Enable debug mode
export DEBUG=true
python backend/main.py
```

## 🔄 **Database Operations**

### **Adding Models**
```python
# backend/core/models/database/new_model.py
from sqlalchemy import Column, Integer, String
from backend.infrastructure.database.connection import Base

class NewModel(Base):
    __tablename__ = "new_table"
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
```

### **Migrations**
```bash
# Create migration
alembic revision --autogenerate -m "Add new model"

# Apply migration
alembic upgrade head
```

## 🚀 **Deployment**

### **Local Development**
```bash
# Backend
cd backend
uvicorn main:app --reload --host 0.0.0.0 --port 8080

# Frontend
cd frontend  
npm run dev
```

### **Docker Development**
```bash
# Build and run
docker-compose -f docker/docker-compose.yml up --build

# Development with hot reload
docker-compose -f docker/docker-compose.dev.yml up
```

### **Production Deployment**
```bash
# Build production images
docker build -f docker/Dockerfile.backend -t money-printer-backend .
docker build -f docker/Dockerfile.frontend -t money-printer-frontend .

# Deploy
docker-compose -f docker/docker-compose.prod.yml up -d
```

## 🔍 **Debugging Tips**

### **Common Issues**

#### **Import Errors**
```python
# Wrong
from app.services.llm import LLMService

# Correct
from backend.core.services.ai.llm_service import LLMService
```

#### **Path Issues**
```python
# Wrong
path = "resource/fonts/font.ttf"

# Correct  
path = "shared/assets/fonts/font.ttf"
```

#### **Configuration Issues**
```bash
# Check environment loading
python -c "import os; print(os.getenv('GEMINI_API_KEY'))"

# Verify config file
python scripts/development/test_config.py
```

## 📝 **Code Style Guidelines**

### **Python Style**
- Follow PEP 8
- Use type hints
- Document functions with docstrings
- Keep functions small and focused

### **Naming Conventions**
- Classes: `PascalCase`
- Functions/variables: `snake_case`
- Constants: `UPPER_SNAKE_CASE`
- Files: `snake_case.py`

### **Import Organization**
```python
# Standard library
import os
import sys

# Third-party
from fastapi import FastAPI
from pydantic import BaseModel

# Local imports
from backend.core.services import service_module
from backend.config.settings import config
```

## 🔄 **Git Workflow**

### **Branch Strategy**
```bash
# Feature development
git checkout -b feature/new-feature
git commit -m "feat: add new feature"
git push origin feature/new-feature

# Create pull request
# After review and approval, merge to main
```

### **Commit Messages**
```bash
# Format: type(scope): description
feat(api): add new video generation endpoint
fix(auth): resolve token validation issue
docs(readme): update installation instructions
test(services): add unit tests for video service
```

## 📚 **Resources**

### **Documentation**
- [Architecture Guide](../architecture/ARCHITECTURE.md)
- [API Documentation](../api/)
- [Deployment Guide](../deployment/)

### **External Resources**
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Pydantic Documentation](https://pydantic-docs.helpmanual.io/)
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org/)

## 🆘 **Getting Help**

1. Check existing documentation
2. Search GitHub issues
3. Create new issue with:
   - Clear description
   - Steps to reproduce
   - Expected vs actual behavior
   - Environment details
