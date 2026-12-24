#!/bin/bash
# Run only inside the preview container. All input volumes remain read-only.
set -euo pipefail
cd /results
export PYTHONPATH=/addon OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cat /etc/os-release
python --version
node --version
ffmpeg -version | sed -n '1p'
python -c 'import json,doctor; print(json.dumps(doctor.resources()))'
python /addon/turbo.py selftest
python /addon/tests/preview_pair.py --root /kit --film /kit/templates/film_example/film.json --stock /stock --turbo /turbo --width 540 --frames 4 --work /results/probe --shm
export PLAYWRIGHT_BROWSERS_PATH=/turbo
python /addon/turbo.py resume --root /kit --film /kit/templates/film_example/film.json --width 540 --frames 4 --work /results/probe/B --shm
python - <<'PY'
from pathlib import Path
from integrity import digest,read
import gates
a=Path('probe/A/baseline')
b=next(Path('probe/B/runs').iterdir())
state=read(b/'manifest.json')
proof=dict(provenance=gates.provenance(a,b,state),bitstream=(digest(a/'video.mp4')==digest(b/'video.mp4')), captions=gates.check_captions(Path('/kit/templates/film_example'),state)['passed'])
print(proof)
assert all(proof.values())
PY
