# MoneyPrinter NoCost - Migration Guide

## 🎯 **Overview**

This guide helps developers migrate from the old codebase structure to the new organized structure. The restructuring improves maintainability, follows Python best practices, and makes the codebase more scalable.

## 📁 **Directory Structure Changes**

### **Before (Old Structure)**
```
MoneyPrinterTurbo/
├── app/
│   ├── controllers/
│   ├── services/
│   ├── models/
│   ├── config/
│   └── utils/
├── frontend/
├── resource/
├── webui/
├── main.py
└── config.toml
```

### **After (New Structure)**
```
money_printer_nocost/
├── backend/                    # Backend application
│   ├── api/v1/endpoints/      # API controllers
│   ├── core/services/         # Business logic
│   ├── core/models/           # Data models
│   ├── infrastructure/        # External integrations
│   ├── config/               # Configuration
│   └── main.py               # Entry point
├── frontend/                  # Frontend application (unchanged)
├── shared/assets/            # Shared resources
├── tests/                    # Test suite
├── scripts/                  # Utility scripts
├── docs/                     # Documentation
└── config/                   # Configuration files
```

## 🔄 **File Mapping**

### **API Controllers**
| Old Path | New Path |
|----------|----------|
| `app/controllers/v1/admin.py` | `backend/api/v1/endpoints/admin.py` |
| `app/controllers/v1/video.py` | `backend/api/v1/endpoints/video.py` |
| `app/controllers/v1/llm.py` | `backend/api/v1/endpoints/llm.py` |
| `app/controllers/ping.py` | `backend/api/v1/endpoints/health.py` |
| `app/controllers/auth_controller.py` | `backend/api/v1/endpoints/auth.py` |
| `app/router.py` | `backend/api/v1/router.py` |

### **Core Services**
| Old Path | New Path |
|----------|----------|
| `app/services/llm.py` | `backend/core/services/ai/llm_service.py` |
| `app/services/voice.py` | `backend/core/services/ai/tts_service.py` |
| `app/services/subtitle.py` | `backend/core/services/ai/subtitle_service.py` |
| `app/services/video.py` | `backend/core/services/media/video_service.py` |
| `app/services/material.py` | `backend/core/services/media/material_service.py` |
| `app/services/task.py` | `backend/core/services/task_service.py` |
| `app/services/database_service.py` | `backend/core/services/storage/database_service.py` |

### **Models and Schemas**
| Old Path | New Path |
|----------|----------|
| `app/models/database_models.py` | `backend/core/models/database/models.py` |
| `app/models/schema.py` | `backend/core/models/schemas/common.py` |
| `app/models/const.py` | `backend/core/models/enums/constants.py` |
| `app/models/exception.py` | `backend/core/exceptions/base.py` |

### **Configuration and Utils**
| Old Path | New Path |
|----------|----------|
| `app/config/config.py` | `backend/config/settings.py` |
| `app/utils/utils.py` | `backend/core/utils/helpers/common.py` |
| `app/database.py` | `backend/infrastructure/database/connection.py` |

### **Shared Resources**
| Old Path | New Path |
|----------|----------|
| `resource/fonts/` | `shared/assets/fonts/` |
| `resource/songs/` | `shared/assets/music/` |
| `resource/public/` | `shared/assets/templates/` |

### **Scripts and Tools**
| Old Path | New Path |
|----------|----------|
| `migrate.py` | `scripts/database/migrate.py` |
| `test_config.py` | `scripts/development/test_config.py` |
| `webui.bat` | `scripts/development/webui.bat` |
| `webui.sh` | `scripts/development/webui.sh` |

## 📝 **Import Statement Updates**

### **Common Import Changes**

#### **Configuration**
```python
# Old
from app.config import config

# New
from backend.config.settings import config
```

#### **Services**
```python
# Old
from app.services.llm import LLMService
from app.services.video import VideoService

# New
from backend.core.services.ai.llm_service import LLMService
from backend.core.services.media.video_service import VideoService
```

