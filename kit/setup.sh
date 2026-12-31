#!/bin/sh
# Run once in a new workspace, from the folder that holds kit/
pip install --break-system-packages -q kokoro-onnx soundfile sherpa-onnx scipy numpy pillow playwright 2>&1 | grep -i error
D=kit/models; mkdir -p $D; B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -s $D/kokoro.onnx ] || curl -sfL -o $D/kokoro.onnx $B/kokoro-v1.0.fp16.onnx
[ -s $D/voices.bin ] || curl -sfL -o $D/voices.bin $B/voices-v1.0.bin
[ -d $D/whisper ] || { mkdir -p $D/whisper; curl -sfL https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.en.tar.bz2 | tar xj -C $D/whisper --strip-components=1; }
ls -la $D; which ffmpeg google-chrome
