@echo off
echo 🚀 Ultimate Voter Data Processor - Quick Setup
echo ==========================================

echo 📦 Installing required packages...
pip install pandas

echo.
echo 📁 Creating folder structure...
if not exist "input" mkdir input
if not exist "output" mkdir output

echo.
echo 📝 Setup complete! 
echo.
echo To use the processor:
echo 1. Place your CSV file in the 'input' folder as 'voter_records.csv'
echo 2. Run: python scripts\constituency_splitter.py
echo 3. Find your constituency files in the 'output' folder
echo.
echo For examples: python example_usage.py
echo.
pause