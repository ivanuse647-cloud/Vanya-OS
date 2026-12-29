#!/bin/sh
set -eu

mkdir -p dist
truncate -s 64M dist/esp.img
mkfs.vfat -n VANYA_OS dist/esp.img >/dev/null
mcopy -i dist/esp.img -s build/EFI ::

truncate -s 68M dist/vanya-os-uefi.img
wipefs --all --force dist/vanya-os-uefi.img >/dev/null 2>&1 || true
printf 'label: gpt\nstart=2048, size=131072, type=C12A7328-F81F-11D2-BA4B-00A0C93EC93B, name="EFI System Partition"\n' | sfdisk dist/vanya-os-uefi.img >/dev/null
dd if=dist/esp.img of=dist/vanya-os-uefi.img bs=512 seek=2048 conv=notrunc status=none
rm -f dist/esp.img

echo "Created dist/vanya-os-uefi.img"
