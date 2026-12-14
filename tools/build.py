#!/usr/bin/env python3
"""Build the self-contained installer. No credentials or runtime state are bundled."""
from pathlib import Path
import hashlib
root = Path(__file__).resolve().parents[1]
source = (root/'src/install.sh').read_text(encoding='utf-8')
runtime = (root/'src/runtime.sh').read_text(encoding='utf-8').rstrip('\n')
assert source.count('@@RUNTIME@@') == 1
result = source.replace('@@RUNTIME@@', runtime)
(root/'install.sh').write_text(result, encoding='utf-8')
(root/'SHA256SUMS').write_text(hashlib.sha256(result.encode('utf-8')).hexdigest()+'  install.sh\n', encoding='utf-8')
