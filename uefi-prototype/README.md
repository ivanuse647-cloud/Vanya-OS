# VANYA OS

Минимальный реально загружаемый UEFI-прототип на Rust.

## Сборка

На macOS с Apple Silicon:

```sh
rustup default stable
./build.sh aarch64
```

На Intel Mac или для Intel-виртуальной машины:

```sh
./build.sh x86_64
```

## Запуск в UTM

1. Собери файлы и образ загрузочного диска:

   ```sh
   ./build.sh aarch64
   ./create_disk.sh
   ```

   На macOS скрипт требует утилиты `sfdisk`, `mkfs.vfat` и `mtools`. Установить их можно через пакетный менеджер вашей системы или собрать образ на Linux.

2. В UTM создай новую виртуальную машину: **Virtualize → Other**.
3. В настройках включи **UEFI Boot**.
4. Для Apple Silicon выбери архитектуру **ARM64**.
5. Добавь загрузочный диск: `New Drive → Import` → выбери `dist/vanya-os-uefi.img`.
6. Установи интерфейс диска **VirtIO** или **IDE** и запусти машину.

Важно: UEFI должен видеть файл `EFI/BOOT/BOOTAA64.EFI` для ARM64 или `EFI/BOOT/BOOTX64.EFI` для x86-64.
