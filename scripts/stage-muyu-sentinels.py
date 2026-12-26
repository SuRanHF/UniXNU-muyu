#!/usr/bin/env python3
"""Generate deterministic non-proprietary sentinel blobs of exact muyu firmware sizes.

Used in public CI (MUYU_SENTINEL_FW=1) so no proprietary vendor firmware ever enters
Git or GitHub runners. After downloading kernel.macho, the local Windows injector
replaces each exact sentinel byte range with the owner's locally dumped muyu firmware.
"""
import argparse
import hashlib
import json
from pathlib import Path

SLOTS = [
    ("gpu_gmu", ".cache/firmware/uke-gpu/gen71100_gmu.bin", 80680, b"MUYU_SENTINEL_GMU_FW_V1_00000000"),
    ("gpu_sqe", ".cache/firmware/uke-gpu/gen71100_sqe.fw", 67348, b"MUYU_SENTINEL_SQE_FW_V1_00000000"),
    ("gpu_zap", ".cache/firmware/uke-gpu/gen71100_zap.mbn", 12088, b"MUYU_SENTINEL_ZAP_FW_V1_00000000"),
    ("touch_csot_zlib", ".cache/firmware/novatek/novatek_nt36532_o81_fw_csot.zlib.sentinel", 82930, b"MUYU_SENTINEL_TOUCH_ZLIB_V1_0000"),
    ("video_vpu30", ".cache/firmware/uke-video-4.0.4/vpu30_2v.mbn", 2331336, b"MUYU_SENTINEL_VPU30_FW_V1_000000"),
]


def make_blob(size: int, tag: bytes) -> bytes:
    assert len(tag) == 32, f"tag must be 32 bytes: {tag!r}"
    out = bytearray(tag)
    counter = 0
    while len(out) < size:
        block = hashlib.sha256(tag + counter.to_bytes(4, "little")).digest()
        take = min(len(block), size - len(out))
        out.extend(block[:take])
        counter += 1
    return bytes(out)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, action="append", required=True,
                        help="Root directory (device repo and/or resolved tree) to populate")
    parser.add_argument("--manifest", type=Path, required=True)
    args = parser.parse_args()

    manifest = {"schema": "muyu-sentinel-fw/v1", "touch_raw_bytes": 245760, "slots": {}}
    for slot_id, rel, size, tag in SLOTS:
        blob = make_blob(size, tag)
        digest = hashlib.sha256(blob).hexdigest()
        manifest["slots"][slot_id] = {
            "relpath": rel,
            "bytes": size,
            "tag_ascii": tag.decode("ascii"),
            "sentinel_sha256": digest,
        }
        for root in args.root:
            dst = root / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_bytes(blob)
            print(f"staged sentinel {slot_id}: {dst} ({size} B, sha256={digest[:16]})")

    args.manifest.parent.mkdir(parents=True, exist_ok=True)
    args.manifest.write_text(json.dumps(manifest, indent=2) + "\n")


if __name__ == "__main__":
    main()
