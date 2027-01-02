#!/bin/sh
# Once per new workspace, only for Tamil, Telugu, Kannada and Hindi versions (about 12 GB, 3 to 5 minutes). Run from the folder that holds kit/
D=$PWD/kit/models/indic; E=${KIT_INDIC_ENV:-$PWD/kit/models/indic_env}; mkdir -p $D
[ -x $E/bin/python ] || { /usr/bin/python3.11 -m venv $E || python3 -m venv $E; $E/bin/pip install -q torch torchaudio torchcodec coqui-tts soundfile scipy 2>&1 | grep -i error; }
for l in ta te kn hi; do [ -d $D/$l ] || { curl -sfL --retry 4 -o $D/$l.zip https://github.com/AI4Bharat/Indic-TTS/releases/download/v1-checkpoints-release/$l.zip && mkdir -p $D/$l && python3 -m zipfile -e $D/$l.zip $D/$l && rm $D/$l.zip; }; done
[ -d $D/asr ] || { mkdir -p $D/asr; curl -sfL https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-omnilingual-asr-1600-languages-1B-ctc-int8-2025-11-12.tar.bz2 | tar xj -C $D/asr --strip-components=1; }
ls $D; $E/bin/python -c "import TTS,torch; print('voices ready')"
