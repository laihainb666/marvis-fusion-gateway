#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
电脑端「账号一键同步」局域网服务：
手机融合网关 App 点「从电脑同步最新账号」时，通过手机 HTTP 访问电脑局域网 IP 拉取最新凭据 JSON。
特点：
- 只读本机磁盘静态凭据文件（每次请求实时重读最新文件，不缓存旧 token），绝不向任何上游发请求！
- 支持指定导出包或实时采集；带 token 校验，防止局域网内陌生人拉取。
- 纯 Python 标准库零依赖。
"""
import argparse
import json
import socket
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs

sys.path.insert(0, __file__.rsplit('/', 1)[0].rsplit('\\', 1)[0] if '\\' in __file__ else __file__)
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from accounts_common import collect_all, masked_summary


def lan_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(('10.255.255.255', 1))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return '127.0.0.1'


def make_handler(sync_token):
    class H(BaseHTTPRequestHandler):
        def log_message(self, fmt, *args):
            sys.stdout.write('  [手机同步请求] ' + (fmt % args) + '\n')
            sys.stdout.flush()

        def do_GET(self):
            u = urlparse(self.path)
            q = parse_qs(u.query or '')
            tok = (q.get('token') or [''])[0] or self.headers.get('x-sync-token', '')
            if u.path in ('/', '/ping'):
                body = json.dumps({'ok': True, 'service': 'marvis-pc-account-sync'}).encode('utf-8')
                self.send_response(200)
                self.send_header('Content-Type', 'application/json; charset=utf-8')
                self.send_header('Content-Length', str(len(body)))
                self.end_headers()
                self.wfile.write(body)
                return
            if u.path not in ('/export', '/accounts'):
                self.send_response(404); self.end_headers(); return
            if tok != sync_token:
                body = json.dumps({'ok': False, 'error': '同步 Token 不正确'}).encode('utf-8')
                self.send_response(401)
                self.send_header('Content-Type', 'application/json; charset=utf-8')
                self.send_header('Content-Length', str(len(body)))
                self.end_headers()
                self.wfile.write(body)
                print('!! 有请求 token 不匹配，已拒绝')
                sys.stdout.flush()
                return
            bundle = collect_all()
            body = json.dumps(bundle, ensure_ascii=False).encode('utf-8')
            self.send_response(200)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            print('已实时读取电脑磁盘最新账号并发送：马维斯 %d / IMA %d / ZCode %d / WorkBuddy %d / 渠道Key %d' % (
                len(bundle['marvis']), len(bundle['ima']), len(bundle['zcode']), len(bundle['wbp']), len(bundle['ugKeyOverrides'])))
            sys.stdout.flush()
    return H


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--port', type=int, default=18940)
    ap.add_argument('--token', default='mv-sync-2026')
    args = ap.parse_args()
    ip = lan_ip()
    srv = ThreadingHTTPServer(('0.0.0.0', args.port), make_handler(args.token))
    print('=' * 62)
    print('电脑账号同步服务已启动（只读本地磁盘文件，不发任何上游请求）')
    print(f'手机与电脑连同一个 Wi-Fi，在 App「账号中心」里填：')
    print(f'  电脑地址 : {ip}')
    print(f'  端口     : {args.port}')
    print(f'  同步口令 : {args.token}')
    print('本窗口保持开着即可随时同步；关闭窗口即停止同步服务。')
    print('=' * 62)
    print('当前电脑磁盘账号概览：')
    print(json.dumps(masked_summary(collect_all()), ensure_ascii=False, indent=2))
    sys.stdout.flush()
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == '__main__':
    main()
