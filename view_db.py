#!/usr/bin/env python3
"""
Simple database viewer to inspect SQLite tables
"""

import sqlite3
import sys
from pathlib import Path

# --- Configuration ---
# Path to your SQLite database
DATABASE_PATH = Path("data/moneyprinter.db")  # Main database

# --- End Configuration ---

def get_all_tables(conn):
    """Get a list of all tables in the database"""
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    return [table[0] for table in cursor.fetchall()]

def view_table(conn, table_name, limit=20):
    """View the contents of a specific table"""
    print(f"\n---\"{table_name}\" Table (first {limit} rows) ---")
    cursor = conn.cursor()
    try:
        # Get column names
        cursor.execute(f"PRAGMA table_info('{table_name}')")
        columns = [col[1] for col in cursor.fetchall()]
        print("| " + " | ".join(columns) + " |")
        print("-" * (len(" | ".join(columns)) + 4))
        
        # Get table data
        cursor.execute(f"SELECT * FROM '{table_name}' LIMIT {limit}")
        rows = cursor.fetchall()
        
        if not rows:
            print("No data in this table.")
        else:
            for row in rows:
                print("| " + " | ".join(map(str, row)) + " |")
        print("-" * (len(" | ".join(columns)) + 4))
    except sqlite3.OperationalError as e:
        print(f"Error viewing table {table_name}: {e}")

def main():
    if not DATABASE_PATH.exists():
        print(f"Error: Database not found at {DATABASE_PATH}")
        print("Please ensure the path is correct and the database exists.")
        return

    try:
        conn = sqlite3.connect(DATABASE_PATH)
        print(f"✅ Connected to database: {DATABASE_PATH}")
        
        # Get all tables
        tables = get_all_tables(conn)
        if not tables:
            print("No tables found in the database.")
            return
            
        # Display tables
        print("\nAvailable tables:")
        for i, table in enumerate(tables, 1):
            print(f"  {i}. {table}")
        
        # View specific table if provided as argument
        if len(sys.argv) > 1:
            table_to_view = sys.argv[1]
            if table_to_view in tables:
                view_table(conn, table_to_view)
            else:
                print(f"\nError: Table '{table_to_view}' not found.")
        else:
            # Interactively ask user which table to view
            while True:
                try:
                    choice = input("\nEnter a table number to view (or 'q' to quit): ")
                    if choice.lower() == 'q':
                        break
                    
                    table_index = int(choice) - 1
                    if 0 <= table_index < len(tables):
                        view_table(conn, tables[table_index])
                    else:
                        print("Invalid table number.")
                except ValueError:
                    print("Invalid input. Please enter a number.")

    except sqlite3.Error as e:
        print(f"Database error: {e}")
    finally:
        if conn:
            conn.close()
            print("\n✅ Database connection closed.")

if __name__ == "__main__":
    main()
