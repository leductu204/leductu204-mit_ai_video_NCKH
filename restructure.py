#!/usr/bin/env python3
"""
MoneyPrinter NoCost - Codebase Restructuring Script
This script reorganizes the codebase into a more maintainable structure.
"""

import os
import shutil
import sys
from pathlib import Path

def create_directory_structure():
    """Create the new directory structure"""
    directories = [
        # Backend structure
        "backend/api/v1/endpoints",
        "backend/api/v1/middleware", 
        "backend/core/services/ai",
        "backend/core/services/media",
        "backend/core/services/auth",
        "backend/core/services/storage",
        "backend/core/models/database",
        "backend/core/models/schemas",
        "backend/core/models/enums",
        "backend/core/utils/helpers",
        "backend/core/utils/decorators",
        "backend/core/exceptions",
        "backend/infrastructure/database/migrations",
        "backend/infrastructure/external/providers",
        "backend/infrastructure/external/storage",
        "backend/infrastructure/cache",
        "backend/config",
        
        # Shared resources
        "shared/assets/fonts",
        "shared/assets/music", 
        "shared/assets/templates",
        "shared/docs",
        
        # Tests
        "tests/unit/services",
        "tests/unit/models", 
        "tests/unit/utils",
        "tests/integration/api",
        "tests/integration/database",
        "tests/e2e",
        "tests/fixtures",
        
        # Scripts
        "scripts/deployment",
        "scripts/database",
        "scripts/development", 
        "scripts/maintenance",
        
        # Documentation
        "docs/api",
        "docs/deployment",
        "docs/development",
        "docs/user",
        "docs/architecture",
        
        # Docker
        "docker",
        
        # Config
        "config"
    ]
    
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
        # Create __init__.py for Python packages
        if any(directory.startswith(prefix) for prefix in ["backend/", "tests/"]):
            init_file = Path(directory) / "__init__.py"
            if not init_file.exists():
                init_file.touch()
    
    print("✅ Created directory structure")

def move_backend_files():
    """Move and reorganize backend files"""
    moves = [
        # API Controllers
        ("app/controllers/v1/admin.py", "backend/api/v1/endpoints/admin.py"),
        ("app/controllers/v1/video.py", "backend/api/v1/endpoints/video.py"),
        ("app/controllers/v1/llm.py", "backend/api/v1/endpoints/llm.py"),
        ("app/controllers/ping.py", "backend/api/v1/endpoints/health.py"),
        ("app/controllers/auth_controller.py", "backend/api/v1/endpoints/auth.py"),
        ("app/controllers/auth_controller_db.py", "backend/core/services/auth/oauth_service.py"),
        ("app/controllers/admin_controller.py", "backend/api/v1/endpoints/admin_legacy.py"),
        ("app/router.py", "backend/api/v1/router.py"),
        
        # Core Services
        ("app/services/llm.py", "backend/core/services/ai/llm_service.py"),
        ("app/services/voice.py", "backend/core/services/ai/tts_service.py"),
        ("app/services/subtitle.py", "backend/core/services/ai/subtitle_service.py"),
        ("app/services/video.py", "backend/core/services/media/video_service.py"),
        ("app/services/material.py", "backend/core/services/media/material_service.py"),
        ("app/services/utils/video_effects.py", "backend/core/services/media/effects_service.py"),
        ("app/services/task.py", "backend/core/services/task_service.py"),
        ("app/services/database_service.py", "backend/core/services/storage/database_service.py"),
        ("app/services/state.py", "backend/core/services/storage/cache_service.py"),
        
        # Models
        ("app/models/database_models.py", "backend/core/models/database/models.py"),
        ("app/models/schema.py", "backend/core/models/schemas/common.py"),
        ("app/models/const.py", "backend/core/models/enums/constants.py"),
        ("app/models/exception.py", "backend/core/exceptions/base.py"),
        
        # Utils
        ("app/utils/utils.py", "backend/core/utils/helpers/common.py"),
        
        # Infrastructure
        ("app/database.py", "backend/infrastructure/database/connection.py"),
        ("app/init_db.py", "backend/infrastructure/database/init.py"),
        
        # Configuration
        ("app/config/config.py", "backend/config/settings.py"),
        
        # Main application
        ("main.py", "backend/main.py"),
        ("app/asgi.py", "backend/asgi.py"),
    ]
    
    for src, dst in moves:
        if os.path.exists(src):
            # Create destination directory if it doesn't exist
            Path(dst).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
            print(f"✅ Moved {src} -> {dst}")
        else:
            print(f"⚠️  Source file not found: {src}")

