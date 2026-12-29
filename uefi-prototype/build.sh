#!/bin/sh
set -eu

TARGET="${1:-aarch64}"
case "$TARGET" in
  arm64|aarch64)
    RUST_TARGET="aarch64-unknown-uefi"
    EFI_NAME="BOOTAA64.EFI"
    ;;
  amd64|x86_64)
    RUST_TARGET="x86_64-unknown-uefi"
    EFI_NAME="BOOTX64.EFI"
    ;;
  *)
    echo "Usage: ./build.sh [aarch64|x86_64]" >&2
    exit 2
    ;;
esac

rustup target add "$RUST_TARGET"
cargo build --release --target "$RUST_TARGET"

mkdir -p "build/EFI/BOOT"
cp "target/$RUST_TARGET/release/vanya-os.efi" "build/EFI/BOOT/$EFI_NAME"

echo "Built build/EFI/BOOT/$EFI_NAME"
