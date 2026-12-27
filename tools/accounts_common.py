#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
纯本地磁盘读取的账号采集器（绝不发起任何网络请求、绝不扫描进程内存、绝不触发上游登录/刷新）。
被 export_accounts.py（打包内置种子）和 pc_sync_server.py（电脑端实时同步）共用。
"""
import base64
import json
import os
import time

HOME = os.path.expanduser('~')
PATHS = {
    'xdpool_marvis': os.path.join(HOME, '.dsh', '.xdpool', 'marvis-accounts.json'),
    'xdpool_accounts': os.path.join(HOME, '.dsh', '.xdpool', 'accounts.json'),
    'termux_marvis': r'<local-path>',
    'ima_pc1': r'<local-path>',
    'ima_pc2': r'<local-path>',
    'z2a_accounts': r'<local-path>',
    'zcode_config': os.path.join(HOME, '.zcode', 'v2', 'config.json'),
    'ug_providers': r'<local-path>',
}


def read_json(p, default=None):
    try:
        if p and os.path.isfile(p) and os.path.getsize(p) < 20_000_000:
            with open(p, encoding='utf-8') as f:
                return json.load(f)
    except Exception:
        pass
    return default


def cookie_field(cookie, key):
    for part in str(cookie or '').split(';'):
        part = part.strip()
        if part.startswith(key + '='):
            return part[len(key) + 1:]
    return ''


def jwt_user_id(jwt):
    try:
        pl = jwt.split('.')[1]
        pl += '=' * (-len(pl) % 4)
        obj = json.loads(base64.urlsafe_b64decode(pl).decode('utf-8', 'ignore'))
        uid = obj.get('user_id') or obj.get('sub')
        return str(uid) if uid else ''
    except Exception:
        return ''


def collect_marvis():
    by_oid = {}
    sources = []
    raw1 = read_json(PATHS['xdpool_marvis'], [])
    lst1 = raw1 if isinstance(raw1, list) else (raw1.get('accounts', []) if isinstance(raw1, dict) else [])
    sources.append(('xdpool', lst1))
    raw2 = read_json(PATHS['termux_marvis'], {})
    lst2 = raw2.get('accounts', []) if isinstance(raw2, dict) else (raw2 if isinstance(raw2, list) else [])
    sources.append(('termux-node', lst2))

    for src, items in sources:
        for x in items or []:
            if not isinstance(x, dict):
                continue
            oid = str(x.get('openid') or x.get('openId') or '').strip()
            at = str(x.get('accessToken') or x.get('access_token') or '').strip()
            if not oid or not at:
                continue
            item = {
                'openid': oid,
                'accessToken': at,
                'refreshToken': str(x.get('refreshToken') or x.get('refresh_token') or ''),
                'loginType': str(x.get('loginType') or '1'),
                'guid': str(x.get('guid') or '') if len(str(x.get('guid') or '')) == 32 else '',
                'expiresAt': int(x.get('expiresAt') or 0),
                'nickname': str(x.get('nickname') or src),
                'source': src,
            }
            prev = by_oid.get(oid)
            if not prev or (item['expiresAt'] >= prev['expiresAt']):
                by_oid[oid] = item
    return list(by_oid.values())


def collect_ima():
    by_uid = {}
    for key in ('ima_pc1', 'ima_pc2'):
        d = read_json(PATHS[key], {})
        accs = d.get('accounts', []) if isinstance(d, dict) else []
        for a in accs or []:
            ck = str(a.get('cookie') or '').strip()
            if not ck or 'IMA-TOKEN=' not in ck:
                continue
            uid = cookie_field(ck, 'IMA-UID') or str(a.get('id') or '')
            rt = str(a.get('refresh_token') or cookie_field(ck, 'IMA-REFRESH-TOKEN') or '').strip()
            lr = str(a.get('last_refresh') or '')
            item = {'name': str(a.get('name') or 'IMA账号'), 'cookie': ck, 'refresh_token': rt, 'last_refresh': lr, 'imaUid': uid}
            prev = by_uid.get(uid)
            if not prev or lr >= prev.get('last_refresh', ''):
                by_uid[uid] = item
    return list(by_uid.values())


def collect_zcode():
    # 只收录 zcode.jwt 结构里有 user_id 的 JWT，并去重
    found = {}
    d1 = read_json(PATHS['z2a_accounts'], [])
    if isinstance(d1, list):
        for x in d1:
            j = str(x.get('jwt') or '').strip()
            uid = jwt_user_id(j)
            if j.startswith('eyJ') and uid:
                lbl = str(x.get('label') or '')[:40] or f'zcode-{uid[:6]}'
                found[uid] = {'label': lbl, 'jwt': j, 'uid': uid, 'source': 'z2a-termux'}
    cfg = read_json(PATHS['zcode_config'], {})
    prov = cfg.get('provider', {}) if isinstance(cfg, dict) else {}
    for pname, pv in prov.items():
        opts = (pv or {}).get('options') or {}
        ak = str(opts.get('apiKey') or '').strip()
        if ak.startswith('eyJ') and ak not in [v['jwt'] for v in found.values()]:
            uid = jwt_user_id(ak)
            if uid:
                tag = pname.replace('builtin:', '').replace(':', '-')
                found[uid] = {'label': f'继承-{tag}', 'jwt': ak, 'uid': uid, 'source': pname}
    return list(found.values())


def collect_wbp():
    d = read_json(PATHS['xdpool_accounts'], {})
    accs = d.get('accounts', []) if isinstance(d, dict) else []
    out = []
    for a in accs or []:
        c = a.get('credential') or {}
        at = str(c.get('accessToken') or '')
        if not at:
            continue
        domain = str(c.get('domain') or 'www.codebuddy.cn')
        out.append({
            'id': str(a.get('id') or (c.get('uid', '')[:12])),
            'label': str(a.get('label') or c.get('nickname') or domain),
            'nickname': str(c.get('nickname') or a.get('label') or ''),
            'uid': str(c.get('uid') or ''),
            'domain': domain,
            'enterpriseId': str(c.get('enterpriseId') or ''),
            'accessToken': at,
            'refreshToken': str(c.get('refreshToken') or ''),
            'expiresAtMs': int(c.get('expiresAtMs') or 0),
            'refreshExpiresAtMs': int(c.get('refreshExpiresAtMs') or 0),
        })
    return out


def collect_ug_extras():
    extras = []
    cfg = read_json(PATHS['zcode_config'], {})
    prov = cfg.get('provider', {}) if isinstance(cfg, dict) else {}
    bm_key = str(((prov.get('builtin:bigmodel-coding-plan') or {}).get('options') or {}).get('apiKey') or '').strip()
    if bm_key and not bm_key.startswith('eyJ'):
        extras.append({
            'provider': 'zai-bigmodel',
            'baseURL': 'https://open.bigmodel.cn/api/coding/paas/v4',
            'api': 'openai-completions',
            'key': bm_key,
            'hasKey': True,
            'disabled': False,
            'headers': {},
            'models': [{'id': 'GLM-5.3', 'name': 'GLM-5.3'}, {'id': 'GLM-5.3-Flash', 'name': 'GLM-5.3-Flash'}],
        })
    return extras


def collect_ug_key_overrides():
    """从电脑 unified-gateway providers.gen.json 提取最新 provider->key 映射（仅 API Key，用于手机一键同步最新 Key）"""
    arr = read_json(PATHS['ug_providers'], [])
    out = {}
    if isinstance(arr, list):
        for p in arr:
            if isinstance(p, dict) and p.get('provider') and p.get('key'):
                out[str(p['provider'])] = str(p['key'])
    return out


def collect_all():
    return {
        'version': 1,
        'exportedAt': int(time.time() * 1000),
        'marvis': collect_marvis(),
        'ima': collect_ima(),
        'zcode': collect_zcode(),
        'wbp': collect_wbp(),
        'ugExtraProviders': collect_ug_extras(),
        'ugKeyOverrides': collect_ug_key_overrides(),
    }


def masked_summary(b):
    return {
        'marvis': [{'openid': m['openid'][:4] + '…' + m['openid'][-4:], 'loginType': m['loginType'], 'hasRefreshToken': bool(m['refreshToken']), 'expiresAt': m['expiresAt']} for m in b['marvis']],
        'ima': [{'name': m['name'], 'imaUid': m['imaUid'], 'hasRefreshToken': bool(m['refresh_token'])} for m in b['ima']],
        'zcode': [{'label': z['label'], 'uid': z['uid'][:6] + '…'} for z in b['zcode']],
        'wbp': [{'label': w['label'], 'domain': w['domain'], 'hasRefreshToken': bool(w['refreshToken']), 'expiresAtMs': w['expiresAtMs'], 'refreshExpiresAtMs': w['refreshExpiresAtMs']} for w in b['wbp']],
        'ugExtraProviders': [p['provider'] for p in b['ugExtraProviders']],
        'ugKeyOverridesCount': len(b['ugKeyOverrides']),
    }
