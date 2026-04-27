import subprocess
import json
import os
from pathlib import Path

def detect_silence(video_path: str, silence_threshold: float = -35, min_duration: float = 0.5) -> list[dict]:
    cmd = [
        "ffmpeg", "-i", video_path,
        "-af", f"silencedetect=noise={silence_threshold}dB:d={min_duration}",
        "-f", "null", "-"
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    output = result.stderr
    silences = []
    lines = output.split("\n")
    for i, line in enumerate(lines):
        if "silence_start" in line:
            start = float(line.split("silence_start: ")[1])
            end_line = lines[i + 1] if i + 1 < len(lines) else ""
            if "silence_end" in end_line:
                end = float(end_line.split("silence_end: ")[1].split(" ")[0])
                silences.append({"start": start, "end": end})
    return silences

def cut_silence(input_path: str, output_path: str, silences: list[dict]) -> dict:
    duration = get_duration(input_path)
    keeps = []
    current = 0.0
    for silence in sorted(silences, key=lambda x: x["start"]):
        if silence["start"] > current + 0.1:
            keeps.append({"start": current, "end": silence["start"]})
        current = silence["end"]
    if current < duration - 0.1:
        keeps.append({"start": current, "end": duration})

    if not keeps:
        keeps = [{"start": 0.0, "end": duration}]

    filter_parts = []
    for i, seg in enumerate(keeps):
        filter_parts.append(
            f"[0:v]trim=start={seg['start']}:end={seg['end']},setpts=PTS-STARTPTS[v{i}];"
            f"[0:a]atrim=start={seg['start']}:end={seg['end']},asetpts=PTS-STARTPTS[a{i}]"
        )
    concat_v = "".join(f"[v{i}]" for i in range(len(keeps)))
    concat_a = "".join(f"[a{i}]" for i in range(len(keeps)))
    filter_parts.append(f"{concat_v}concat=n={len(keeps)}:v=1:a=0[outv]")
    filter_parts.append(f"{concat_a}concat=n={len(keeps)}:v=0:a=1[outa]")
    filter_complex = ";".join(filter_parts)

    cmd = [
        "ffmpeg", "-i", input_path,
        "-filter_complex", filter_complex,
        "-map", "[outv]", "-map", "[outa]",
        "-y", output_path
    ]
    subprocess.run(cmd, check=True, capture_output=True)
    return {"segments_kept": keeps, "output_path": output_path}

def get_duration(video_path: str) -> float:
    cmd = [
        "ffprobe", "-v", "quiet",
        "-print_format", "json",
        "-show_format", video_path
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    data = json.loads(result.stdout)
    return float(data["format"]["duration"])

def get_fps(video_path: str) -> int:
    cmd = [
        "ffprobe", "-v", "quiet",
        "-print_format", "json",
        "-show_streams", video_path
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    data = json.loads(result.stdout)
    for stream in data["streams"]:
        if stream["codec_type"] == "video":
            fps_str = stream["r_frame_rate"]
            num, den = fps_str.split("/")
            return round(int(num) / int(den))
    return 30