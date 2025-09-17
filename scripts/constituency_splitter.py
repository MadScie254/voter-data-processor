#!/usr/bin/env python3
"""
Ultimate Voter Data Processor - GOD MODE
========================================

This script efficiently processes massive voter records CSV files (300+ MB) by:
1. Reading data in memory-efficient chunks
2. Grouping records by constituency
3. Creating separate CSV files for each constituency
4. Providing comprehensive validation and reporting

Author: GitHub Copilot (Ultimate Data Copilot)
Version: 1.0
"""

import pandas as pd
import os
import sys
from collections import defaultdict
from pathlib import Path
import zipfile
import time
from datetime import datetime


class VoterDataProcessor:
    """
    Memory-efficient processor for large voter datasets.
    Handles chunked processing to avoid memory overload.
    """
    
    def __init__(self, input_file, output_dir, chunk_size=10000):
        """
        Initialize the processor.
        
        Args:
            input_file (str): Path to the input CSV file
            output_dir (str): Directory to save constituency files
            chunk_size (int): Number of rows to process at a time
        """
        self.input_file = Path(input_file)
        self.output_dir = Path(output_dir)
        self.chunk_size = chunk_size
        self.constituency_counts = defaultdict(int)
        self.constituency_files = {}
        self.total_records = 0
        self.processed_records = 0
        
        # Ensure output directory exists
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        print(f"🚀 ULTIMATE DATA PROCESSOR - GOD MODE ACTIVATED")
        print(f"📁 Input file: {self.input_file}")
        print(f"📂 Output directory: {self.output_dir}")
        print(f"📊 Chunk size: {self.chunk_size:,} rows")
        print("=" * 60)
    
    def estimate_total_rows(self):
        """Estimate total rows for progress tracking."""
        try:
            # Quick row count estimation
            print("📏 Estimating dataset size...")
            with open(self.input_file, 'r', encoding='utf-8') as f:
                # Count lines (approximate)
                line_count = sum(1 for _ in f)
                self.total_records = line_count - 1  # Subtract header
                print(f"📊 Estimated records: {self.total_records:,}")
        except Exception as e:
            print(f"⚠️  Could not estimate total rows: {e}")
            self.total_records = 0
    
    def clean_constituency_name(self, name):
        """
        Clean constituency name for filename.
        
        Args:
            name: Raw constituency name
            
        Returns:
            str: Cleaned name suitable for filename
        """
        if pd.isna(name) or name is None or str(name).strip() == '':
            return 'UNKNOWN_CONSTITUENCY'
        
        # Convert to string and clean
        clean_name = str(name).strip().upper()
        
        # Replace problematic characters for filenames
        clean_name = clean_name.replace('/', '_')
        clean_name = clean_name.replace('\\', '_')
        clean_name = clean_name.replace(':', '_')
        clean_name = clean_name.replace('*', '_')
        clean_name = clean_name.replace('?', '_')
        clean_name = clean_name.replace('"', '_')
        clean_name = clean_name.replace('<', '_')
        clean_name = clean_name.replace('>', '_')
        clean_name = clean_name.replace('|', '_')
        
        return clean_name
    
    def get_constituency_filename(self, constituency_name):
        """Get the output filename for a constituency."""
        clean_name = self.clean_constituency_name(constituency_name)
        return self.output_dir / f"{clean_name}.csv"
    
    def process_chunk(self, chunk_df):
        """
        Process a single chunk of data.
        
        Args:
            chunk_df: DataFrame chunk to process
        """
        # Group by constituency
        for constituency, group in chunk_df.groupby('VOTING_CONSTITUENCY_NAME', dropna=False):
            clean_constituency = self.clean_constituency_name(constituency)
            filename = self.get_constituency_filename(constituency)
            
            # Update counts
            self.constituency_counts[clean_constituency] += len(group)
            
            # Write to file (append mode)
            if filename not in self.constituency_files:
                # First time writing to this file - include header
                group.to_csv(filename, index=False, encoding='utf-8')
                self.constituency_files[filename] = True
            else:
                # Append without header
                group.to_csv(filename, mode='a', header=False, index=False, encoding='utf-8')
        
        # Update progress
        self.processed_records += len(chunk_df)
        if self.total_records > 0:
            progress = (self.processed_records / self.total_records) * 100
            print(f"⚡ Processed: {self.processed_records:,}/{self.total_records:,} "
                  f"({progress:.1f}%) - Found {len(self.constituency_counts)} constituencies")
        else:
            print(f"⚡ Processed: {self.processed_records:,} records - "
                  f"Found {len(self.constituency_counts)} constituencies")
    
    def process_dataset(self):
        """
        Main processing function - reads CSV in chunks and processes each.
        """
        start_time = time.time()
        
        try:
            # Estimate total rows for progress tracking
            self.estimate_total_rows()
            
            print("\n🔄 Starting chunked processing...")
            
            # Process file in chunks
            chunk_number = 0
            for chunk in pd.read_csv(self.input_file, chunksize=self.chunk_size, 
                                   encoding='utf-8', low_memory=False):
                chunk_number += 1
                print(f"\n📦 Processing chunk {chunk_number}...")
                
                # Validate required column exists
                if 'VOTING_CONSTITUENCY_NAME' not in chunk.columns:
                    raise ValueError("VOTING_CONSTITUENCY_NAME column not found in dataset!")
                
                self.process_chunk(chunk)
            
            processing_time = time.time() - start_time
            print(f"\n✅ Processing completed in {processing_time:.2f} seconds!")
            
        except FileNotFoundError:
            print(f"❌ Error: Input file '{self.input_file}' not found!")
            sys.exit(1)
        except pd.errors.EmptyDataError:
            print(f"❌ Error: Input file '{self.input_file}' is empty!")
            sys.exit(1)
        except Exception as e:
            print(f"❌ Error during processing: {e}")
            sys.exit(1)
    
    def generate_summary(self):
        """Generate and display processing summary."""
        print("\n" + "=" * 60)
        print("📊 PROCESSING SUMMARY")
        print("=" * 60)
        
        total_constituencies = len(self.constituency_counts)
        print(f"📈 Total records processed: {self.processed_records:,}")
        print(f"🏛️  Total constituencies found: {total_constituencies}")
        print(f"📁 Output files created: {len(self.constituency_files)}")
        
        print(f"\n📋 CONSTITUENCY BREAKDOWN:")
        print("-" * 50)
        
        # Sort constituencies by record count (descending)
        sorted_constituencies = sorted(self.constituency_counts.items(), 
                                     key=lambda x: x[1], reverse=True)
        
        for constituency, count in sorted_constituencies:
            filename = self.get_constituency_filename(constituency)
            print(f"  {constituency:<30} {count:>8,} records → {filename.name}")
        
        # Validate file creation
        print(f"\n🔍 VALIDATION:")
        print("-" * 50)
        missing_files = []
        total_file_records = 0
        
        for constituency, expected_count in self.constituency_counts.items():
            filename = self.get_constituency_filename(constituency)
            if filename.exists():
                # Quick validation - count actual records in file
                try:
                    actual_count = sum(1 for _ in open(filename, 'r', encoding='utf-8')) - 1
                    total_file_records += actual_count
                    if actual_count != expected_count:
                        print(f"  ⚠️  {constituency}: Expected {expected_count}, got {actual_count}")
                    else:
                        print(f"  ✅ {constituency}: {actual_count:,} records")
                except:
                    print(f"  ❌ {constituency}: Could not validate file")
            else:
                missing_files.append(constituency)
        
        if missing_files:
            print(f"\n❌ Missing files: {missing_files}")
        else:
            print(f"\n✅ All files created successfully!")
        
        print(f"✅ Total records in output files: {total_file_records:,}")
        if total_file_records == self.processed_records:
            print("✅ No data loss detected!")
        else:
            print(f"⚠️  Potential data discrepancy: {self.processed_records - total_file_records} records")
    
    def create_zip_archive(self, zip_filename=None):
        """
        Create a ZIP archive containing all constituency files.
        
        Args:
            zip_filename (str): Name of the ZIP file. If None, auto-generate.
        """
        if zip_filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            zip_filename = self.output_dir / f"nairobi_constituencies_{timestamp}.zip"
        else:
            zip_filename = Path(zip_filename)
        
        print(f"\n📦 Creating ZIP archive: {zip_filename}")
        
        try:
            with zipfile.ZipFile(zip_filename, 'w', zipfile.ZIP_DEFLATED) as zipf:
                files_added = 0
                for constituency in self.constituency_counts:
                    filename = self.get_constituency_filename(constituency)
                    if filename.exists():
                        # Add file to ZIP with just the filename (no path)
                        zipf.write(filename, filename.name)
                        files_added += 1
                        print(f"  ✅ Added: {filename.name}")
            
            zip_size = zip_filename.stat().st_size / (1024 * 1024)  # MB
            print(f"✅ ZIP archive created: {zip_filename}")
            print(f"📦 Archive size: {zip_size:.1f} MB")
            print(f"📁 Files included: {files_added}")
            
        except Exception as e:
            print(f"❌ Error creating ZIP archive: {e}")


def main():
    """Main execution function with example usage."""
    
    # Configuration
    INPUT_FILE = "input/voter_records.csv"  # Change this to your actual file path
    OUTPUT_DIR = "output"
    CHUNK_SIZE = 10000  # Adjust based on your system's memory
    CREATE_ZIP = True   # Set to True to create ZIP archive
    
    print("🎯 ULTIMATE VOTER DATA PROCESSOR")
    print("🚀 GOD MODE ACTIVATED")
    print("=" * 60)
    
    # Initialize processor
    processor = VoterDataProcessor(
        input_file=INPUT_FILE,
        output_dir=OUTPUT_DIR,
        chunk_size=CHUNK_SIZE
    )
    
    # Process the dataset
    processor.process_dataset()
    
    # Generate summary
    processor.generate_summary()
    
    # Create ZIP archive if requested
    if CREATE_ZIP:
        processor.create_zip_archive()
    
    print("\n🎉 MISSION ACCOMPLISHED! All constituencies processed successfully!")
    print("=" * 60)


if __name__ == "__main__":
    main()