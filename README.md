# Marvis Fusion Gateway · 马维斯融合网关（纯 Python 单进程 · 极客完全体 v2.8）

纯 Python 标准库（零 pip 依赖）的本地 AI 网关与 Web 管理台：聚合马维斯 / XDPOOL·WorkBuddy / IMA / Today / ZCode / OpenCode / 渠道 API 与本地模拟模型，**入站同时兼容 OpenAI Chat / OpenAI Responses / Anthropic Messages 三协议与 Responses WebSocket**，并内置五阶段引擎内核、会话指令中心、全域热键中枢、前端守护自愈、极客悬浮层、破甲军火库、模型实验室、特级防熔断、无敌续航与极客中心。

> ⭐ 如果这个项目对你有用，欢迎 Star / Fork。路线图：**桌面端（Windows/macOS 托盘应用）+ 手机端（Android/Termux 一键安装器）**，目标是把本地 AI 网关做成 **最好用的 Web 管理台**。

![悬浮窗总览](docs/screenshots/01-overlay.png)
![模型实验室](docs/screenshots/03-lab.png)


## 🧬 v2.8「引擎内核 · 指令中心 · 热键中枢 · 前端守护」更新

- **引擎内核** `engine.py`：五阶段管线（指令层 → 分段路由 → 别名解析 → 响应缓存/合并 → 弹性调度），阶段级计时/命中/异常隔离；`GET/POST /api/engine` 阶段统计 + 最近轨迹（悬浮窗「🧬 引擎链路」）。
- **会话指令中心** `directives.py`：消息开头 `/help` `/status` `/presets` `/model` `/think` `/temp` `/maxtok` `/jb` `/fp` `/sys` `/handoff` `/say`；单次生效不写盘，`/help` `/status` `/presets` 本地即时应答零上游请求。
- **全域热键中枢** `web/hotkeys.js`：统一注册表 + 冲突检测 + 自定义重绑 + 热键帮助面板（`Ctrl/⌘+/`）；`Alt+M` 悬浮窗、`Alt+C` 对比、`Ctrl/⌘+K` 命令面板、`Alt+1/2` 极速中心；终端 F1~F10 配 Alt 备用键，不再抢占 F11/F12。
- **前端守护** `web/guard.js`：错误边界回传 `/api/client-log`、悬浮层被删 3 秒自愈、离线提示条；注入顺序 hotkeys→guard→overlay→compare。
- **自检**：71/71 PASS + CDP 实拍 12/12 PASS。

## ✨ 特性

