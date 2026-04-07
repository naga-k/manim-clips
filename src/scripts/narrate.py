#!/usr/bin/env python3
"""Generate narration audio using ElevenLabs TTS."""

import argparse
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

AUDIO_DIR = Path(__file__).resolve().parents[1] / "audio"
AUDIO_DIR.mkdir(exist_ok=True)


def narrate(text: str, output_name: str = "narration", voice: str = "Rachel") -> Path:
    from elevenlabs import ElevenLabs

    client = ElevenLabs()

    audio_iter = client.text_to_speech.convert(
        text=text,
        voice_id=voice,
        model_id="eleven_multilingual_v2",
    )

    output_path = AUDIO_DIR / f"{output_name}.mp3"
    with open(output_path, "wb") as f:
        for chunk in audio_iter:
            f.write(chunk)

    print(f"Audio saved to: {output_path}")
    return output_path


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate narration audio")
    parser.add_argument("text", help="Text to narrate")
    parser.add_argument("--name", default="narration", help="Output filename (without extension)")
    parser.add_argument("--voice", default="Rachel", help="ElevenLabs voice name or ID")
    args = parser.parse_args()

    narrate(args.text, output_name=args.name, voice=args.voice)
