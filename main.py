import os
import subprocess
from tkinter import Tk, Label, Button, filedialog

def extract_metadata(video_file):
    command = f"ffprobe -v error -show_streams -show_format -print_format json {video_file}"
    output = subprocess.check_output(command, shell=True)
    return output.decode("utf-8")

def save_metadata(metadata, filename):
    with open(filename, "w") as f:
        f.write(metadata)

def select_video_file():
    root = Tk()
    root.withdraw()
    video_file = filedialog.askopenfilename(title="Select Video File", filetypes=[("Video Files", ".mp4 .mkv .avi")])
    return video_file

def main():
    video_file = select_video_file()
    if video_file:
        metadata = extract_metadata(video_file)
        filename = os.path.splitext(video_file)[0] + ".json"
        save_metadata(metadata, filename)
        print(f"Metadata saved to {filename}")

def get_video_duration(video_file):
    command = f"ffprobe -v error -show_streams -print_format json {video_file}"
    output = subprocess.check_output(command, shell=True)
    import json
    output = json.loads(output.decode("utf-8"))
    for stream in output["streams"]:
        if stream["codec_type"] == "video":
            duration = float(stream["duration"])
            return duration

def get_video_resolution(video_file):
    command = f"ffprobe -v error -show_streams -print_format json {video_file}"
    output = subprocess.check_output(command, shell=True)
    import json
    output = json.loads(output.decode("utf-8"))
    for stream in output["streams"]:
        if stream["codec_type"] == "video":
            width = int(stream["width"])
            height = int(stream["height"])
            return width, height

def get_video_frame_rate(video_file):
    command = f"ffprobe -v error -show_streams -print_format json {video_file}"
    output = subprocess.check_output(command, shell=True)
    import json
    output = json.loads(output.decode("utf-8"))
    for stream in output["streams"]:
        if stream["codec_type"] == "video":
            frame_rate = float(stream["r_frame_rate"])
            return frame_rate

if __name__ == "__main__":
    main()