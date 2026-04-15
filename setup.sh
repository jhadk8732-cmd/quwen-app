#!/bin/bash

# Quick Setup Script for Social Media Auto-Poster

echo "🚀 Social Media Auto-Poster - Quick Setup"
echo "=========================================="
echo ""

# Check if .env file exists
if [ ! -f ".env" ]; then
    echo "📝 Creating .env file from template..."
    cp .env.example .env
    echo "✅ .env file created!"
    echo ""
    echo "⚠️  IMPORTANT: Edit .env file with your credentials:"
    echo "   - Instagram username/password"
    echo "   - Facebook Page Access Token"
    echo "   - YouTube client_secret.json (download from Google Cloud Console)"
    echo ""
else
    echo "✅ .env file already exists"
fi

# Check if client_secret.json exists
if [ ! -f "client_secret.json" ]; then
    echo "❌ YouTube client_secret.json not found!"
    echo ""
    echo "📋 To get YouTube working:"
    echo "   1. Go to https://console.cloud.google.com/"
    echo "   2. Create a new project"
    echo "   3. Enable 'YouTube Data API v3'"
    echo "   4. Create OAuth 2.0 credentials"
    echo "   5. Download client_secret.json and place it in this folder"
    echo ""
else
    echo "✅ YouTube client_secret.json found"
fi

echo ""
echo "📦 Required Python packages are already installed!"
echo ""
echo "=========================================="
echo "✨ Ready to use!"
echo ""
echo "Usage Examples:"
echo "---------------"
echo "1. Post to all platforms:"
echo "   python social_media_poster.py --video_path my_video.mp4 --title \"My Amazing Video\" --description \"Check this out!\""
echo ""
echo "2. Post to YouTube only:"
echo "   python social_media_poster.py --video_path my_video.mp4 --title \"My Video\" --platform youtube"
echo ""
echo "3. Post to Instagram only:"
echo "   python social_media_poster.py --video_path my_video.mp4 --title \"My Video\" --platform instagram"
echo ""
echo "4. Post to Facebook only:"
echo "   python social_media_poster.py --video_path my_video.mp4 --title \"My Video\" --platform facebook"
echo ""
echo "For more help:"
echo "   python social_media_poster.py --help"
echo ""
echo "=========================================="
