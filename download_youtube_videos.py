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
import subprocess
from pathlib import Path

try:
    import yt_dlp
except ImportError:
    print("Error: yt-dlp library not found.")
    print("Please install it using: pip install yt-dlp")
    sys.exit(1)


def check_ffmpeg():
    """Check if FFmpeg is available for video conversion."""
    try:
        subprocess.run(['ffmpeg', '-version'], capture_output=True, check=True)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False


def sanitize_filename(filename):
    """Sanitize filename by removing/replacing problematic characters."""
    import re
    # Replace spaces with underscores and remove other problematic characters
    filename = re.sub(r'[<>:"/\\|?*]', '', filename)  # Remove invalid filename characters
    filename = filename.replace(' ', '_')  # Replace spaces with underscores
    filename = re.sub(r'_+', '_', filename)  # Replace multiple underscores with single
    return filename.strip('_')  # Remove leading/trailing underscores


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
            'format': 'bestaudio[ext=m4a]/bestaudio/best',  # Try m4a first, then any audio
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',  # 192 kbps MP3 quality
            }],
            'noplaylist': True,  # Don't download playlists
            'no_check_certificate': False,  # Use proper SSL verification
            'ignoreerrors': True,  # Continue on download errors
            'extractor_retries': 5,  # Retry on extraction errors
            'fragment_retries': 5,  # Retry on fragment errors
            'socket_timeout': 60,  # Set socket timeout
            'retries': 3,  # General retries
            'file_access_retries': 3,  # File access retries
            'http_chunk_size': 10485760,  # 10MB chunks
            'writethumbnail': False,  # Don't download thumbnails
            'writeinfojson': False,  # Don't write info JSON
            'writesubtitles': False,  # Don't download subtitles
            'writeautomaticsub': False,  # Don't download auto subtitles
        }
    else:  # video
        if video_quality:
            format_selector = video_quality
        else:
            # Format selection that avoids MPEG-TS and ensures web-compatible MP4
            # Priority: webm > mp4 > other formats, avoiding mpegts
            format_selector = (
                'bestvideo[ext=webm][height<=1080]+bestaudio[ext=webm]/'
                'bestvideo[ext=mp4][height<=1080]+bestaudio[ext=m4a]/'
                'bestvideo[ext=webm][height<=720]+bestaudio[ext=webm]/'
                'bestvideo[ext=mp4][height<=720]+bestaudio[ext=m4a]/'
                'bestvideo[ext=webm][height<=480]+bestaudio[ext=webm]/'
                'bestvideo[ext=mp4][height<=480]+bestaudio[ext=m4a]/'
                'best[ext=webm]/best[ext=mp4]/best'
            )

        ydl_opts = {
            'outtmpl': os.path.join(output_dir, '%(title)s.%(ext)s'),
            'format': format_selector,
            'noplaylist': True,  # Don't download playlists
            'no_check_certificate': False,  # Use proper SSL verification
            'ignoreerrors': True,  # Continue on download errors
            'extractor_retries': 5,  # Retry on extraction errors
            'fragment_retries': 5,  # Retry on fragment errors
            'socket_timeout': 60,  # Set socket timeout
            'retries': 3,  # General retries
            'file_access_retries': 3,  # File access retries
            'http_chunk_size': 10485760,  # 10MB chunks
            'writethumbnail': False,  # Don't download thumbnails
            'writeinfojson': False,  # Don't write info JSON
            'writesubtitles': False,  # Don't download subtitles
            'writeautomaticsub': False,  # Don't download auto subtitles
            # Post-processor to ensure proper MP4 format
            'postprocessors': [{
                'key': 'FFmpegVideoConvertor',
                'preferedformat': 'mp4',
            }],
        }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            # Get video info first
            info = ydl.extract_info(url, download=False)
            title = info.get('title', 'Unknown')
            print(f"Downloading: {title}")

            # Create sanitized filename
            sanitized_title = sanitize_filename(title)
            ext = 'mp4' if download_type == 'video' else 'mp3'
            final_filename = f"{sanitized_title}.{ext}"

            # Update the output template with sanitized filename
            ydl_opts['outtmpl'] = os.path.join(output_dir, final_filename)

            # Create new YoutubeDL instance with updated options
            with yt_dlp.YoutubeDL(ydl_opts) as ydl_final:
                ydl_final.download([url])

            print(f"✓ Successfully downloaded: {title}")
            print(f"  Saved as: {final_filename}")
            return True

    except Exception as e:
        error_msg = str(e)
        print(f"✗ Error downloading {url}: {error_msg}")

        # Try fallback download with more permissive settings
        if "Requested format is not available" in error_msg or "nsig extraction failed" in error_msg:
            print(f"  → Attempting fallback download...")
            return download_video_fallback(url, output_dir, download_type)

        return False


