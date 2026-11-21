@echo off
title Chintamani Sound - Dolby Systems Web Server
echo ==============================================================
echo Starting Chintamani Sound Django Server...
echo Base Location: Lhasurne, Koregaon (Satara)
echo Website URL:   http://127.0.0.1:8000/
echo Admin Panel:   http://127.0.0.1:8000/admin/
echo Admin Login:   admin / admin123
echo ==============================================================
echo.

python manage.py runserver 127.0.0.1:8000
if %errorlevel% neq 0 (
    echo.
    echo Trying with Python launcher py...
    py manage.py runserver 127.0.0.1:8000
)

pause
