#!/usr/bin/env python3
"""
Initialize credit pricing database with default values
"""

from app.models.credit_pricing import create_tables, initialize_default_pricing

def main():
    print("Creating credit pricing database tables...")
    create_tables()
    print("Tables created successfully!")
    
    print("Initializing default pricing tiers...")
    initialize_default_pricing()
    print("Default pricing tiers initialized!")
    
    print("\nDefault pricing structure:")
    print("0-500 characters: 100 credits")
    print("501-1000 characters: 200 credits") 
    print("1001+ characters: 500 credits")
    print("\nDatabase initialization complete!")

if __name__ == "__main__":
    main()
