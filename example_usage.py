#!/usr/bin/env python3
"""
Quick Example: How to Use the Voter Data Processor
==================================================

This example shows different ways to use the constituency splitter.
"""

import sys
import os
from pathlib import Path

# Add the scripts directory to Python path
script_dir = Path(__file__).parent / "scripts"
sys.path.insert(0, str(script_dir))

from constituency_splitter import VoterDataProcessor


def example_basic_usage():
    """Basic usage example - process entire file with default settings."""
    print("📝 Example 1: Basic Usage")
    print("-" * 30)
    
    processor = VoterDataProcessor(
        input_file="input/voter_records.csv",
        output_dir="output",
        chunk_size=10000
    )
    
    # Process the entire dataset
    processor.process_dataset()
    processor.generate_summary()
    processor.create_zip_archive()


def example_memory_optimized():
    """Example for systems with limited memory."""
    print("\n📝 Example 2: Memory-Optimized Processing")
    print("-" * 45)
    
    # Use smaller chunks for limited memory systems
    processor = VoterDataProcessor(
        input_file="input/voter_records.csv",
        output_dir="output_small_chunks",
        chunk_size=2500  # Smaller chunks
    )
    
    processor.process_dataset()
    processor.generate_summary()


def example_high_performance():
    """Example for high-performance systems."""
    print("\n📝 Example 3: High-Performance Processing")
    print("-" * 45)
    
    # Use larger chunks for better performance on powerful systems
    processor = VoterDataProcessor(
        input_file="input/voter_records.csv",
        output_dir="output_high_perf",
        chunk_size=50000  # Large chunks
    )
    
    processor.process_dataset()
    processor.generate_summary()


def example_custom_processing():
    """Example of custom processing logic."""
    print("\n📝 Example 4: Custom Processing")
    print("-" * 35)
    
    import pandas as pd
    
    processor = VoterDataProcessor(
        input_file="input/voter_records.csv",
        output_dir="output_custom",
        chunk_size=15000
    )
    
    # Manual processing with custom logic
    chunk_count = 0
    for chunk in pd.read_csv("input/voter_records.csv", chunksize=15000):
        chunk_count += 1
        
        # Custom filtering - only process chunks with Nairobi records
        nairobi_chunk = chunk[chunk['VOTING_COUNTY_NAME'].str.contains('NAIROBI', na=False)]
        
        if len(nairobi_chunk) > 0:
            print(f"Processing chunk {chunk_count} - {len(nairobi_chunk)} Nairobi records")
            processor.process_chunk(nairobi_chunk)
        else:
            print(f"Skipping chunk {chunk_count} - no Nairobi records")
    
    processor.generate_summary()


def example_validation_only():
    """Example to validate an existing CSV without processing."""
    print("\n📝 Example 5: Validation Only")
    print("-" * 35)
    
    import pandas as pd
    
    # Quick validation of CSV structure
    try:
        # Read just the first few rows to check structure
        sample = pd.read_csv("input/voter_records.csv", nrows=100)
        
        print("✅ CSV Structure Validation:")
        print(f"   Columns found: {len(sample.columns)}")
        print(f"   Sample records: {len(sample)}")
        
        required_columns = ['VOTING_CONSTITUENCY_NAME']
        missing_columns = [col for col in required_columns if col not in sample.columns]
        
        if missing_columns:
            print(f"❌ Missing required columns: {missing_columns}")
        else:
            print("✅ All required columns present")
            
        # Show unique constituencies in sample
        constituencies = sample['VOTING_CONSTITUENCY_NAME'].dropna().unique()
        print(f"   Sample constituencies: {len(constituencies)}")
        for const in constituencies[:5]:  # Show first 5
            print(f"     - {const}")
            
    except FileNotFoundError:
        print("❌ Input file not found. Please check the file path.")
    except Exception as e:
        print(f"❌ Error validating file: {e}")


if __name__ == "__main__":
    print("🚀 VOTER DATA PROCESSOR - EXAMPLE USAGE")
    print("=" * 50)
    
    # Check if input file exists
    input_file = Path("input/voter_records.csv")
    if not input_file.exists():
        print("⚠️  Note: input/voter_records.csv not found.")
        print("   Place your CSV file there to run these examples.")
        print("   For now, showing validation example only:")
        example_validation_only()
    else:
        print("📁 Found input file. Running all examples:")
        
        # Run all examples
        example_basic_usage()
        example_memory_optimized()
        example_high_performance()
        example_custom_processing()
        example_validation_only()
    
    print("\n🎉 Examples completed!")