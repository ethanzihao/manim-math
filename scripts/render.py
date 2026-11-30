"""Render a Manim scene and add the repository's original piano score."""

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scene_file", type=Path)
    parser.add_argument("scene_class")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--quality", choices=("l", "m", "h"), default="m")
    parser.add_argument("--silent", action="store_true")
    parser.add_argument("--open", action="store_true", dest="open_video")
    args = parser.parse_args()
    scene_file = args.scene_file.resolve()
    output = (args.output or Path("dist") / f"{args.scene_class}.mp4").resolve()
    if not scene_file.is_file():
        parser.error(f"scene file not found: {scene_file}")
    if output.suffix.lower() != ".mp4":
        parser.error("--output must end in .mp4")
    for command in ("ffmpeg", "ffprobe"):
        if not shutil.which(command):
            parser.error(f"{command} is missing. Activate the Conda environment.")

    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="manim-", dir=output.parent) as scratch:
        work = Path(scratch)
        subprocess.run(
            [sys.executable, "-m", "manim", f"-q{args.quality}",
             "--media_dir", str(work / "media"), "-o", "scene",
             str(scene_file), args.scene_class],
            check=True,
        )
        rendered, = (work / "media" / "videos").glob("*/*/scene.mp4")
        finished = work / "finished.mp4"
        if args.silent:
            shutil.copyfile(rendered, finished)
        else:
            duration = subprocess.check_output(
                ["ffprobe", "-v", "error", "-show_entries", "format=duration",
                 "-of", "csv=p=0", str(rendered)], text=True,
            ).strip()
            score = work / "piano.wav"
            subprocess.run(
                [sys.executable, str(Path(__file__).with_name("piano.py")),
                 duration, str(score)],
                check=True,
            )
            subprocess.run(
                ["ffmpeg", "-v", "error", "-i", str(rendered), "-i", str(score),
                 "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac",
                 "-b:a", "160k", "-movflags", "+faststart", str(finished)],
                check=True,
            )
        metadata = json.loads(subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_entries", "stream=codec_type",
             "-of", "json", str(finished)], text=True,
        ))
        streams = {stream["codec_type"] for stream in metadata["streams"]}
        expected = {"video"} if args.silent else {"video", "audio"}
        if not expected.issubset(streams):
            raise RuntimeError(f"Expected {expected}, found {streams}")
        finished.replace(output)

    print(output, flush=True)
    if args.open_video:
        import os

        try:
            if sys.platform == "win32":
                os.startfile(str(output))
            else:
                player = "open" if sys.platform == "darwin" else "xdg-open"
                subprocess.run([player, str(output)], check=True)
        except (OSError, subprocess.CalledProcessError) as exc:
            print(f"Could not open the video: {exc}", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
