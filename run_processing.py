#!/usr/bin/env python3
"""
QUICK EXECUTION SCRIPT - NAIROBI CONSTITUENCY SPLITTER
======================================================

Simple script to quickly process your Nairobi.csv file.
Just run this script and it will handle everything automatically!

Usage: python run_processing.py
"""

import sys
import os
from pathlib import Path

# Add the current directory to Python path
current_dir = Path(__file__).parent
sys.path.insert(0, str(current_dir))

try:
    from nairobi_processor_ultimate import run_ultimate_processing
    
    def main():
        """Simple main function to execute the processing."""
        print("🚀 Starting Nairobi Constituency Processing...")
        print("📁 Make sure 'Nairobi.csv' is in the current directory")
        print("=" * 60)
        
        # Check if input file exists
        input_file = Path("Nairobi.csv")
        if not input_file.exists():
            print("❌ ERROR: 'Nairobi.csv' not found in current directory!")
            print("📍 Please ensure your CSV file is named 'Nairobi.csv'")
            print("📂 Current directory:", Path.cwd())
            return 1
        
        # Run the ultimate processing
        try:
            run_ultimate_processing()
            print("\n✅ SUCCESS: Processing completed successfully!")
            return 0
        except Exception as e:
            print(f"\n❌ ERROR: Processing failed - {e}")
            return 1
    
    if __name__ == "__main__":
        exit_code = main()
        input("\nPress Enter to exit...")  # Keep window open
        sys.exit(exit_code)

except ImportError as e:
    print(f"❌ Import Error: {e}")
    print("Please ensure 'nairobi_processor_ultimate.py' is in the same directory")
    input("Press Enter to exit...")
    sys.exit(1)