def move_shared_resources():
    """Move shared resources"""
    moves = [
        # Assets
        ("resource/fonts", "shared/assets/fonts"),
        ("resource/songs", "shared/assets/music"),
        ("resource/public", "shared/assets/templates"),
        
        # Documentation
        ("docs", "shared/docs"),
    ]
    
    for src, dst in moves:
        if os.path.exists(src):
            if os.path.exists(dst):
                shutil.rmtree(dst)
            shutil.copytree(src, dst)
            print(f"✅ Moved {src} -> {dst}")
        else:
            print(f"⚠️  Source directory not found: {src}")

def move_config_files():
    """Move configuration files"""
    moves = [
        (".env.example", "config/.env.example"),
        ("config.example.toml", "config/config.example.toml"),
        ("requirements.txt", "requirements.txt"),  # Keep at root
        ("docker-compose.yml", "docker/docker-compose.yml"),
    ]
    
    for src, dst in moves:
        if os.path.exists(src):
            Path(dst).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
            print(f"✅ Moved {src} -> {dst}")

def move_scripts():
    """Move utility scripts"""
    moves = [
        ("migrate.py", "scripts/database/migrate.py"),
        ("init_credit_pricing.py", "scripts/database/init_credit_pricing.py"),
        ("view_db.py", "scripts/development/view_db.py"),
        ("test_config.py", "scripts/development/test_config.py"),
        ("webui.bat", "scripts/development/webui.bat"),
        ("webui.sh", "scripts/development/webui.sh"),
    ]
    
    for src, dst in moves:
        if os.path.exists(src):
            Path(dst).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
            print(f"✅ Moved {src} -> {dst}")

def create_init_files():
    """Create __init__.py files for Python packages"""
    init_files = [
        "backend/__init__.py",
        "backend/api/__init__.py",
        "backend/api/v1/__init__.py",
        "backend/api/v1/endpoints/__init__.py",
        "backend/api/v1/middleware/__init__.py",
        "backend/core/__init__.py",
        "backend/core/services/__init__.py",
        "backend/core/services/ai/__init__.py",
        "backend/core/services/media/__init__.py",
        "backend/core/services/auth/__init__.py",
        "backend/core/services/storage/__init__.py",
        "backend/core/models/__init__.py",
        "backend/core/models/database/__init__.py",
        "backend/core/models/schemas/__init__.py",
        "backend/core/models/enums/__init__.py",
        "backend/core/utils/__init__.py",
        "backend/core/utils/helpers/__init__.py",
        "backend/core/utils/decorators/__init__.py",
        "backend/core/exceptions/__init__.py",
        "backend/infrastructure/__init__.py",
        "backend/infrastructure/database/__init__.py",
        "backend/infrastructure/external/__init__.py",
        "backend/infrastructure/external/providers/__init__.py",
        "backend/infrastructure/external/storage/__init__.py",
        "backend/infrastructure/cache/__init__.py",
        "backend/config/__init__.py",
        "tests/__init__.py",
        "tests/unit/__init__.py",
        "tests/integration/__init__.py",
        "tests/e2e/__init__.py",
    ]
    
    for init_file in init_files:
        Path(init_file).touch()
    
    print("✅ Created __init__.py files")

def main():
    """Main restructuring function"""
    print("🚀 Starting MoneyPrinter NoCost codebase restructuring...")
    
    try:
        create_directory_structure()
        move_backend_files()
        move_shared_resources()
        move_config_files()
        move_scripts()
        create_init_files()
        
        print("\n✅ Restructuring completed successfully!")
        print("\n📋 Next steps:")
        print("1. Update import statements in moved files")
        print("2. Update configuration files")
        print("3. Test all functionality")
        print("4. Update documentation")
        
    except Exception as e:
        print(f"❌ Error during restructuring: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
