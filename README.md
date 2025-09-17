# Ultimate Voter Data Processor - GOD MODE 🚀

## Overview
This powerful Python tool processes massive voter records CSV files (300+ MB) by splitting them into separate files grouped by Nairobi constituencies. It uses memory-efficient streaming to handle large datasets without overwhelming your system.

## Features
- ⚡ **Memory-Efficient**: Processes data in chunks to handle 300+ MB files
- 🏛️ **Constituency Grouping**: Automatically splits records by `VOTING_CONSTITUENCY_NAME`
- 🛡️ **Data Integrity**: Validates all data and handles missing values
- 📊 **Progress Tracking**: Real-time progress indicators and detailed summaries
- 📦 **ZIP Compression**: Optional bundling of all output files
- 🔧 **Robust Error Handling**: Handles malformed data gracefully

## Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Prepare Your Data
Place your voter records CSV file in the `input/` folder and name it `voter_records.csv`, or modify the script to point to your file.

### 3. Run the Processor
```bash
cd scripts
python constituency_splitter.py
```

## File Structure
```
voter-data-processor/
├── input/                  # Place your CSV file here
│   └── voter_records.csv  # Your massive dataset
├── output/                 # Generated constituency files appear here
│   ├── RUARAKA.csv
│   ├── MATHARE.csv
│   ├── KASARANI.csv
│   └── ...
├── scripts/
│   └── constituency_splitter.py  # Main processor script
├── requirements.txt
└── README.md
```

## Expected CSV Format
Your CSV should contain these columns (among others):
- `EXTERNAL_ID`
- `VOTERS_IDENTIFICATION_NUMBER`
- `TRANSACTION_NUMBER`
- `NATIONAL_ID`
- `SURNAME`
- `GIVEN_NAMES`
- `VOTING_COUNTY_NAME`
- `VOTING_CONSTITUENCY_NAME` ⭐ **Required for grouping**
- `VOTING_WARD_NAME`
- `VOTING_CENTRE_NAME`

## Customization Options

### Modify Processing Parameters
Edit these variables in `constituency_splitter.py`:

```python
# Configuration
INPUT_FILE = "input/voter_records.csv"  # Your CSV file path
OUTPUT_DIR = "output"                   # Where to save constituency files
CHUNK_SIZE = 10000                      # Records per chunk (adjust for memory)
CREATE_ZIP = True                       # Create ZIP archive of all files
```

### Memory Optimization
- **Small Memory Systems**: Set `CHUNK_SIZE = 5000` or lower
- **High Memory Systems**: Set `CHUNK_SIZE = 50000` or higher
- **SSD Storage**: Use larger chunks for better performance

## Advanced Usage

### Programmatic Usage
```python
from constituency_splitter import VoterDataProcessor

# Initialize processor
processor = VoterDataProcessor(
    input_file="path/to/your/data.csv",
    output_dir="output",
    chunk_size=15000
)

# Process the data
processor.process_dataset()

# Generate summary report
processor.generate_summary()

# Create ZIP archive
processor.create_zip_archive("nairobi_constituencies.zip")
```

### Custom Processing
```python
# Process only specific chunks
for chunk_num, chunk in enumerate(pd.read_csv("data.csv", chunksize=10000)):
    if chunk_num < 5:  # Process only first 5 chunks
        processor.process_chunk(chunk)
```

## Output Files

### Individual Constituency Files
Each constituency gets its own CSV file:
- `RUARAKA.csv` - All records for Ruaraka constituency
- `MATHARE.csv` - All records for Mathare constituency  
- `UNKNOWN_CONSTITUENCY.csv` - Records with missing constituency names

### ZIP Archive (Optional)
- `nairobi_constituencies_YYYYMMDD_HHMMSS.zip` - All CSV files bundled

### Processing Summary
The script provides detailed output including:
- Total records processed
- Number of constituencies found
- Record count per constituency
- File validation results
- Processing time and performance metrics

## Error Handling

### Common Issues and Solutions

**File Not Found Error**
```
❌ Error: Input file 'input/voter_records.csv' not found!
```
- Ensure your CSV file is in the correct location
- Check the file path in the script configuration

**Memory Error**
```
MemoryError: Unable to allocate array
```
- Reduce `CHUNK_SIZE` to a smaller value (try 5000 or 1000)
- Close other applications to free memory

**Encoding Issues**
```
UnicodeDecodeError: 'utf-8' codec can't decode
```
- The script automatically handles UTF-8 encoding
- For other encodings, modify the pandas read_csv calls

**Missing Column Error**
```
ValueError: VOTING_CONSTITUENCY_NAME column not found
```
- Verify your CSV has the required column
- Check for typos in column names

## Performance Tips

1. **SSD Storage**: Use SSD drives for input/output for faster processing
2. **Memory**: 8GB+ RAM recommended for optimal performance
3. **Chunk Size**: Start with 10,000 and adjust based on performance
4. **Close Programs**: Close unnecessary applications during processing
5. **Python Version**: Use Python 3.7+ for optimal pandas performance

## Sample Output
```
🚀 ULTIMATE DATA PROCESSOR - GOD MODE ACTIVATED
📁 Input file: input/voter_records.csv
📂 Output directory: output
📊 Chunk size: 10,000 rows
============================================================
📏 Estimating dataset size...
📊 Estimated records: 1,234,567

🔄 Starting chunked processing...

📦 Processing chunk 1...
⚡ Processed: 10,000/1,234,567 (0.8%) - Found 15 constituencies

📦 Processing chunk 2...
⚡ Processed: 20,000/1,234,567 (1.6%) - Found 23 constituencies

...

✅ Processing completed in 45.23 seconds!

============================================================
📊 PROCESSING SUMMARY
============================================================
📈 Total records processed: 1,234,567
🏛️  Total constituencies found: 17
📁 Output files created: 17

📋 CONSTITUENCY BREAKDOWN:
--------------------------------------------------
  KASARANI                     156,789 records → KASARANI.csv
  RUARAKA                      134,567 records → RUARAKA.csv
  MATHARE                      98,234 records → MATHARE.csv
  STAREHE                      87,456 records → STAREHE.csv
  ...

🔍 VALIDATION:
--------------------------------------------------
  ✅ KASARANI: 156,789 records
  ✅ RUARAKA: 134,567 records
  ✅ MATHARE: 98,234 records
  ...

✅ All files created successfully!
✅ Total records in output files: 1,234,567
✅ No data loss detected!

📦 Creating ZIP archive: output/nairobi_constituencies_20250917_143022.zip
  ✅ Added: KASARANI.csv
  ✅ Added: RUARAKA.csv
  ...
✅ ZIP archive created: output/nairobi_constituencies_20250917_143022.zip
📦 Archive size: 245.8 MB
📁 Files included: 17

🎉 MISSION ACCOMPLISHED! All constituencies processed successfully!
```

## Technical Details

### Memory Management
- Uses pandas `chunksize` parameter for streaming
- Processes data in configurable chunks (default: 10,000 rows)
- Appends to output files instead of holding all data in memory

### Data Integrity
- Validates presence of required columns
- Handles missing/null constituency names
- Provides detailed record counts and validation
- Preserves all original columns

### Performance Optimization
- Efficient groupby operations on chunks
- Minimal memory footprint
- Progress tracking without performance impact
- Optimized file I/O operations

## Support
For issues or questions:
1. Check the error messages and solutions above
2. Verify your CSV format matches expectations
3. Ensure you have sufficient disk space for output files
4. Try reducing chunk size if experiencing memory issues

---
**Created by GitHub Copilot - Ultimate Data Copilot in GOD MODE** 🚀