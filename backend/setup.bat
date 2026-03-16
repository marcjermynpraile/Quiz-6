@echo off
REM Django Backend Setup Script for Windows

echo 🚀 Starting Django Backend Setup...

REM Check if python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed. Please install Python 3.8 or higher.
    pause
    exit /b 1
)

for /f "tokens=*" %%i in ('python --version') do set PYTHON_VERSION=%%i
echo ✓ Python found: %PYTHON_VERSION%

REM Create virtual environment
if not exist "venv" (
    echo 📦 Creating virtual environment...
    python -m venv venv
) else (
    echo ✓ Virtual environment already exists
)

REM Activate virtual environment
echo 🔗 Activating virtual environment...
call venv\Scripts\activate.bat

REM Upgrade pip
echo 📤 Upgrading pip...
python -m pip install --upgrade pip

REM Install requirements
echo 📥 Installing requirements...
pip install -r requirements.txt

REM Create .env file if it doesn't exist
if not exist ".env" (
    echo 🔐 Creating .env file from template...
    copy .env.example .env
    echo ⚠️  Please update .env with your configuration!
) else (
    echo ✓ .env file already exists
)

REM Run migrations
echo 📊 Running migrations...
python manage.py makemigrations
python manage.py migrate

echo.
echo ═══════════════════════════════════════════════════════
echo ✅ Setup Complete!
echo ═══════════════════════════════════════════════════════
echo.
echo Next steps:
echo 1. Update .env file with your configuration
echo 2. Create superuser: python manage.py createsuperuser
echo 3. Run server: python manage.py runserver
echo 4. Access admin: http://localhost:8000/admin/
echo.
pause
