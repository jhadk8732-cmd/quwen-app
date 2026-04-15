#!/usr/bin/env python3
"""
Social Media Auto-Poster Agent
Upload videos to YouTube, Instagram, and Facebook with a single command.
"""

import os
import sys
import argparse
import logging
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class SocialMediaPoster:
    """Main class for posting videos to social media platforms."""
    
    def __init__(self):
        self.youtube_client = None
        self.instagram_client = None
        self.facebook_token = os.getenv('FACEBOOK_PAGE_ACCESS_TOKEN')
        self.facebook_page_id = os.getenv('FACEBOOK_PAGE_ID')
        
    def setup_youtube(self):
        """Initialize YouTube API client."""
        try:
            from google_auth_oauthlib.flow import InstalledAppFlow
            from google.auth.transport.requests import Request
            from googleapiclient.discovery import build
            import pickle
            
            SCOPES = ['https://www.googleapis.com/auth/youtube.upload']
            TOKEN_FILE = 'token.pickle'
            CLIENT_SECRET_FILE = os.getenv('YOUTUBE_CLIENT_SECRET_FILE', 'client_secret.json')
            
            creds = None
            
            if os.path.exists(TOKEN_FILE):
                with open(TOKEN_FILE, 'rb') as token:
                    creds = pickle.load(token)
            
            if not creds or not creds.valid:
                if creds and creds.expired and creds.refresh_token:
                    creds.refresh(Request())
                else:
                    if not os.path.exists(CLIENT_SECRET_FILE):
                        logger.error(f"Client secret file '{CLIENT_SECRET_FILE}' not found!")
                        logger.info("Please download it from Google Cloud Console")
                        return False
                    
                    flow = InstalledAppFlow.from_client_secrets_file(CLIENT_SECRET_FILE, SCOPES)
                    creds = flow.run_local_server(port=0)
                
                with open(TOKEN_FILE, 'wb') as token:
                    pickle.dump(creds, token)
            
            self.youtube_client = build('youtube', 'v3', credentials=creds)
            logger.info("✅ YouTube client initialized successfully")
            return True
            
        except Exception as e:
            logger.error(f"❌ YouTube setup failed: {str(e)}")
            return False
    
    def setup_instagram(self):
        """Initialize Instagram client."""
        try:
            from instagrapi import Client
            
            username = os.getenv('INSTAGRAM_USERNAME')
            password = os.getenv('INSTAGRAM_PASSWORD')
            
            if not username or not password:
                logger.error("Instagram credentials not found in .env file")
                return False
            
            self.instagram_client = Client()
            self.instagram_client.login(username, password)
            logger.info("✅ Instagram client initialized successfully")
            return True
            
        except Exception as e:
            logger.error(f"❌ Instagram setup failed: {str(e)}")
            return False
    
    def post_to_youtube(self, video_path, title, description, tags=None, privacy='private'):
        """Upload video to YouTube."""
        try:
            from googleapiclient.http import MediaFileUpload
            from googleapiclient.errors import HttpError
            
            if not self.youtube_client:
                logger.error("YouTube client not initialized")
                return False
            
            if not os.path.exists(video_path):
                logger.error(f"Video file not found: {video_path}")
                return False
            
            privacy_statuses = {
                'public': 'public',
                'private': 'private',
                'unlisted': 'unlisted'
            }
            
            body = {
                'snippet': {
                    'title': title,
                    'description': description,
                    'tags': tags.split(',') if tags else [],
                    'categoryId': '22'  # People & Blogs
                },
                'status': {
                    'privacyStatus': privacy_statuses.get(privacy.lower(), 'private')
                }
            }
            
            media = MediaFileUpload(video_path, chunksize=-1, resumable=True)
            
            request = self.youtube_client.videos().insert(
                part=','.join(body.keys()),
                body=body,
                media_body=media
            )
            
            logger.info("📤 Uploading to YouTube...")
            response = request.execute()
            
            video_url = f"https://www.youtube.com/watch?v={response['id']}"
            logger.info(f"✅ YouTube upload successful!")
            logger.info(f"🔗 Video URL: {video_url}")
            return True
            
        except HttpError as e:
            logger.error(f"❌ YouTube upload failed: {e.content.decode() if hasattr(e, 'content') else str(e)}")
            return False
        except Exception as e:
            logger.error(f"❌ YouTube upload failed: {str(e)}")
            return False
    
    def post_to_instagram(self, video_path, title, description):
        """Post video to Instagram as Reel."""
        try:
            if not self.instagram_client:
                logger.error("Instagram client not initialized")
                return False
            
            if not os.path.exists(video_path):
                logger.error(f"Video file not found: {video_path}")
                return False
            
            caption = f"{title}\n\n{description}"
            
            logger.info("📤 Uploading to Instagram...")
            
            # Try to post as Reel first
            try:
                self.instagram_client.clip_upload(
                    video_path,
                    extra_data={
                        "caption": caption,
                    }
                )
                logger.info("✅ Instagram Reel posted successfully!")
            except Exception as reel_error:
                logger.warning(f"Reel upload failed, trying as regular video: {reel_error}")
                
                # Fallback to regular video upload
                self.instagram_client.video_upload(
                    video_path,
                    caption=caption
                )
                logger.info("✅ Instagram video posted successfully!")
            
            return True
            
        except Exception as e:
            logger.error(f"❌ Instagram post failed: {str(e)}")
            return False
    
    def post_to_facebook(self, video_path, title, description):
        """Post video to Facebook Page."""
        try:
            import requests
            
            if not self.facebook_token:
                logger.error("Facebook access token not found in .env file")
                return False
            
            if not os.path.exists(video_path):
                logger.error(f"Video file not found: {video_path}")
                return False
            
            upload_url = f"https://graph-video.facebook.com/{self.facebook_page_id}/videos"
            
            params = {
                'access_token': self.facebook_token,
                'description': f"{title}\n\n{description}",
                'published': 'true'
            }
            
            logger.info("📤 Uploading to Facebook...")
            
            with open(video_path, 'rb') as video_file:
                files = {'source': video_file}
                response = requests.post(upload_url, data=params, files=files)
            
            result = response.json()
            
            if 'id' in result:
                video_url = f"https://www.facebook.com/{self.facebook_page_id}/videos/{result['id']}"
                logger.info("✅ Facebook upload successful!")
                logger.info(f"🔗 Video URL: {video_url}")
                return True
            else:
                logger.error(f"❌ Facebook upload failed: {result}")
                return False
                
        except Exception as e:
            logger.error(f"❌ Facebook post failed: {str(e)}")
            return False
    
    def post_to_all(self, video_path, title, description, tags=None, privacy='private'):
        """Post video to all configured platforms."""
        results = {
            'youtube': False,
            'instagram': False,
            'facebook': False
        }
        
        logger.info("=" * 60)
        logger.info("🚀 Starting Multi-Platform Upload")
        logger.info("=" * 60)
        logger.info(f"📹 Video: {video_path}")
        logger.info(f"📝 Title: {title}")
        logger.info(f"📄 Description: {description[:50]}...")
        logger.info("=" * 60)
        
        # YouTube
        logger.info("\n[1/3] Setting up YouTube...")
        if self.setup_youtube():
            results['youtube'] = self.post_to_youtube(video_path, title, description, tags, privacy)
        
        # Instagram
        logger.info("\n[2/3] Setting up Instagram...")
        if self.setup_instagram():
            results['instagram'] = self.post_to_instagram(video_path, title, description)
        
        # Facebook
        logger.info("\n[3/3] Setting up Facebook...")
        results['facebook'] = self.post_to_facebook(video_path, title, description)
        
        # Summary
        logger.info("\n" + "=" * 60)
        logger.info("📊 UPLOAD SUMMARY")
        logger.info("=" * 60)
        logger.info(f"YouTube:    {'✅ Success' if results['youtube'] else '❌ Failed'}")
        logger.info(f"Instagram:  {'✅ Success' if results['instagram'] else '❌ Failed'}")
        logger.info(f"Facebook:   {'✅ Success' if results['facebook'] else '❌ Failed'}")
        logger.info("=" * 60)
        
        success_count = sum(results.values())
        if success_count == 3:
            logger.info("🎉 All platforms uploaded successfully!")
        elif success_count > 0:
            logger.info(f"⚠️  {success_count}/3 platforms uploaded successfully")
        else:
            logger.info("❌ All uploads failed")
        
        return results


