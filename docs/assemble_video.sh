#!/bin/bash
# Assemble final MP4: frames timed to narration + caption text overlay
set -e
F=/home/agentuser/long-tail-dd-agent/docs/frames
O=/home/agentuser/long-tail-dd-agent/docs
TMP=$O/vtmp; mkdir -p $TMP

# scale frames to 1280x800 with dark padding
for f in 01_home 02_pools 03_market 04_flags 05_pin 05_repo; do
  ffmpeg -y -v error -i $F/$f.png -vf "scale=1280:800:force_original_aspect_ratio=decrease,pad=1280:800:(ow-iw)/2:(oh-ih)/2:color=0x0b0e14" $TMP/$f.png
done

# scene durations = narration + 1s pad
mkscene () { # $1=frame $2=n $3=caption
  dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $O/audio/s$2.wav)
  total=$(python3 -c "print(round($dur+1.2,2))")
  esc=$(python3 - "$3" <<'EOF'
import sys; t=sys.argv[1]
print(t.replace(':','\\:').replace("'","\\\\'").replace('%','\\%'))
EOF
)
  ffmpeg -y -v error -loop 1 -i $TMP/$1.png -t $total \
    -vf "drawtext=text='$esc':fontcolor=white:fontsize=26:box=1:boxcolor=0x131824AA:boxborderw=14:x=(w-text_w)/2:y=h-90" \
    -r 30 -pix_fmt yuv420p $TMP/scene$2.mp4
  ffmpeg -y -v error -i $O/audio/s$2.wav -af "adelay=300|300,apad" -t $total $TMP/vo$2.wav
}
mkscene 01_home 1 "Grounded due diligence for any Solana token"
mkscene 02_pools 2 "Live Coingecko data: on-chain profile + top liquidity pools"
mkscene 03_market 3 "Market data and a 7-day price chart, every figure sourced"
mkscene 04_flags 4 "Data-driven risk flags, grounded in Coingecko data"
mkscene 05_pin 5 "Pin your DD on Solana - SPL Memo tx, verified on Solscan"
mkscene 05_repo 6 "Token DD Agent - built with Coingecko API for the Long Tail hackathon"

# concat video + audio
printf "file '%s/scene%s.mp4'\n" $TMP 1 > $TMP/list.txt
for n in 2 3 4 5 6; do printf "file '%s/scene%s.mp4'\n" $TMP $n >> $TMP/list.txt; done
ffmpeg -y -v error -f concat -safe 0 -i $TMP/list.txt -c copy $TMP/video.mp4
printf "file '%s/vo1.wav'\n" $TMP > $TMP/alist.txt
for n in 2 3 4 5 6; do printf "file '%s/vo%s.wav'\n" $TMP $n >> $TMP/alist.txt; done
ffmpeg -y -v error -f concat -safe 0 -i $TMP/alist.txt -c:a aac $TMP/all.m4a
ffmpeg -y -v error -i $TMP/video.mp4 -i $TMP/all.m4a -c:v copy -c:a aac -shortest $O/demo-video.mp4
ffprobe -v error -show_entries format=duration,size -of csv=p=0 $O/demo-video.mp4
