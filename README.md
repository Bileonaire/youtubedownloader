# YouTube Video/Audio Downloader

A simple Python script to download YouTube videos and audio files with an easy-to-use interface.

## Features

- 🎥 **Video Downloads**: Download videos in best available quality (MP4)
- 🎵 **Audio Downloads**: Download audio as MP3 files (192 kbps)
- ⚡ **Quick & Easy**: Just press Enter for video downloads
- 📁 **Organized**: Separate directories for videos and audio files
- 🔧 **No Dependencies**: Works without FFmpeg

## Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/yt-download.git
   cd yt-download
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv youtube_downloader_env
   source youtube_downloader_env/bin/activate  # On Windows: youtube_downloader_env\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Quick Start

1. **Add your YouTube URLs**
   Edit the `video_urls` list in `download_youtube_videos.py`:
   ```python
   video_urls = [
       "https://youtu.be/your-video-id",
       "https://www.youtube.com/watch?v=another-video-id",
       # Add more URLs as needed
   ]
   ```

2. **Run the script**
   ```bash
   python download_youtube_videos.py
   ```

3. **Choose download type**
   - Press **Enter** or type **1** for video (MP4) - *default*
   - Type **2** for audio (MP3)

4. **Wait for downloads**
   - Videos are saved to `downloads/videos/`
   - Audio files are saved to `downloads/audio/`

### Example

```bash
$ python download_youtube_videos.py

YouTube Downloader
==================================================
Choose download type:
1. Video (MP4) [default]
2. Audio (MP3)

Enter your choice (1 or 2, press Enter for video):

Using best available video quality...

Preparing to download 2 videos...

[1/2] Processing: https://youtu.be/your-video-id
Downloading: Your Video Title
✓ Successfully downloaded: Your Video Title

[2/2] Processing: https://www.youtube.com/watch?v=another-video-id
Downloading: Another Video Title
✓ Successfully downloaded: Another Video Title

==================================================
Download complete!
Successfully downloaded: 2/2 videos
Files saved to: /path/to/downloads/videos directory
```

## File Structure

```
yt-download/
├── download_youtube_videos.py    # Main script
├── requirements.txt              # Python dependencies
├── README.md                     # This file
├── .gitignore                    # Git ignore rules
└── downloads/                    # Downloaded files
    ├── videos/                   # Video files (MP4)
    └── audio/                    # Audio files (MP3)
```

## Configuration

### Video Quality
- Videos are downloaded in the **best available quality** automatically
- No quality selection needed - the script picks the highest resolution

### Audio Quality
- Audio files are converted to MP3 format
- Quality: 192 kbps (good balance of quality and file size)

### Customization
You can modify the script to:
- Change output directories
- Adjust audio quality settings
- Add more video URLs
- Modify download options

## Requirements

- `yt-dlp` - YouTube video downloader library
- Python 3.7+

## Troubleshooting

### Common Issues

1. **"yt-dlp library not found"**
   ```bash
   pip install yt-dlp
   ```

2. **Permission errors**
   - Make sure you have write permissions in the download directory
   - Try running with administrator/sudo privileges if needed

3. **Download failures**
   - Check your internet connection
   - Verify the YouTube URLs are valid and accessible
   - Some videos may be region-restricted or private

### Getting Help

- Check the [yt-dlp documentation](https://github.com/yt-dlp/yt-dlp) for advanced options
- Open an issue on GitHub if you encounter bugs
- Make sure your Python version is 3.7 or higher

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is open source and available under the [MIT License](LICENSE).

## Disclaimer

This tool is for educational purposes only. Please respect YouTube's Terms of Service and only download content you have permission to download. The authors are not responsible for any misuse of this software.

## Acknowledgments

- [yt-dlp](https://github.com/yt-dlp/yt-dlp) - The amazing YouTube downloader library
- Python community for excellent documentation and support
