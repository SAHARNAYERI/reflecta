@echo off
title Reflecta Setup
powershell.exe -NoLogo -NoProfile -ExecutionPolicy Bypass -File "%~dp0Install-Reflecta.ps1"
if errorlevel 1 pause
