set -e
cd /home/claude/fable/out
python3 - <<'PY'
import numpy as np, soundfile as sf
a, sr = sf.read('soundtrack.wav'); a = a/np.max(np.abs(a))
y = np.tanh(1.8*a)/np.tanh(1.8)*0.89      # soft limiter
sf.write('soundtrack_lim.wav', y, sr)
PY
printf "file '%s.mp4'\n" s1 s2 s3 s4 s5 s6 s7 > list.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -c copy video.mp4
ffmpeg -y -loglevel error -i video.mp4 -i soundtrack_lim.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest ep04_master.mp4
FILT='[0:v]split[a][b];[a]scale=-2:1920,crop=1080:1920,boxblur=28:2,eq=brightness=-0.18:saturation=0.8[bg];[b]scale=1240:-2,crop=1080:ih[fg];[bg][fg]overlay=0:(H-h)/2[v];[v][1:v]overlay=0:0,format=yuv420p'
ffmpeg -y -loglevel error -ss 0 -t 100.0 -i ep04_master.mp4 -i ov1.png -filter_complex "$FILT" -c:v libx264 -crf 20 -preset veryfast -r 24 -c:a aac -b:a 192k -af "afade=t=out:st=99.3:d=0.7" -movflags +faststart ant-grasshopper-part1.mp4
ffmpeg -y -loglevel error -ss 100.0 -i ep04_master.mp4 -i ov2.png -filter_complex "$FILT" -c:v libx264 -crf 20 -preset veryfast -r 24 -c:a aac -b:a 192k -movflags +faststart ant-grasshopper-part2.mp4
for f in ant-grasshopper-part1.mp4 ant-grasshopper-part2.mp4; do ffprobe -v error -show_entries format=duration:stream=width,height -of compact $f; done
