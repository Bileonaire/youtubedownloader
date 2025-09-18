#!/usr/bin/env python3
"""
YouTube Video/Audio Downloader Script

This script downloads YouTube videos or audio (MP3) from an array of URLs.
Requires yt-dlp library to be installed.

Features:
- Download videos in best available quality (MP4)
- Download audio in MP3 format (192 kbps)
- Interactive menu to choose download type
- Separate directories for videos and audio files
- Direct download without quality selection prompts

Usage:
    python download_youtube_videos.py
"""

import os
import sys
from pathlib import Path

try:
    import yt_dlp
except ImportError:
    print("Error: yt-dlp library not found.")
    print("Please install it using: pip install yt-dlp")
    sys.exit(1)


def download_video(url, output_dir="downloads", download_type="video", video_quality=None):
    """
    Download a single YouTube video or audio.

    Args:
        url (str): YouTube video URL
        output_dir (str): Directory to save the file
        download_type (str): "video" or "audio" - determines download format
        video_quality (str): Specific format ID for video quality

    Returns:
        bool: True if download successful, False otherwise
    """
    # Create output directory if it doesn't exist
    Path(output_dir).mkdir(exist_ok=True)

    # Configure yt-dlp options based on download type
    if download_type == "audio":
        ydl_opts = {
            'outtmpl': os.path.join(output_dir, '%(title)s.%(ext)s'),
            'format': 'bestaudio/best',  # Download best audio quality
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',  # 192 kbps MP3 quality
            }],
            'noplaylist': True,  # Don't download playlists
            'no_check_certificate': False,  # Use proper SSL verification
            'ignoreerrors': True,  # Continue on download errors
            'extractor_retries': 3,  # Retry on extraction errors
            'fragment_retries': 3,  # Retry on fragment errors
            'socket_timeout': 30,  # Set socket timeout
        }
    else:  # video
        if video_quality:
            format_selector = video_quality
        else:
            format_selector = 'best'  # Download best available quality

        ydl_opts = {
            'outtmpl': os.path.join(output_dir, '%(title)s.%(ext)s'),
            'format': format_selector,
            'noplaylist': True,  # Don't download playlists
            'no_check_certificate': False,  # Use proper SSL verification
            'ignoreerrors': True,  # Continue on download errors
            'extractor_retries': 3,  # Retry on extraction errors
            'fragment_retries': 3,  # Retry on fragment errors
            'socket_timeout': 30,  # Set socket timeout
        }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            # Get video info first
            info = ydl.extract_info(url, download=False)
            title = info.get('title', 'Unknown')
            print(f"Downloading: {title}")

            # Download the video
            ydl.download([url])
            print(f"✓ Successfully downloaded: {title}")
            return True

    except Exception as e:
        print(f"✗ Error downloading {url}: {str(e)}")
        return False


def main():
    """Main function to download videos or audio from the array."""

    # Array of YouTube video URLs
    video_urls = [
        "https://youtu.be/o1YdpxtfBEo?list=RDo1YdpxtfBEo",
        "https://www.youtube.com/watch?v=cNlbk5zrpMk"
    ]

    # You can replace the above URLs with your desired videos
    # Just make sure they are valid YouTube URLs

    print("YouTube Downloader")
    print("=" * 50)
    print("Choose download type:")
    print("1. Video (MP4) [default]")
    print("2. Audio (MP3)")

    while True:
        try:
            choice = input("\nEnter your choice (1 or 2, press Enter for video): ").strip()
            if choice == "1" or choice == "":
                download_type = "video"
                output_dir = "downloads/videos"
                file_type = "videos"
                break
            elif choice == "2":
                download_type = "audio"
                output_dir = "downloads/audio"
                file_type = "audio files (MP3)"
                break
            else:
                print("Invalid choice. Please enter 1 or 2, or press Enter for video.")
        except KeyboardInterrupt:
            print("\nDownload cancelled.")
            return

    # Set video quality to best available by default
    video_quality = None
    if download_type == "video":
        print("Using best available video quality...")

    print(f"\nPreparing to download {len(video_urls)} {file_type}...")
    print()

    # Download each video/audio
    successful_downloads = 0
    for i, url in enumerate(video_urls, 1):
        print(f"[{i}/{len(video_urls)}] Processing: {url}")
        if download_video(url, output_dir, download_type, video_quality):
            successful_downloads += 1
        print()

    # Summary
    print("=" * 50)
    print(f"Download complete!")
    print(f"Successfully downloaded: {successful_downloads}/{len(video_urls)} {file_type}")
    print(f"Files saved to: {os.path.abspath(output_dir)} directory")


if __name__ == "__main__":
    main()