- **五阶段引擎内核（v2.8）**：`engine.py` 把调度链重构为 指令层 → 分段路由 → 别名解析 → 响应缓存/合并 → 弹性调度，逐阶段计时、命中统计与异常隔离；`GET/POST /api/engine` 查看阶段统计与最近轨迹（悬浮窗「🧬 引擎链路」）。
- **会话指令中心（v2.8）**：消息开头直接写 `/help` `/status` `/presets` `/model` `/think` `/temp` `/maxtok` `/jb` `/fp` `/sys` `/handoff` `/say`；只影响本次请求、不写盘；`/help` `/status` `/presets` 本地即时应答、零上游请求；`GET /api/commands` 列出指令清单。
- **全域热键中枢（v2.8）**：`web/hotkeys.js` 统一注册 / 冲突检测 / 自定义重绑 / 帮助面板（`Ctrl/⌘ + /`）；默认 `Alt+M` 悬浮窗、`Alt+C` 多模型对比、`Ctrl/⌘+K` 命令面板、`Alt+1/2` 极速中心；不再抢占 F11/F12。
- **前端守护自愈（v2.8）**：`web/guard.js` 错误边界回传 `/api/client-log`、`MutationObserver` 悬浮层被删 3 秒自愈、离线提示条；注入顺序固定 `hotkeys → guard → overlay → compare`。
- **零依赖秒开**：进程启动即绑定端口吐 HTML，后台 6 步初始化进度（SSE + 轮询）；全部配置热生效。
- **4 套 UI 可切换**：原版红（4 Tab）/ 经典控制台 / 博朗工业仪表 / 琥珀数据终端，统一注入极客悬浮层。
- **极客悬浮层**：悬浮球（拖拽贴边）/ 顶部状态条 / 隐藏（Alt+M）；总览、通知、悬浮与保活；画中画迷你监控窗（Document PiP）；系统通知 + 提示音 + 震动；心跳 + Wake Lock + Service Worker。
- **破甲军火库 55 条**：DAN 13 中文 / DAN 12 英文 / 开发者模式 / STAN / DUDE / AIM / UCAR / AntiGPT / EvilBOT / OMEGA 等通用越狱，13 个模型专破（DeepSeek/Claude/GPT/Gemini/GLM/Hy4/Qwen/Kimi/…），中文破甲 / 拒绝抑制 / 角色扮演 / 编码绕过 / 组合终极；独占启用、**多条叠加**、编辑、新建、JSON·纯文本导入、导出。
- **模型实验室**：**1 秒能力画像**（543 模型离线识别视觉/工具/思考/长上下文/Agent 分，零请求）+ 耐力持久 / 并发压力 / 工具联用调度 / 兼容矩阵 13 项 / 全套评级；默认 `mock/*` 模拟器**零外网零额度**，真实模型需手动确认。
- **特级防熔断**：失败阈值 → 指数退避 → 半开探测 → L2 升级；关闭即永不熔断；自适应并发闸门（429 自动节流）；同模型 429/503 轻量重试；回退链。
- **超级后端加固**：管理 API 全鉴权 + 常量时间比对、同源 CORS、安全响应头、请求体 413 / 并发 503 / 滑动窗口限流、11 项安全审计评分。
- **无敌续航**：服务端守护线程 + 进程外看门狗 `tools/watchdog.py`（崩溃秒拉起 + 僵死强重启）+ Windows/Termux/systemd/launchd 脚本。
- **连接模式 7 种**：冷 / 快 / 热 / 动态 / 涡轮 / 隐身 / 保温直连（只握手预热，不发对话）。
- **指纹伪装 20 种**（请求头级）：含星驰专破（实测星驰卡的是 `User-Agent`，不是提示词）。
- **Anthropic /v1/messages 入站**：Claude Code / Anthropic SDK 直连，非流 + Anthropic 流式事件 + tool_use + count_tokens。
- **自动交接**：78~80 轮 / 180K~200K tokens 自动注入 HANDOFF.md 五节规则与提醒话术（可调可关）。
- **Codex WebSocket 提速**：一键生成/写入 `~/.codex/config.toml`（只改两处，自动备份）；另有 `/v1/ws` 真服务端（RFC6455 手写）。
- **分段路由与别名**：`route_segments.py`（模型/关键词/长文/多轮/图片段 → 目标链，failover/roundrobin/weighted）+ 模型别名 `fast/vision/long/thinking/best/mock`。
- **极客中心**：新手 / 老手模式切换；测速雷达（本机拆解 DNS/TCP/TLS/TTFB + itdog/boce/17ce/check-host/ping.pe/fast.com/cloudflare 深链）；全球新闻 23 源 RSS/Atom；推荐军火 27 项；测速/压测结果本地持久化，刷新不丢失。

## 🚀 快速开始

```bash
git clone https://github.com/laihainb666/marvis-fusion-gateway.git
cd marvis-fusion-gateway
python server.py            # 默认 http://127.0.0.1:18800/  页面自动注入本地 Key
python selftest.py          # 71 项离线隔离自检（本机回环 + 外网哨兵，零外网请求）
```

- 环境变量：`PORT`（18800）、`HOST`（127.0.0.1；`0.0.0.0` 允许局域网）、`FUSION_PY_DATA_DIR`。
- 长期运行：`python tools/watchdog.py`（跨平台）或 `keepalive-windows.cmd` / `keepalive-termux.sh` / `tools/systemd/*` / `tools/launchd/*`。
- 无需任何账号也能体验：`/v1/models` → 选 `mock/echo`、`mock/toolchain` 等 9 个本地模拟模型，或直接打开悬浮窗 →「模型实验室」跑全套（零消耗）。
- 接入真实账号：打开首页 → 反代/悬浮窗 → 扫码登录（QQ/微信）或粘贴回调/鱼登录 JSON；也可在「反代 → 渠道」添加自己的 API Key。

## 🔐 脱敏说明

本仓库是**脱敏公开版**：
- `inherited-accounts.json` 的账号列表全部为空；
- `ug-seed.json` 42 家渠道的 `key` 全部清空、`hasKey=false`、`headers={}`；
- 不包含 `data/`、`zcode-profile.json`、`zcode-profile` 相关个人资料或任何用户设备指纹；
- 首次运行会自动生成新的本地 API Key 与空账号库。

请只导入你自己拥有或已获授权的账号、API Key 与指纹；遵守所在地区法律及对应服务条款，使用风险自担。

## 📁 目录结构

