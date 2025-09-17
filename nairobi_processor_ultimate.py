#!/usr/bin/env python3
"""
ULTIMATE NAIROBI VOTER DATA PROCESSOR - GOD MODE ACTIVATED 🚀
================================================================

This script efficiently processes the massive Nairobi voter records CSV file (~400 MB) by:
1. Reading data in memory-efficient chunks to handle large datasets
2. Grouping records by VOTING_CONSTITUENCY_NAME
3. Creating separate CSV files for each Nairobi constituency
4. Providing comprehensive validation and detailed reporting
5. Optional ZIP compression for easy distribution

Optimized specifically for Nairobi voter data processing.

Author: Your Ultimate Data Copilot (GOD MODE)
Version: 2.0 - Nairobi Optimized
"""

import pandas as pd
import os
import sys
from collections import defaultdict
from pathlib import Path
import zipfile
import time
from datetime import datetime
import logging


class NairobiVoterProcessor:
    """
    Memory-efficient processor for the massive Nairobi voter dataset.
    Designed to handle 300-400MB CSV files without memory overflow.
    """
    
    def __init__(self, input_file="Nairobi.csv", output_dir="output", chunk_size=15000):
        """
        Initialize the Nairobi voter data processor.
        
        Args:
            input_file (str): Path to the Nairobi CSV file
            output_dir (str): Directory to save constituency files
            chunk_size (int): Number of rows to process at a time (optimized for 400MB file)
        """
        self.input_file = Path(input_file)
        self.output_dir = Path(output_dir)
        self.chunk_size = chunk_size
        self.constituency_counts = defaultdict(int)
        self.constituency_files = {}
        self.total_records = 0
        self.processed_records = 0
        self.start_time = None
        self.unique_constituencies = set()
        
        # Ensure output directory exists
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        # Setup logging
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(self.output_dir / 'processing.log'),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(__name__)
        
        self._display_banner()
    
    def _display_banner(self):
        """Display the ultimate GOD MODE banner."""
        banner = """
🚀 ULTIMATE NAIROBI VOTER DATA PROCESSOR 🚀
═══════════════════════════════════════════════
         ★ GOD MODE ACTIVATED ★
═══════════════════════════════════════════════
"""
        print(banner)
        print(f"📁 Input file: {self.input_file}")
        print(f"📂 Output directory: {self.output_dir}")
        print(f"📊 Chunk size: {self.chunk_size:,} rows")
        print(f"💾 Estimated file size: {self.get_file_size():.1f} MB")
        print("═" * 50)
    
    def get_file_size(self):
        """Get file size in MB."""
        try:
            return self.input_file.stat().st_size / (1024 * 1024)
        except:
            return 0
    
    def estimate_total_rows(self):
        """Estimate total rows for accurate progress tracking."""
        print("📏 Analyzing dataset structure...")
        try:
            # More accurate row counting for large files
            with open(self.input_file, 'r', encoding='utf-8') as f:
                # Count lines efficiently
                line_count = 0
                while True:
                    buffer = f.read(8192 * 1024)  # 8MB buffer
                    if not buffer:
                        break
                    line_count += buffer.count('\n')
                
                self.total_records = line_count - 1  # Subtract header
                print(f"📊 Total records detected: {self.total_records:,}")
                self.logger.info(f"Dataset contains {self.total_records:,} voter records")
        except Exception as e:
            print(f"⚠️  Could not estimate total rows: {e}")
            self.total_records = 0
    
    def clean_constituency_name(self, name):
        """
        Clean and standardize constituency names for filenames.
        
        Args:
            name: Raw constituency name from the data
            
        Returns:
            str: Clean name suitable for Windows/Linux filenames
        """
        if pd.isna(name) or name is None or str(name).strip() == '':
            return 'UNKNOWN_CONSTITUENCY'
        
        # Convert to string and clean
        clean_name = str(name).strip().upper()
        
        # Handle common Nairobi constituency variations
        clean_name = clean_name.replace('  ', ' ')  # Remove double spaces
        clean_name = clean_name.replace(' AND ', '_AND_')
        clean_name = clean_name.replace(' - ', '_')
        clean_name = clean_name.replace('-', '_')
        
        # Replace problematic characters for filenames (Windows/Linux safe)
        problematic_chars = ['/', '\\', ':', '*', '?', '"', '<', '>', '|', ' ']
        for char in problematic_chars:
            clean_name = clean_name.replace(char, '_')
        
        # Remove multiple underscores
        while '__' in clean_name:
            clean_name = clean_name.replace('__', '_')
        
        # Remove leading/trailing underscores
        clean_name = clean_name.strip('_')
        
        return clean_name
    
    def get_constituency_filename(self, constituency_name):
        """Generate the output filename for a constituency."""
        clean_name = self.clean_constituency_name(constituency_name)
        return self.output_dir / f"{clean_name}.csv"
    
    def process_chunk(self, chunk_df, chunk_number):
        """
        Process a single chunk of voter data with enhanced progress tracking.
        
        Args:
            chunk_df: DataFrame chunk to process
            chunk_number: Current chunk number for progress tracking
        """
        # Validate required columns
        required_cols = ['VOTING_CONSTITUENCY_NAME']
        missing_cols = [col for col in required_cols if col not in chunk_df.columns]
        if missing_cols:
            raise ValueError(f"Missing required columns: {missing_cols}")
        
        # Group by constituency with enhanced handling
        constituency_groups = chunk_df.groupby('VOTING_CONSTITUENCY_NAME', dropna=False)
        
        for constituency, group in constituency_groups:
            clean_constituency = self.clean_constituency_name(constituency)
            filename = self.get_constituency_filename(constituency)
            
            # Track unique constituencies
            self.unique_constituencies.add(clean_constituency)
            
            # Update counts
            self.constituency_counts[clean_constituency] += len(group)
            
            # Write to file with optimized I/O
            try:
                if filename not in self.constituency_files:
                    # First write - include header
                    group.to_csv(filename, index=False, encoding='utf-8', mode='w')
                    self.constituency_files[filename] = True
                    self.logger.info(f"Created new file: {filename.name}")
                else:
                    # Append without header for better performance
                    group.to_csv(filename, mode='a', header=False, index=False, encoding='utf-8')
            except Exception as e:
                self.logger.error(f"Error writing to {filename}: {e}")
                raise
        
        # Update progress with enhanced metrics
        self.processed_records += len(chunk_df)
        if self.total_records > 0:
            progress = (self.processed_records / self.total_records) * 100
            elapsed = time.time() - self.start_time
            records_per_sec = self.processed_records / elapsed if elapsed > 0 else 0
            
            print(f"⚡ Chunk {chunk_number}: {self.processed_records:,}/{self.total_records:,} "
                  f"({progress:.1f}%) | {records_per_sec:.0f} records/sec | "
                  f"{len(self.unique_constituencies)} constituencies")
        else:
            print(f"⚡ Chunk {chunk_number}: {self.processed_records:,} records | "
                  f"{len(self.unique_constituencies)} constituencies found")
    
    def process_dataset(self):
        """
        Main processing function - handles the entire Nairobi dataset efficiently.
        """
        self.start_time = time.time()
        
        try:
            # Pre-processing validation
            if not self.input_file.exists():
                raise FileNotFoundError(f"Input file not found: {self.input_file}")
            
            # Estimate total rows for progress tracking
            self.estimate_total_rows()
            
            print(f"\n🔄 Starting chunked processing of Nairobi voter data...")
            self.logger.info("Starting dataset processing")
            
            # Process file in optimized chunks
            chunk_number = 0
            
            for chunk in pd.read_csv(
                self.input_file, 
                chunksize=self.chunk_size, 
                encoding='utf-8', 
                low_memory=False,
                dtype={'EXTERNAL_ID': 'str', 'NATIONAL_ID': 'str'}  # Optimize data types
            ):
                chunk_number += 1
                
                try:
                    self.process_chunk(chunk, chunk_number)
                except Exception as e:
                    self.logger.error(f"Error processing chunk {chunk_number}: {e}")
                    print(f"❌ Error in chunk {chunk_number}: {e}")
                    continue
            
            processing_time = time.time() - self.start_time
            print(f"\n✅ Processing completed successfully in {processing_time:.2f} seconds!")
            self.logger.info(f"Processing completed in {processing_time:.2f} seconds")
            
        except FileNotFoundError as e:
            print(f"❌ File Error: {e}")
            sys.exit(1)
        except pd.errors.EmptyDataError:
            print(f"❌ Error: Input file is empty or corrupted!")
            sys.exit(1)
        except Exception as e:
            print(f"❌ Critical Error: {e}")
            self.logger.error(f"Critical error: {e}")
            sys.exit(1)
    
    def validate_output_integrity(self):
        """Comprehensive validation of output files."""
        print(f"\n🔍 VALIDATING OUTPUT INTEGRITY")
        print("-" * 50)
        
        validation_results = {
            'valid_files': 0,
            'invalid_files': 0,
            'total_output_records': 0,
            'missing_files': []
        }
        
        for constituency, expected_count in self.constituency_counts.items():
            filename = self.get_constituency_filename(constituency)
            
            if not filename.exists():
                validation_results['missing_files'].append(constituency)
                print(f"  ❌ MISSING: {constituency}")
                continue
            
            try:
                # Count actual records in file
                with open(filename, 'r', encoding='utf-8') as f:
                    actual_count = sum(1 for _ in f) - 1  # Subtract header
                
                validation_results['total_output_records'] += actual_count
                
                if actual_count == expected_count:
                    validation_results['valid_files'] += 1
                    print(f"  ✅ {constituency}: {actual_count:,} records")
                else:
                    validation_results['invalid_files'] += 1
                    print(f"  ⚠️  {constituency}: Expected {expected_count}, got {actual_count}")
                    
            except Exception as e:
                validation_results['invalid_files'] += 1
                print(f"  ❌ {constituency}: Validation failed - {e}")
        
        return validation_results
    
    def generate_comprehensive_summary(self):
        """Generate detailed processing summary with validation."""
        print("\n" + "=" * 70)
        print("📊 ULTIMATE PROCESSING SUMMARY - NAIROBI CONSTITUENCIES")
        print("=" * 70)
        
        processing_time = time.time() - self.start_time
        avg_speed = self.processed_records / processing_time if processing_time > 0 else 0
        
        # Basic statistics
        print(f"📈 Total records processed: {self.processed_records:,}")
        print(f"⏱️  Processing time: {processing_time:.2f} seconds")
        print(f"🚀 Average speed: {avg_speed:.0f} records/second")
        print(f"🏛️  Constituencies found: {len(self.constituency_counts)}")
        print(f"📁 Output files created: {len(self.constituency_files)}")
        
        # Detailed constituency breakdown
        print(f"\n📋 NAIROBI CONSTITUENCY BREAKDOWN:")
        print("-" * 60)
        
        # Sort by record count (descending)
        sorted_constituencies = sorted(
            self.constituency_counts.items(), 
            key=lambda x: x[1], 
            reverse=True
        )
        
        for i, (constituency, count) in enumerate(sorted_constituencies, 1):
            filename = self.get_constituency_filename(constituency)
            percentage = (count / self.processed_records * 100) if self.processed_records > 0 else 0
            print(f"  {i:2d}. {constituency:<35} {count:>8,} records ({percentage:5.1f}%) → {filename.name}")
        
        # Validation results
        validation_results = self.validate_output_integrity()
        
        print(f"\n📊 VALIDATION SUMMARY:")
        print("-" * 50)
        print(f"  ✅ Valid files: {validation_results['valid_files']}")
        print(f"  ❌ Invalid files: {validation_results['invalid_files']}")
        print(f"  📊 Total output records: {validation_results['total_output_records']:,}")
        
        if validation_results['total_output_records'] == self.processed_records:
            print("  🎉 PERFECT! No data loss detected!")
        else:
            discrepancy = self.processed_records - validation_results['total_output_records']
            print(f"  ⚠️  Data discrepancy: {discrepancy:,} records")
        
        if validation_results['missing_files']:
            print(f"  📁 Missing files: {validation_results['missing_files']}")
        
        return validation_results
    
    def create_ultimate_zip_archive(self, zip_filename=None, include_log=True):
        """
        Create a comprehensive ZIP archive with all constituency files.
        
        Args:
            zip_filename (str): Custom ZIP filename
            include_log (bool): Include processing log in ZIP
        """
        if zip_filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            zip_filename = self.output_dir / f"nairobi_constituencies_{timestamp}.zip"
        else:
            zip_filename = Path(zip_filename)
        
        print(f"\n📦 Creating ultimate ZIP archive...")
        print(f"🎯 Archive: {zip_filename}")
        
        try:
            files_added = 0
            total_size = 0
            
            with zipfile.ZipFile(zip_filename, 'w', zipfile.ZIP_DEFLATED, compresslevel=6) as zipf:
                # Add all constituency files
                for constituency in self.constituency_counts:
                    filename = self.get_constituency_filename(constituency)
                    if filename.exists():
                        file_size = filename.stat().st_size
                        total_size += file_size
                        
                        zipf.write(filename, filename.name)
                        files_added += 1
                        print(f"  ✅ Added: {filename.name} ({file_size/1024/1024:.1f} MB)")
                
                # Add processing log if requested
                log_file = self.output_dir / 'processing.log'
                if include_log and log_file.exists():
                    zipf.write(log_file, log_file.name)
                    print(f"  📝 Added: {log_file.name}")
                    files_added += 1
            
            # Archive statistics
            zip_size = zip_filename.stat().st_size / (1024 * 1024)  # MB
            compression_ratio = (1 - zip_size / (total_size / 1024 / 1024)) * 100
            
            print(f"\n🎉 ZIP ARCHIVE CREATED SUCCESSFULLY!")
            print(f"📦 Archive: {zip_filename}")
            print(f"📏 Archive size: {zip_size:.1f} MB")
            print(f"📁 Files included: {files_added}")
            print(f"🗜️  Compression ratio: {compression_ratio:.1f}%")
            
            return zip_filename
            
        except Exception as e:
            print(f"❌ Error creating ZIP archive: {e}")
            self.logger.error(f"ZIP creation failed: {e}")
            return None


