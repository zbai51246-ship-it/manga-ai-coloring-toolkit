@echo off
setlocal
cd /d "%~dp0"
title Manga AI Color Studio - Installer

echo ==========================================
echo   Manga AI Color Studio v0.1.0 Installer
echo ==========================================
echo.

where py >nul 2>nul
if errorlevel 1 (
  echo [ERROR] Python Launcher was not found.
  echo Please install Python 3.11 64-bit from https://www.python.org/downloads/windows/
  echo During setup, enable "Add python.exe to PATH".
  pause
  exit /b 1
)

py -3.11 --version >nul 2>nul
if errorlevel 1 (
  echo [ERROR] Python 3.11 was not found.
  echo Please install Python 3.11 64-bit, then run this installer again.
  pause
  exit /b 1
)

if not exist ".venv\Scripts\python.exe" (
  echo [1/4] Creating Python virtual environment...
  py -3.11 -m venv .venv
  if errorlevel 1 goto :failed
) else (
  echo [1/4] Existing virtual environment found.
)

echo.
echo [2/4] Updating pip...
.venv\Scripts\python.exe -m pip install --upgrade pip
if errorlevel 1 goto :failed

echo.
echo [3/4] Installing CUDA-enabled PyTorch (CUDA 12.8 wheel)...
echo This is the GPU runtime package; a separate CUDA Toolkit install is normally not required.
.venv\Scripts\python.exe -m pip install torch torchvision --index-url https://download.pytorch.org/whl/cu128
if errorlevel 1 goto :failed

echo.
echo [4/4] Installing AI model and desktop dependencies...
.venv\Scripts\python.exe -m pip install -r requirements.txt
if errorlevel 1 goto :failed

echo.
echo [SUCCESS] Installation finished.
echo Next: double-click run_windows.bat
echo The first AI colorization run downloads several GB of model weights.
pause
exit /b 0

:failed
echo.
echo [FAILED] Installation did not finish. Copy this window's error text and send it for troubleshooting.
pause
exit /b 1
