/* SPDX-License-Identifier: BSD-2-Clause-Patent */
#ifndef SHENG_WIFI_FIRMWARE_H
#define SHENG_WIFI_FIRMWARE_H
#include <stddef.h>
#include <stdint.h>
#include <sys/types.h>
/* build-wifi-userspace.py reads this same prefix when staging the addon. */
#define SHENG_WIFI_FIRMWARE_PREFIX "firmware/ath12k/WCN7850/hw2.0"
#define SHENG_WIFI_FIRMWARE_ROOT "/private/var/ngpu/" SHENG_WIFI_FIRMWARE_PREFIX
#ifdef __cplusplus
extern "C" {
#endif
int sheng_wifi_firmware_read(const char *name, uint8_t **data, size_t *size);

/* Read-only BSD raw character device reader used by NativeUfs usb-root=1
 * to read SHNGROOT v2 volumes from an external USB-C SSD via IOMediaBSDClient
 * (cdevsw[major].d_open / d_read / d_close) before devfs/rootfs is mounted. */
int muyu_usb_cdev_open(dev_t dev);
int muyu_usb_cdev_read(dev_t dev, uint64_t byteOffset, uint32_t bytes, void *dst);
void muyu_usb_cdev_close(dev_t dev);
#ifdef __cplusplus
}
#endif
#endif
