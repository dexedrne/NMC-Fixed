"""Build NMC Fixed's local assets from KH2 game data."""
import argparse
from functools import lru_cache
import hashlib
import io
import json
import lzma
from pathlib import Path
import struct
import tempfile
import zlib

from kh2_package import read_exact, read_index, read_original

ROOT = Path(__file__).resolve().parents[1]
MARKER = '# NMC Fixed local assets\n'


def digest(data):
    return hashlib.sha256(data).hexdigest()


class Game:
    def __init__(self, root):
        if not root.is_dir():
            raise ValueError(f'game directory does not exist: {root}')
        self.loose = [root, root / 'original', root / 'kh2', root / 'kh2/original']
        self.loose.extend(sorted(root.glob('kh2_*/original')))
        self.root = root

    @lru_cache(maxsize=1)
    def packages(self):
        result = {}
        for hed in sorted(self.root.rglob('kh2_*.hed')):
            with hed.open('rb') as stream:
                for key, record in read_index(stream).items():
                    result.setdefault(key, []).append((hed, record))
        return result

    def read(self, name, pin):
        for directory in self.loose:
            path = directory / name
            if path.is_file():
                data = path.read_bytes()
                if digest(data) == pin:
                    return data
        key = hashlib.md5(name.encode()).digest()
        for hed, record in self.packages().get(key, []):
            data = read_original(hed, record)
            if digest(data) == pin:
                return data
        raise ValueError(f'missing or unsupported KH2 asset: {name}')


def apply_delta(base, patch):
    stream = io.BytesIO(lzma.decompress(patch.read_bytes()))
    if read_exact(stream, 4) != bytes.fromhex('72730236'):
        raise ValueError(f'invalid delta: {patch.name}')

    def integer(width):
        return int.from_bytes(read_exact(stream, width), 'big')

    output = bytearray()
    while True:
        op = integer(1)
        if op == 0:
            if stream.read(1):
                raise ValueError('trailing delta data')
            return bytes(output)
        if op <= 68:
            size = op if op <= 64 else integer(1 << (op - 65))
            output.extend(read_exact(stream, size))
        elif op <= 84:
            offset_width, size_width = divmod(op - 69, 4)
            offset = integer(1 << offset_width)
            size = integer(1 << size_width)
            if offset + size > len(base):
                raise ValueError('delta references missing source bytes')
            output.extend(base[offset:offset + size])
        else:
            raise ValueError(f'unknown delta instruction {op}')


def build(game_dir):
    game = Game(game_dir)
    patches = ROOT / 'patches'
    recipes = json.loads((patches / 'recipes.json').read_text(encoding='utf-8'))
    manifest = ROOT / 'mod.yml'
    previous = manifest.read_text(encoding='utf-8')
    entries = []
    with tempfile.TemporaryDirectory(dir=ROOT) as temp:
        stage = Path(temp)
        for name, recipe in recipes.items():
            if 'text' in recipe:
                data = recipe['text'].encode()
            else:
                pin = recipe.get('base', recipe['sha256'])
                source = recipe['path']
                if recipe['source'] == 'mod':
                    data = (ROOT / source).read_bytes()
                    if digest(data) != pin:
                        raise ValueError(f'mod source differs: {source}')
                else:
                    data = game.read(source, pin)
                if 'patch' in recipe:
                    data = apply_delta(data, patches / recipe['patch'])
            if digest(data) != recipe['sha256']:
                raise ValueError(f'output differs: {name}')
            output = stage / 'generated' / name
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_bytes(data)
            entries.append(f'- name: {name}\n  method: copy\n  source:\n  - name: generated/{name}\n')
        block = MARKER + ''.join(entries)
        if MARKER in previous and block not in previous:
            raise ValueError('generated mod.yml entries were edited; restore mod.yml and rerun')
        for name in recipes:
            dest = ROOT / 'generated' / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            (stage / 'generated' / name).replace(dest)
        if block not in previous:
            updated = stage / 'mod.yml'
            updated.write_bytes((previous.rstrip() + '\n' + block).encode())
            updated.replace(manifest)
    print(f'{len(recipes)} local assets verified and installed.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('game', type=Path, help='KH2 install or OpenKH extraction directory')
    try:
        build(parser.parse_args().game)
    except (ValueError, OSError, lzma.LZMAError, struct.error, zlib.error) as exc:
        parser.exit(1, f'Build failed: {exc}\n')
