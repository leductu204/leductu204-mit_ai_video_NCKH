"""
Database initialization script to create tables and seed default data
"""
import sys
sys.path.append('.')

from app.database import create_tables, SessionLocal
from app.models.database_models import CreditPricing

def initialize_database():
    """Create database tables and seed with initial data"""
    print("Creating database tables...")
    create_tables()
    print("Tables created successfully.")
    
    # Seed default credit pricing tiers
    db = SessionLocal()
    try:
        # Check if pricing data already exists
        existing_pricing = db.query(CreditPricing).first()
        if not existing_pricing:
            print("Seeding default credit pricing tiers...")
            default_pricing = [
                CreditPricing(from_chars=0, to_chars=500, cost_credits=100),
                CreditPricing(from_chars=501, to_chars=1000, cost_credits=200),
                CreditPricing(from_chars=1001, to_chars=9999, cost_credits=500)
            ]
            db.bulk_save_objects(default_pricing)
            db.commit()
            print("Default credit pricing seeded successfully.")
        else:
            print("Credit pricing data already exists, skipping seeding.")
    finally:
        db.close()

if __name__ == "__main__":
    initialize_database()
