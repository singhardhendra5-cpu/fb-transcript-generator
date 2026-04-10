import os
import argparse
import whisper
import yt_dlp
import tempfile
import logging

# Set up logging
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

def download_audio(url, output_path):
    """
    Downloads the audio from a Facebook video URL using yt-dlp.
    """
    ydl_opts = {
        'format': 'bestaudio/best',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'outtmpl': output_path,
        'quiet': True,
        'no_warnings': True,
    }

    try:
        logging.info(f"Downloading audio from {url}...")
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        # yt-dlp might append the extension, so we check for the file
        actual_path = output_path + '.mp3' if not output_path.endswith('.mp3') else output_path
        if os.path.exists(actual_path):
            return actual_path
        return output_path
    except Exception as e:
        logging.error(f"Error downloading video: {e}")
        return None

def transcribe_audio(audio_path, model_name="base"):
    """
    Transcribes the audio file using OpenAI Whisper.
    """
    try:
        logging.info(f"Loading Whisper model '{model_name}'...")
        model = whisper.load_model(model_name)
        
        logging.info(f"Transcribing {audio_path}...")
        result = model.transcribe(audio_path)
        return result['text']
    except Exception as e:
        logging.error(f"Error transcribing audio: {e}")
        return None

def main():
    parser = argparse.ArgumentParser(description="Extract transcripts from Facebook videos.")
    parser.add_argument("--url", required=True, help="Facebook video URL")
    parser.add_argument("--model", default="base", help="Whisper model to use (tiny, base, small, medium, large)")
    parser.add_argument("--output", default="transcript.txt", help="Output file path for the transcript")
    
    args = parser.parse_args()

    # Create a temporary directory for the audio file
    with tempfile.TemporaryDirectory() as tmpdir:
        audio_filename = "temp_audio"
        audio_path = os.path.join(tmpdir, audio_filename)
        
        # Download audio
        downloaded_path = download_audio(args.url, audio_path)
        
        if downloaded_path and os.path.exists(downloaded_path):
            # Transcribe
            transcript = transcribe_audio(downloaded_path, args.model)
            
            if transcript:
                # Save output
                with open(args.output, "w", encoding="utf-8") as f:
                    f.write(transcript)
                logging.info(f"Transcription complete! Saved to {args.output}")
                print("\n--- Transcript ---\n")
                print(transcript)
                print("\n------------------\n")
            else:
                logging.error("Failed to generate transcript.")
        else:
            logging.error("Failed to download audio.")

if __name__ == "__main__":
    main()
