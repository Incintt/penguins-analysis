from pathlib import Path
from hashlib import sha256
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / 'data/raw/penguins.csv'
URL = 'https://raw.githubusercontent.com/mwaskom/seaborn-data/master/penguins.csv'


def snapshot():
    checksum = RAW.with_suffix('.sha256')
    if not RAW.exists():
        if not (ROOT / 'PLAN_REVIEW.md').read_text(encoding='utf8').strip().endswith('APPROVED'):
            raise ValueError('Review required')
        with urlopen(URL, timeout=30) as response:
            data = response.read()
        digest = sha256(data).hexdigest()
        if checksum.exists() and checksum.read_text().strip() != digest:
            raise ValueError('Upstream changed. Restore snapshot from Git.')
        RAW.parent.mkdir(parents=True, exist_ok=True)
        RAW.write_bytes(data)
        checksum.write_text(digest + '\n', encoding='ascii')
    if sha256(RAW.read_bytes()).hexdigest() != checksum.read_text().strip():
        raise ValueError('Snapshot mismatch')
    return RAW


if __name__ == '__main__':
    print(snapshot().stat().st_size)