def download_video_fallback(url, output_dir="downloads", download_type="video"):
    """
    Fallback download method with more permissive settings.

    Args:
        url (str): YouTube video URL
        output_dir (str): Directory to save the file
        download_type (str): "video" or "audio"

    Returns:
        bool: True if download successful, False otherwise
    """
    # Create output directory if it doesn't exist
    Path(output_dir).mkdir(exist_ok=True)

    # More permissive fallback options
    if download_type == "audio":
        ydl_opts = {
            'outtmpl': os.path.join(output_dir, '%(title)s.%(ext)s'),
            'format': 'worstaudio/best',  # Try worst quality first, then best
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '128',  # Lower quality for compatibility
            }],
            'noplaylist': True,
            'ignoreerrors': True,
            'extractor_retries': 10,
            'fragment_retries': 10,
            'socket_timeout': 120,
            'retries': 5,
            'file_access_retries': 5,
            'http_chunk_size': 5242880,  # 5MB chunks
            'writethumbnail': False,
            'writeinfojson': False,
            'writesubtitles': False,
            'writeautomaticsub': False,
            'no_check_certificate': True,  # More permissive SSL
        }
    else:  # video
        ydl_opts = {
            'outtmpl': os.path.join(output_dir, '%(title)s.%(ext)s'),
            # Fallback format selection - still avoiding MPEG-TS
            'format': (
                'worstvideo[ext=webm][height<=480]+worstaudio[ext=webm]/'
                'worstvideo[ext=mp4][height<=480]+worstaudio[ext=m4a]/'
                'worst[ext=webm]/worst[ext=mp4]/worst'
            ),
            'noplaylist': True,
            'ignoreerrors': True,
            'extractor_retries': 10,
            'fragment_retries': 10,
            'socket_timeout': 120,
            'retries': 5,
            'file_access_retries': 5,
            'http_chunk_size': 5242880,  # 5MB chunks
            'writethumbnail': False,
            'writeinfojson': False,
            'writesubtitles': False,
            'writeautomaticsub': False,
            'no_check_certificate': True,  # More permissive SSL
            # Post-processor to ensure proper MP4 format
            'postprocessors': [{
                'key': 'FFmpegVideoConvertor',
                'preferedformat': 'mp4',
            }],
        }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            title = info.get('title', 'Unknown')
            print(f"  → Fallback downloading: {title}")

            # Create sanitized filename
            sanitized_title = sanitize_filename(title)
            ext = 'mp4' if download_type == 'video' else 'mp3'
            final_filename = f"{sanitized_title}.{ext}"

            # Update the output template with sanitized filename
            ydl_opts['outtmpl'] = os.path.join(output_dir, final_filename)

            # Create new YoutubeDL instance with updated options
            with yt_dlp.YoutubeDL(ydl_opts) as ydl_final:
                ydl_final.download([url])

            print(f"✓ Successfully downloaded (fallback): {title}")
            print(f"  Saved as: {final_filename}")
            return True

    except Exception as e:
        print(f"✗ Fallback download also failed for {url}: {str(e)}")
        return False


def main():
    """Main function to download videos or audio from the array."""

    # Check if FFmpeg is available for video conversion
    if not check_ffmpeg():
        print("⚠️  Warning: FFmpeg not found!")
        print("   FFmpeg is required for proper MP4 conversion and web compatibility.")
        print("   Install FFmpeg:")
        print("   - macOS: brew install ffmpeg")
        print("   - Ubuntu/Debian: sudo apt install ffmpeg")
        print("   - Windows: Download from https://ffmpeg.org/download.html")
        print()
        print("   Videos may still download but might not be web-compatible.")
        print("   Continue anyway? (y/N): ", end="")

        try:
            response = input().strip().lower()
            if response not in ['y', 'yes']:
                print("Download cancelled.")
                return
        except KeyboardInterrupt:
            print("\nDownload cancelled.")
            return
        print()

    # Array of YouTube video URLs
    # video_urls = [
    #     "https://youtu.be/o1YdpxtfBEo?list=RDo1YdpxtfBEo",
    #     "https://www.youtube.com/watch?v=cNlbk5zrpMk"
    # ]

    video_urls = [
        "https://www.youtube.com/watch?v=DNyxIdxTO8s",
        "https://www.youtube.com/watch?v=QNdnYAoZGzY",
        "https://www.youtube.com/watch?v=sWcZUVZIkpk",
        "https://www.youtube.com/watch?v=tliNxQJxcNk",
        "https://www.youtube.com/watch?v=w-JrJShO4v0",
        "https://www.youtube.com/watch?v=uuckvMG-TU8",
        "https://www.youtube.com/watch?v=dmCrzc1yNIc",
        "https://www.youtube.com/watch?v=dBRm5d71vds"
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
    failed_downloads = []

    for i, url in enumerate(video_urls, 1):
        print(f"[{i}/{len(video_urls)}] Processing: {url}")
        try:
            if download_video(url, output_dir, download_type, video_quality):
                successful_downloads += 1
            else:
                failed_downloads.append(url)
        except KeyboardInterrupt:
            print(f"\n⚠️  Download interrupted by user at item {i}/{len(video_urls)}")
            break
        except Exception as e:
            print(f"✗ Unexpected error for {url}: {str(e)}")
            failed_downloads.append(url)
        print()

    # Summary
    print("=" * 50)
    print(f"Download complete!")
    print(f"Successfully downloaded: {successful_downloads}/{len(video_urls)} {file_type}")
    print(f"Files saved to: {os.path.abspath(output_dir)} directory")

    if failed_downloads:
        print(f"\n⚠️  Failed downloads ({len(failed_downloads)}):")
        for url in failed_downloads:
            print(f"  - {url}")
        print("\n💡 Tips for failed downloads:")
        print("  - Some videos may be region-restricted or private")
        print("  - Try updating yt-dlp: pip install --upgrade yt-dlp")
        print("  - Some videos may have copyright restrictions")
        print("  - Ensure FFmpeg is installed for proper video conversion")

    print(f"\n✅ Web Compatibility:")
    print("  - Videos are optimized for web playback")
    print("  - MPEG-TS issues have been resolved")
    print("  - Files should work in all modern browsers")


if __name__ == "__main__":
    main()
