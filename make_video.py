import imageio_ffmpeg
import subprocess
import shutil

src = "/root/.claude/uploads/d4479f19-d390-5432-9da9-9f119ccc057d/4524e4f8-2842.png"
out = "/home/user/open-tv/bocce_day.mp4"
ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()

# Ken Burns: slow zoom in from 1.0x to 1.15x over 10 seconds at 30fps
# zoompan filter: z='min(zoom+0.0005,1.15)', d=300 (300 frames = 10s at 30fps)
# x/y center the crop
cmd = [
    ffmpeg,
    "-loop", "1",
    "-i", src,
    "-vf", (
        "zoompan=z='min(zoom+0.0005,1.15)':d=300"
        ":x='iw/2-(iw/zoom/2)'"
        ":y='ih/2-(ih/zoom/2)'"
        ":s=1080x1350"
        ",format=yuv420p"
    ),
    "-c:v", "libx264",
    "-t", "10",
    "-r", "30",
    "-pix_fmt", "yuv420p",
    "-movflags", "+faststart",
    "-y",
    out,
]

result = subprocess.run(cmd, capture_output=True, text=True)
if result.returncode != 0:
    print("STDERR:", result.stderr[-3000:])
else:
    print("Done:", out)
