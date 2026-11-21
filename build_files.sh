#!/usr/bin/env bash
# Vercel Build Script for Chintamani Sound
echo "Building project packages..."
python3 -m pip install -r requirements.txt

echo "Collecting static assets with WhiteNoise..."
python3 manage.py collectstatic --noinput --clear

echo "Applying database migrations..."
python3 manage.py migrate --noinput

echo "Vercel Build Complete!"
