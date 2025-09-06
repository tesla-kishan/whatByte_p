#!/bin/bash

# Healthcare Management Backend - Development Startup Script

echo "🏥 Starting Healthcare Management Backend (Development Mode)"
echo "============================================================"

# Set development settings
export DJANGO_SETTINGS_MODULE=healthcare_backend.settings_dev

# Check if virtual environment is activated
if [[ "$VIRTUAL_ENV" == "" ]]; then
    echo "⚠️  Warning: Virtual environment not detected"
    echo "   Consider activating your virtual environment first"
    echo ""
fi

# Install development dependencies if needed
echo "📦 Checking dependencies..."
pip install -r requirements-dev.txt > /dev/null 2>&1

# Run database setup if needed
if [ ! -f "db.sqlite3" ]; then
    echo "🗄️  Setting up database..."
    python manage.py setup_database
else
    echo "✅ Database already exists"
fi

echo ""
echo "🚀 Starting development server..."
echo "   API will be available at: http://localhost:8000/"
echo "   Admin panel at: http://localhost:8000/admin/"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

# Start the development server
python manage.py runserver