def run_ultimate_processing():
    """Execute the ultimate Nairobi voter data processing with GOD MODE activated."""
    
    print("🎯 INITIALIZING ULTIMATE NAIROBI PROCESSOR...")
    print("🚀 GOD MODE PROTOCOLS ACTIVATED!")
    print("=" * 70)
    
    # Ultimate configuration for Nairobi dataset
    processor = NairobiVoterProcessor(
        input_file="Nairobi.csv",      # Your 400MB Nairobi dataset
        output_dir="output",           # Clean output directory
        chunk_size=12000               # Optimized for 400MB processing
    )
    
    try:
        # Execute the ultimate processing pipeline
        processor.process_dataset()
        
        # Generate comprehensive summary
        validation_results = processor.generate_comprehensive_summary()
        
        # Create ZIP archive for easy distribution
        zip_file = processor.create_ultimate_zip_archive(include_log=True)
        
        # Final success message
        print("\n" + "=" * 70)
        print("🎉 MISSION ACCOMPLISHED! ULTIMATE PROCESSING COMPLETE!")
        print("🚀 GOD MODE OBJECTIVES ACHIEVED!")
        print("=" * 70)
        
        if validation_results['invalid_files'] == 0:
            print("✅ PERFECT EXECUTION: All files validated successfully!")
        else:
            print(f"⚠️  Minor issues detected: {validation_results['invalid_files']} files need review")
        
        print(f"📊 Total Nairobi constituencies processed: {len(processor.constituency_counts)}")
        print(f"📁 All constituency files saved to: {processor.output_dir}")
        
        if zip_file:
            print(f"📦 ZIP archive ready: {zip_file}")
        
        print("\n🎯 READY FOR DEPLOYMENT! 🎯")
        
    except Exception as e:
        print(f"\n❌ CRITICAL FAILURE: {e}")
        print("🛠️  Check logs for detailed error information.")
        sys.exit(1)


if __name__ == "__main__":
    run_ultimate_processing()