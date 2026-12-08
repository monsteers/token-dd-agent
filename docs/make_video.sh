#!/bin/bash
# Assemble the Token DD Agent demo video: frames + captions + TTS narration
set -e
F=/home/agentuser/long-tail-dd-agent/docs/frames
O=/home/agentuser/long-tail-dd-agent/docs
W=1280; H=800

narrate () { # $1=text $2=outfile
  espeak-ng -v en-us -s 150 -p 40 "$1" -w "$2"
}

# Scene texts
t1="Token D D Agent. Due diligence on any Solana token. Every number is grounded in Coin Gecko API data."
t2="Paste a ticker or a mint address. The agent resolves it to the Solana mint and pulls the top liquidity pools with reserves and volume."
t3="Market data: price, market cap, changes, volume to market cap ratio, and a seven day chart."
t4="And it judges the data: thin liquidity, low turnover, missing website, no pools. Every figure links to its source."
t5="Solana native: connect your Phantom wallet and pin any D D summary on chain with an S P L Memo transaction. Verified on Solscan."
t6="Built with Coin Gecko API for the Long Tail hackathon. Token D D Agent: grounded due diligence for the long tail of Solana."

mkdir -p $O/audio
narrate "$t1" $O/audio/s1.wav & narrate "$t2" $O/audio/s2.wav & narrate "$t3" $O/audio/s3.wav & narrate "$t4" $O/audio/s4.wav & narrate "$t5" $O/audio/s5.wav & narrate "$t6" $O/audio/s6.wav & wait
for f in $O/audio/s*.wav; do echo "$f $(ffprobe -v error -show_entries format=duration -of csv=p=0 $f)"; done
