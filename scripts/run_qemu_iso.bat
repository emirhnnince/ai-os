@echo off
title AI OS Live ISO — QEMU Sanal Makine
set QEMU_EXE=qemu-system-x86_64.exe
if exist "C:\Program Files\qemu\qemu-system-x86_64.exe" set QEMU_EXE="C:\Program Files\qemu\qemu-system-x86_64.exe"

set ISO_PATH=%~dp0..\build_artifacts\aios-live-iso\aios-live-v0.1-amd64.iso
if not exist "%ISO_PATH%" (
    echo [HATA] ISO dosyasi bulunamadi: %ISO_PATH%
    pause
    exit /b 1
)

echo [*] AI OS Live ISO QEMU ile baslatiliyor (4 GB RAM)...
%QEMU_EXE% -m 4096 -smp 2 -accel whpx -accel tcg -cdrom "%ISO_PATH%" -boot d -vga std -display sdl -netdev user,id=net0 -device e1000,netdev=net0
pause