def main():
    parser = argparse.ArgumentParser(
        description='Social Media Auto-Poster - Upload videos to YouTube, Instagram, and Facebook',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Post to all platforms
  python social_media_poster.py --video_path video.mp4 --title "My Video" --description "Check this out!"
  
  # Post to specific platform only
  python social_media_poster.py --video_path video.mp4 --title "Test" --platform youtube
  
  # With custom tags and privacy
  python social_media_poster.py --video_path video.mp4 --title "Viral Video" --tags "trending,viral" --privacy public
        """
    )
    
    parser.add_argument('--video_path', required=True, help='Path to video file (MP4)')
    parser.add_argument('--title', required=True, help='Video title')
    parser.add_argument('--description', default='', help='Video description')
    parser.add_argument('--tags', default='', help='Comma-separated tags (for YouTube)')
    parser.add_argument('--privacy', default='private', choices=['public', 'private', 'unlisted'],
                       help='Privacy setting for YouTube (default: private)')
    parser.add_argument('--platform', default='all', choices=['all', 'youtube', 'instagram', 'facebook'],
                       help='Platform to post to (default: all)')
    
    args = parser.parse_args()
    
    # Validate video file
    if not os.path.exists(args.video_path):
        logger.error(f"❌ Video file not found: {args.video_path}")
        sys.exit(1)
    
    # Create poster instance
    poster = SocialMediaPoster()
    
    # Post based on platform selection
    if args.platform == 'all':
        poster.post_to_all(
            video_path=args.video_path,
            title=args.title,
            description=args.description,
            tags=args.tags,
            privacy=args.privacy
        )
    elif args.platform == 'youtube':
        if poster.setup_youtube():
            poster.post_to_youtube(
                video_path=args.video_path,
                title=args.title,
                description=args.description,
                tags=args.tags,
                privacy=args.privacy
            )
    elif args.platform == 'instagram':
        if poster.setup_instagram():
            poster.post_to_instagram(
                video_path=args.video_path,
                title=args.title,
                description=args.description
            )
    elif args.platform == 'facebook':
        poster.post_to_facebook(
            video_path=args.video_path,
            title=args.title,
            description=args.description
        )


if __name__ == '__main__':
    main()
