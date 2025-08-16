import os
import shutil
import sys

# If run without drag & drop, fall back to manual edit
if len(sys.argv) >= 3:
    video_folder = sys.argv[1]
    subtitle_folder = sys.argv[2]
else:
    video_folder = r"PATH\TO\VIDEOS"
    subtitle_folder = r"PATH\TO\SUBTITLES"

# Get sorted lists of files
video_files = sorted([f for f in os.listdir(video_folder) if f.lower().endswith(('.mp4', '.mkv', '.avi'))])
subtitle_files = sorted([f for f in os.listdir(subtitle_folder) if f.lower().endswith(('.srt', '.ass', '.sub'))])

# Make sure counts match
if len(video_files) != len(subtitle_files):
    print("⚠️ Number of videos and subtitles does not match!")
    sys.exit()

for v, s in zip(video_files, subtitle_files):
    video_name, _ = os.path.splitext(v)
    sub_ext = os.path.splitext(s)[1]
    new_sub_name = video_name + sub_ext

    old_path = os.path.join(subtitle_folder, s)
    new_path = os.path.join(video_folder, new_sub_name)

    shutil.copy2(old_path, new_path)  # copy instead of move
    print(f"Copied & Renamed: {s} → {new_sub_name}")

print("✅ Done!")
