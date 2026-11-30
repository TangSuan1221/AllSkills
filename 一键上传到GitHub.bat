@echo off
chcp 65001 >nul
echo ============================================================================
echo 正在将 C:\Users\糖蒜\Desktop\工作\AI相关 全量上传至:
echo https://github.com/TangSuan1221/AllSkills.git
echo ============================================================================
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0upload-to-github.ps1"
echo.
pause
