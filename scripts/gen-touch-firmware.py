#!/usr/bin/env python3
"""Emit build/native-touch/NvtFirmware.c from the touch firmware kept outside Git (.cache/firmware/novatek).

The generated source embeds vendor firmware bytes, so it lives only under build/ and is never committed. With no
firmware present it emits an empty object and the touch probe stops before the download stage.
"""
import argparse
import hashlib
import os
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# o81 CSOT (muyu) / o82 (uke) Novatek NT36532 firmware.
DEFAULT = ROOT / '.cache/firmware/novatek/novatek_nt36532_o82_fw_csot.bin'
SENTINEL_ZLIB = ROOT / '.cache/firmware/novatek/novatek_nt36532_o81_fw_csot.zlib.sentinel'
OUT = ROOT / 'build/native-touch'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('firmware', nargs='?', type=Path, default=DEFAULT)
    parser.add_argument('--compress', action='store_true', help='emit a zlib stream')
    args = parser.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    if os.environ.get('MUYU_SENTINEL_FW', '0') == '1' and args.compress and SENTINEL_ZLIB.is_file():
        image = SENTINEL_ZLIB.read_bytes()
        raw_size = int(os.environ.get('MUYU_TOUCH_RAW_SIZE', '245760'))
        lines = ['/* Generated sentinel slot for local vendor firmware injection. */', '#include <stdint.h>']
        lines.append(f'const uint32_t native_touch_firmware_size = {raw_size};')
        lines.append(f'const uint32_t native_touch_firmware_packed_size = {len(image)};')
        body = ','.join(str(b) for b in image)
        lines.append(f'const uint8_t native_touch_firmware[{len(image)}] = {{{body}}};')
        (OUT / 'NvtFirmware.c').write_text('\n'.join(lines) + '\n')
        print(f'touch firmware sentinel: raw={raw_size} packed={len(image)} '
              f'sha256 {hashlib.sha256(image).hexdigest()[:16]}')
        return
    path = args.firmware
    data = path.read_bytes() if path.is_file() else b''
    lines = ['/* Generated; contains vendor firmware, do not commit. */', '#include <stdint.h>']
    lines.append(f'const uint32_t native_touch_firmware_size = {len(data)};')
    image = zlib.compress(data, level=9) if args.compress and data else data
    if args.compress:
        lines.append(f'const uint32_t native_touch_firmware_packed_size = {len(image)};')
    body = ','.join(str(b) for b in image) if image else '0'
    lines.append(f'const uint8_t native_touch_firmware[{max(len(image), 1)}] = {{{body}}};')
    (OUT / 'NvtFirmware.c').write_text('\n'.join(lines) + '\n')
    print(f'touch firmware object: {len(data)} bytes ({len(image)} embedded) '
          f'sha256 {hashlib.sha256(data).hexdigest()[:16] if data else "-"}')


if __name__ == '__main__':
    main()
