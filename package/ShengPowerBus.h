/* SPDX-License-Identifier: BSD-2-Clause-Patent */
/* PCIe ASPM L1 helpers shared by WifiProbe.cpp (muyu WCN7850 PCIe0). */
#ifndef SHENG_POWER_BUS_H
#define SHENG_POWER_BUS_H
#include <stdint.h>

#define SHENG_PCIE_LNKCAP_ASPM_L1 (1u << 11)
#define SHENG_PCIE_LNKCTL_ASPM_L1 (1u << 1)
#define SHENG_PCIE_LNKCTL_ASPM_MASK 3u

static inline int sheng_pcie_aspm_l1_supported(uint32_t rc_lnkcap, uint32_t ep_lnkcap) {
    return ((rc_lnkcap & SHENG_PCIE_LNKCAP_ASPM_L1) != 0u) &&
           ((ep_lnkcap & SHENG_PCIE_LNKCAP_ASPM_L1) != 0u);
}

static inline uint32_t sheng_pcie_aspm_l1_word(uint32_t lnkctl_word, int enable) {
    return (lnkctl_word & ~SHENG_PCIE_LNKCTL_ASPM_MASK) |
           (enable ? SHENG_PCIE_LNKCTL_ASPM_L1 : 0u);
}
#endif
