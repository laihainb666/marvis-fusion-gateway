@echo off
chcp 65001 >nul
title 电脑账号同步服务 (端口 18940)
cd /d "%~dp0"
echo 启动电脑账号同步服务... 手机在「免扫码：从电脑拉号」里填本机局域网 IP 和口令 mv-sync-2026
python pc_sync_server.py --port 18940 --token mv-sync-2026
pause
