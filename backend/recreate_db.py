#!/usr/bin/env python3
"""
Script to recreate the database with correct schema
"""

import os
import sys
from pathlib import Path

# Add the backend directory to Python path
backend_dir = Path(__file__).parent
sys.path.insert(0, str(backend_dir))

from database.database import engine, Base
from database.models import *

def recreate_database():
    """Recreate the database with correct schema"""
    try:
        # Drop all tables
        Base.metadata.drop_all(engine)
        print("✅ Dropped all existing tables")
        
        # Create all tables with new schema
        Base.metadata.create_all(engine)
        print("✅ Created all tables with correct schema")
        
        print("✅ Database recreated successfully!")
        return True
        
    except Exception as e:
        print(f"❌ Error recreating database: {e}")
        return False

if __name__ == "__main__":
    print("🔄 Recreating database...")
    success = recreate_database()
    if success:
        print("🎉 Database is ready for use!")
    else:
        print("💥 Failed to recreate database!")
        sys.exit(1) 