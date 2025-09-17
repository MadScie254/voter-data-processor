@echo off
echo =====================================
echo NAIROBI CONSTITUENCY PROCESSOR
echo GOD MODE ACTIVATED! 
echo =====================================
echo.

:: Check if Python is available
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python and try again
    pause
    exit /b 1
)

:: Check if pandas is available
echo Checking dependencies...
python -c "import pandas" >nul 2>&1
if %errorlevel% neq 0 (
    echo Installing required packages...
    pip install pandas
)

:: Run the processing
echo.
echo Starting processing...
python run_processing.py

echo.
echo Processing completed!
pause