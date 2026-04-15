# Social Media Auto-Poster Agent

Ek complete Python agent jo YouTube, Instagram, aur Facebook par ek click mein video post karta hai.

## Features

- ✅ **YouTube** par video upload (Title, Description, Tags, Privacy settings ke saath)
- ✅ **Instagram** par Reel/Video post
- ✅ **Facebook** par video post
- ✅ **Single Click** - Ek command se teeno platforms par post
- ✅ **Configuration File** - Easy setup with `.env` file
- ✅ **Error Handling** - Proper error messages aur logging

## Setup Instructions

### Step 1: API Credentials Setup

#### YouTube API Setup:
1. Visit [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project
3. Enable "YouTube Data API v3"
4. Create OAuth 2.0 credentials
5. Download `client_secret.json`

#### Instagram Setup:
- Username aur password directly `.env` file mein daalein
- Two-factor authentication disable karein ya app password use karein

#### Facebook Setup:
1. Visit [Facebook Developers](https://developers.facebook.com/)
2. Create an app
3. Get Page Access Token from [Graph API Explorer](https://developers.facebook.com/tools/explorer/)
4. Permissions: `pages_manage_posts`, `pages_read_engagement`, `publish_video`

### Step 2: Environment Variables

`.env` file create karein aur neeche diye gaye variables set karein:

```bash
# YouTube OAuth
YOUTUBE_CLIENT_SECRET_FILE=client_secret.json

# Instagram Login
INSTAGRAM_USERNAME=your_username
INSTAGRAM_PASSWORD=your_password

# Facebook Page Access Token
FACEBOOK_PAGE_ACCESS_TOKEN=your_page_access_token_here
FACEBOOK_PAGE_ID=your_page_id_here
```

### Step 3: Run the Agent

```bash
python social_media_poster.py --video_path path/to/video.mp4 --title "My Video Title" --description "Video description here"
```

## Usage Examples

### Post to all platforms:
```bash
python social_media_poster.py --video_path video.mp4 --title "Amazing Video" --description "Check this out!" --tags "viral,trending"
```

### Post to specific platform only:
```bash
# YouTube only
python social_media_poster.py --video_path video.mp4 --title "Test" --platform youtube

# Instagram only
python social_media_poster.py --video_path video.mp4 --title "Test" --platform instagram

# Facebook only
python social_media_poster.py --video_path video.mp4 --title "Test" --platform facebook
```

## Requirements

- Python 3.8+
- Internet connection
- Valid API credentials for each platform
- Video file (MP4 format recommended)

## Important Notes

⚠️ **YouTube**: First time run karne par browser open hoga authentication ke liye
⚠️ **Instagram**: Official API nahi hai, third-party library use ho rahi hai
⚠️ **Facebook**: Page access token expire ho sakta hai, long-lived token use karein
⚠️ **Video Size**: Har platform ki apni size limits hoti hain

## Troubleshooting

1. **YouTube Authentication Error**: `client_secret.json` check karein aur browser se authenticate karein
2. **Instagram Login Error**: Username/password sahi hai check karein, 2FA disable karein
3. **Facebook Permission Error**: Access token mein proper permissions hain verify karein