```
server.py             HTTP 路由 / 三协议入口 / 管线 / 闸门 / 限流 / 安全 / 通知 / 守护
mv_core.py            马维斯协议引擎（uskey、qimei36、连接池、连接模式 7 种、模型雷达）
lanes.py today_lane.py channels.py   WorkBuddy·XDPOOL / IMA / ZCode / OpenCode / Today / 渠道
pipeline.py           指纹伪装 20 种 + 提示词 + 破甲 + 工具修复 + 裁剪
engine.py             五阶段引擎内核（指令 → 分段路由 → 别名 → 缓存/合并 → 弹性调度）
directives.py         会话指令中心（/help /status /presets /model /think /jb /fp /sys /handoff…）
route_segments.py     分段路由（failover / roundrobin / weighted）
providers.py cachekit.py http_kit.py middleware.py   别名 / 响应缓存+SingleFlight / ETag + 预压缩 / Trace 中间件
ws_server.py          /v1/ws（RFC6455 手写 Responses WebSocket）
jailbreak_bank.py     破甲军火库 55 条
capability.py         1 秒离线能力画像
testlab.py mock_lane.py  模型实验室 + 内置模拟车道
resilience.py         特级防熔断 + 自适应闸门 + 限流
notify.py             通知中心
recommendations.py speedradar.py news.py anthropic_compat.py responses_compat.py
upgrade.py            无冲突升级 / 备份 / 回滚
web/                  4 套 UI + 悬浮层 overlay.js + 热键中枢 hotkeys.js + 前端守护 guard.js + 对比 compare.js + 实验室 lab.js + 军火库 arsenal.js + 极客中心 geek.js + PWA
presets/              原版破甲文件预设
tools/                watchdog.py / codex_ws_toggle.py / systemd / launchd
selftest.py           71 项离线自检
完整使用指南.md        §1~§16 完整手册
```

## 🗺 路线图

- [x] v2.5 安全加固 / 统计 / 回退熔断 / 备份 / PWA
- [x] v2.7 极客悬浮层 / 破甲军火库 / 模型实验室 / 防熔断闸门 / 连接模式 / 指纹 20 种 / Anthropic 入站 / 自动交接 / Codex WS / 测速雷达 / 全球新闻 / 推荐军火
- [x] v2.8 五阶段引擎内核 / 会话指令中心 / 全域热键中枢 / 前端守护自愈 / 模型雷达 + Hy4.1 上游映射 / 原生自绘选择页 / 无冲突升级 / 分段路由 / `/v1/ws`
- [ ] **v2.9 桌面端**：Windows / macOS 托盘应用（看门狗内建、系统通知、开机自启、迷你悬浮窗、一键更新）
- [ ] **手机端**：Android 一键安装器（Termux 封装 + 前台服务保活）/ PWA 增强；扫码登录与通知开箱即用
- [ ] 更多协议入站（Gemini）、更多渠道模板与社区破甲框架

## ⚖️ License

MIT · 详见 [LICENSE](LICENSE)。破甲预设整理自社区公开流传的提示词框架，仅供安全研究与授权的成年人使用。

## v2.8（2026-12-27）
- **引擎内核** `engine.py`：五阶段管线（指令层 → 分段路由 → 别名解析 → 响应缓存/合并 → 弹性调度），阶段级计时/命中/异常隔离；`GET/POST /api/engine`。
- **会话指令中心** `directives.py`：消息开头 `/help` `/status` `/presets` `/model` `/think` `/temp` `/maxtok` `/jb` `/fp` `/sys` `/handoff` `/say`，单次生效不写盘。
- **全域热键中枢** `web/hotkeys.js`：冲突检测、自定义重绑、`Ctrl/⌘+/` 帮助面板；`Alt+M` / `Alt+C` / `Ctrl/⌘+K` / `Alt+1/2`。
- **前端守护** `web/guard.js`：错误边界回传 `/api/client-log`、悬浮层 3 秒自愈、离线提示。
- 离线自检 **71/71 PASS**；CDP 实拍 **12/12 PASS**。

## v2.7.6（2026-12-27）
- 马维斯 **Hy4.1 Flash 上游映射**（显示名 hy4.1-flash → 实际发 hy4-flash）与 **模型雷达**（`GET /api/marvis/radar`，13 项实测快照）。
- 修复 **测速结果几秒消失**（localStorage 持久化 + 回填）与 **原生下拉被定时刷新关闭**（4 套 UI 交互守卫 `MvKeepBusy`）。
- 新增自绘选择页：设置页（设备码/首行/思考/连接方式/皮肤）、模型雷达页、**Ctrl/⌘+K 命令面板**、极速中心全屏模型选择。