# converts the vedio to mp3
import whisper
import os
import subprocess
import re

# os.listdir() is a function in Python that shows all files and folders inside a directory (folder).
files=os.listdir("lectures")


for file in files:
    print(file)

    # extract tutorial number
    match = re.search(r'\d+', file)
    if match:
        tutorial_no = match.group()
    else:
        tutorial_no = "unknown"

    # ✅ split using " | "
    if " | " in file:
        file_name = file.split(" | ")[0]
    else:
        file_name = file.replace(".mp4", "")  # fallback

    print(tutorial_no, file_name)
    subprocess.run(["ffmpeg","-i" , f"lectures/{file}" ,f"audios/{tutorial_no}_{file_name}.mp3"])


    