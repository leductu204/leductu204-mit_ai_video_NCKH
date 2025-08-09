#!/usr/bin/env python3
"""
Database migration management script

This script helps you manage database migrations when updating your website.
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path

def run_command(command, description=""):
    """Run a command and handle errors"""
    print(f"\n{'='*50}")
    if description:
        print(f"🔄 {description}")
    print(f"Running: {command}")
    print(f"{'='*50}")
    
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    
    if result.returncode == 0:
        print("✅ SUCCESS!")
        if result.stdout:
            print(result.stdout)
    else:
        print("❌ ERROR!")
        if result.stderr:
            print(result.stderr)
        if result.stdout:
            print(result.stdout)
        return False
    return True

def backup_database():
    """Create a backup of the current database"""
    db_path = Path("data/moneyprinter.db")
    if db_path.exists():
        import datetime
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_path = Path(f"data/moneyprinter_backup_{timestamp}.db")
        
        print(f"\n📁 Creating database backup...")
        shutil.copy2(db_path, backup_path)
        print(f"✅ Database backed up to: {backup_path}")
        return backup_path
    else:
        print("⚠️  No existing database found. Skipping backup.")
        return None

def check_migration_status():
    """Check the current migration status"""
    print("\n📊 Checking current migration status...")
    return run_command("python -m alembic current", "Checking current migration")

def generate_migration(message):
    """Generate a new migration"""
    if not message:
        message = input("Enter migration message: ")
    
    print(f"\n🔧 Generating new migration: {message}")
    return run_command(f'python -m alembic revision --autogenerate -m "{message}"', 
                      "Generating migration")

def apply_migrations():
    """Apply pending migrations"""
    print("\n⬆️  Applying migrations...")
    return run_command("python -m alembic upgrade head", "Applying migrations")

def rollback_migration():
    """Rollback the last migration"""
    print("\n⬇️  Rolling back last migration...")
    return run_command("python -m alembic downgrade -1", "Rolling back migration")

def show_migration_history():
    """Show migration history"""
    print("\n📋 Migration history:")
    return run_command("python -m alembic history", "Showing migration history")

def main():
    if len(sys.argv) < 2:
        print("""
🔄 Database Migration Manager

Usage:
    python migrate.py <command> [options]

Commands:
    status              - Check current migration status
    generate <message>  - Generate a new migration
    migrate             - Apply all pending migrations
    rollback            - Rollback the last migration
    history             - Show migration history
    backup              - Create a database backup
    full-update         - Complete update process (backup + migrate)

Examples:
    python migrate.py status
    python migrate.py generate "Add new user table"
    python migrate.py migrate
    python migrate.py full-update
        """)
        return

    command = sys.argv[1].lower()

    if command == "status":
        check_migration_status()
    
    elif command == "generate":
        message = " ".join(sys.argv[2:]) if len(sys.argv) > 2 else ""
        generate_migration(message)
    
    elif command == "migrate":
        apply_migrations()
    
    elif command == "rollback":
        rollback_migration()
    
    elif command == "history":
        show_migration_history()
    
    elif command == "backup":
        backup_database()
    
    elif command == "full-update":
        print("🚀 Starting full database update process...")
        
        # Step 1: Backup
        backup_path = backup_database()
        
        # Step 2: Check status
        if not check_migration_status():
            print("❌ Failed to check migration status")
            return
        
        # Step 3: Apply migrations
        if apply_migrations():
            print("\n✅ Database update completed successfully!")
            if backup_path:
                print(f"💾 Backup available at: {backup_path}")
        else:
            print("\n❌ Migration failed!")
            if backup_path:
                print(f"💾 You can restore from backup: {backup_path}")
    
    else:
        print(f"❌ Unknown command: {command}")
        print("Run 'python migrate.py' to see available commands")

if __name__ == "__main__":
    main()
