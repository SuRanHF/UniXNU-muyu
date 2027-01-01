# UniXNU-muyu — Xiaomi Pad 7 Pro (`muyu`) Bare-Metal iPadOS 27 / macOS Port

**UniXNU device port repository for Xiaomi Pad 7 Pro (`muyu`, model `24091RPADC`, Qualcomm SM8635 Snapdragon 8s Gen 3 / `cliffs`, Adreno 735, 12 GiB LPDDR5X) running iPadOS 27.0.1 (`24A446`) & macOS 27.3 natively via UEFI.**

> 完整开发记录与实机日志分析：[小米平板 7 Pro 裸机 iPadOS 27 双系统进展](https://suran.beer/posts/pad7pro-ipados27-dualboot/) ｜ [UEFI 与 UniXNU 初始移植笔记](https://suran.beer/posts/pad7pro-baremetal-unixnu/)

---

## Active Branches

| Branch | Target | Status / Highlights |
| --- | --- | --- |
| **`ipados-27.0.1-gpu`** *(recommended)* | **iPadOS 27.0.1 (`24A446`, `arm64e`)** | NativeAdreno GPU (`sheng-gpu-metal=2`), A735 VSC GMEM 2D/3D, dual-channel GENI backlight IRQ, `v5perf` LTO & UBWC 0x1F frame pacing fixes |
| **`ipados-27.0.1`** | **iPadOS 27.0.1 (`24A446`)** | Base native UFS APFS `SystemOS` dual-boot branch & `ath12k` WCN7850 PCIe0 firmware loading |
| **`main`** | **macOS 27.3 (`26C5035r`) / Base** | Upstream sync, board definitions & Data volume sizing docs |

---

## Hardware-Verified Progress on `muyu` (SM8635 + Adreno 735)

| Subsystem | Status | Notes |
| --- | --- | --- |
| **Native UFS & APFS `SystemOS`** | Verified | Direct native UFS dual-boot partition (`muyu-root-partition=ipados`) |
| **Touch & Dual Backlight (`UKE TCH` / `UKE BL`)** | Verified | Touch controller + dual GENI backlight engines with IRQ handoff |
| **NativeAdreno GPU & Metal (`Adreno 735`)** | Active (`ipados-27.0.1-gpu`) | Dedicated `0xeb800000 + 128 MiB` GPU pool, shader cache & Metal VFX fixes |
| **WCN7850 Wi-Fi (`PCIe0`)** | Firmware loaded | WLAN SMMU mapping + `ath12k/WCN7850/hw2.0/amss.bin` (`WLAN.HMT.1.1.c7`) |
| **Userspace Boot Chain** | Reached | `launchd.development` → `WirelessRadioManagerd` / `SpringBoard` |

---

## Related Projects & Legal Note

- Based on upstream community work from **UniXNU / macOS-ForUke** (`SM7675/SM8635 cliffs` family).
- This repository contains only open-source device configuration, patches, and build scripts — **no proprietary Apple IPSW / kernel binaries or Qualcomm closed-source blobs are distributed in releases.**