#### **Models**
```python
# Old
from app.models.schema import VideoRequest
from app.models.database_models import User

# New
from backend.core.models.schemas.common import VideoRequest
from backend.core.models.database.models import User
```

#### **Utilities**
```python
# Old
from app.utils import utils

# New
from backend.core.utils.helpers import common as utils
```

#### **Exceptions**
```python
# Old
from app.models.exception import HttpException

# New
from backend.core.exceptions.base import HttpException
```

## 🚀 **Running the Application**

### **Development Mode**

#### **Backend**
```bash
# Old
python main.py

# New
cd backend
python main.py
# OR from project root:
python -m backend.main
```

#### **Frontend** (unchanged)
```bash
cd frontend
npm run dev
```

### **Production Mode**
```bash
# Backend
cd backend
uvicorn main:app --host 0.0.0.0 --port 8080

# OR using the new structure
uvicorn backend.main:app --host 0.0.0.0 --port 8080
```

## 🔧 **Configuration Updates**

### **Environment Variables**
No changes to environment variables. The `.env` file remains at the project root and is loaded correctly.

### **Path References**
Update any hardcoded paths in your configuration:

```python
# Old
RESOURCE_PATH = "resource/fonts"

# New  
RESOURCE_PATH = "shared/assets/fonts"
```

## 🧪 **Testing**

### **Running Tests**
```bash
# Unit tests
python -m pytest tests/unit/

# Integration tests
python -m pytest tests/integration/

# All tests
python -m pytest tests/
```

### **Test Structure**
Tests now mirror the main code structure:
- `tests/unit/services/` - Service layer tests
- `tests/unit/models/` - Model tests
- `tests/integration/api/` - API endpoint tests

## 📚 **Documentation Updates**

### **New Documentation Structure**
- `docs/api/` - API documentation
- `docs/deployment/` - Deployment guides
- `docs/development/` - Development guides
- `docs/user/` - User documentation
- `docs/architecture/` - Architecture documentation

## ⚠️ **Breaking Changes**

1. **Import Paths**: All import statements need to be updated
2. **Entry Point**: Main application entry point moved to `backend/main.py`
3. **Resource Paths**: Static resource paths have changed
4. **Script Locations**: Utility scripts moved to `scripts/` directory

## 🔄 **Migration Steps**

1. **Update Import Statements**: Use find/replace to update import paths
2. **Update Configuration**: Verify path references in config files
3. **Update Scripts**: Update any custom scripts that reference old paths
4. **Test Functionality**: Run comprehensive tests to ensure everything works
5. **Update Documentation**: Update any project-specific documentation

## 🆘 **Troubleshooting**

### **Common Issues**

#### **Import Errors**
```python
# Error: ModuleNotFoundError: No module named 'app'
# Solution: Update import to use new backend structure
from backend.core.services.ai.llm_service import LLMService
```

#### **Path Not Found Errors**
```python
# Error: FileNotFoundError: resource/fonts/font.ttf
# Solution: Update path to new shared structure
path = "shared/assets/fonts/font.ttf"
```

#### **Configuration Loading Issues**
```python
# Error: Config file not found
# Solution: Ensure config.toml is at project root, not in config/ directory
```

## 📞 **Support**

If you encounter issues during migration:
1. Check this migration guide
2. Review the [RESTRUCTURE_PLAN.md](RESTRUCTURE_PLAN.md) for detailed structure information
3. Create an issue on GitHub with specific error details
4. Check the updated documentation in `docs/` directory

## ✅ **Migration Checklist**

- [ ] Update all import statements
- [ ] Verify configuration file paths
- [ ] Test application startup
- [ ] Test API endpoints
- [ ] Test frontend functionality
- [ ] Run test suite
- [ ] Update deployment scripts
- [ ] Update documentation references
