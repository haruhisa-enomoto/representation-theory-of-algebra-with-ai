"""Assemble the computational supplement from the maintained verifier and certificate."""
from hashlib import sha256
import json
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[2]
certificate = json.loads((ROOT / 'data/brick-conjectures/faithful-inaccessible-brick.certificate.json').read_text())
# Research-agent provenance remains in the original record, outside the public supplement.
certificate.pop('provenance', None)
files = {
    'README.md': (ROOT / 'paper/biserial-brick-accessibility/COMPUTATION.md').read_bytes(),
    'verify.py': (ROOT / 'experiments/brick-conjectures/verify_faithful_inaccessible_brick.py').read_bytes(),
    'lib/ar_knitting_qpa.py': (ROOT / 'lib/ar_knitting_qpa.py').read_bytes(),
    'certificate.json': (json.dumps(certificate, indent=2) + '\n').encode(),
    'requirements.txt': b'qpa-rust==0.2.1\n',
}
files['SHA256SUMS'] = ''.join(f'{sha256(data).hexdigest()}  {name}\n' for name, data in sorted(files.items())).encode()
output = ROOT / 'data/brick-conjectures/biserial-brick-accessibility-supplement.zip'
with ZipFile(output, 'w', ZIP_DEFLATED) as archive:
    for name, data in sorted(files.items()):
        archive.writestr(name, data)
print(output)
print(sha256(output.read_bytes()).hexdigest())
