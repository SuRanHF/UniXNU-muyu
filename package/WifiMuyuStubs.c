/* SPDX-License-Identifier: BSD-2-Clause-Patent */
/* Strong compatibility definitions for legacy uke WCN6750 WPSS/AHB symbols
 * referenced by BluetoothProbe.cpp, UkeSleep.cpp, and LegacyDisplayProbe.cpp.
 * On Xiaomi Pad 7 Pro (muyu), Wi-Fi runs on WCN7850 over PCIe0 + MHI + ath12k. */
#include <stdint.h>

extern void sheng_wifi_wake(void);

volatile int32_t native_wifi_wpss_stats[16];

void uke_wifi_ahb_wake(void) {
    sheng_wifi_wake();
}

void uke_wifi_sleep_resume(void) {}

void uke_wifi_wpss_resume(void) {}

void uke_wpss_probe(void) {}
