<div align="center">

<table width="100%">
<tr>
<td align="center" width="25%"><a href="https://github.com/hydraponique/roscomvpn-geoip">RoscomVPN GeoIP</a></td>
<td align="center" width="25%"><a href="https://github.com/hydraponique/roscomvpn-geosite">RoscomVPN Geosite</a></td>
<td align="center" width="25%"><a href="https://github.com/Tatasik/3x-ui"><b>🚀 3x-ui · RoscomVPN</b></a></td>
<td align="center" width="25%"><a href="https://github.com/hydraponique/roscomvpn-routing">RoscomVPN Routing</a></td>
</tr>
<tr>
<td align="center"><img src="https://img.shields.io/github/downloads/hydraponique/roscomvpn-geoip/total.svg" alt="Downloads"> <img src="https://data.jsdelivr.com/v1/package/gh/hydraponique/roscomvpn-geoip/badge" alt="jsDelivr"></td>
<td align="center"><img src="https://img.shields.io/github/downloads/hydraponique/roscomvpn-geosite/total.svg" alt="Downloads"> <img src="https://data.jsdelivr.com/v1/package/gh/hydraponique/roscomvpn-geosite/badge" alt="jsDelivr"></td>
<td align="center"><img src="https://img.shields.io/github/v/release/Tatasik/3x-ui.svg" alt="Release"> <img src="https://img.shields.io/github/downloads/Tatasik/3x-ui/total.svg" alt="Downloads"> <img src="https://img.shields.io/badge/Docker-ghcr.io-blue.svg?logo=docker" alt="Docker"></td>
<td align="center"><img src="https://img.shields.io/github/stars/hydraponique/roscomvpn-routing.svg" alt="Stars"> <img src="https://img.shields.io/badge/Happ-blue.svg" alt="Happ"> <img src="https://img.shields.io/badge/Mihomo-grey.svg" alt="Mihomo"> <img src="https://img.shields.io/badge/Incy-darkgreen.svg" alt="Incy"></td>
</tr>
</table>

# 🚀 3x-ui · RoscomVPN edition

### Синхронизированный форк [3x-ui](https://github.com/MHSanaei/3x-ui) — оригинальный проект и автор: **[@MHSanaei](https://github.com/MHSanaei)**

Это синхронизированное с апстримом продолжение: свежие релизы [MHSanaei/3x-ui](https://github.com/MHSanaei/3x-ui) подтянуты в форк, встроенный [RoscomVPN-роутинг](https://github.com/hydraponique/roscomvpn-routing) сохраняется. Текущая база: upstream **v3.13.0+** (актуальный `main`, merge-точка `81f0c1fc`) ↔ форк **v6.13.0** (версии форка `v6.x.y` соответствуют апстриму `v3.x.y`).

Происхождение: базовая панель — оригинальный проект **[@MHSanaei](https://github.com/MHSanaei)**, RoscomVPN-надстройка (роутинг, geo-базы, Happ-профили) — **[@hydraponique](https://github.com/hydraponique)**. Его форк давно не получал обновлений панели, поэтому здесь — поддерживаемое продолжение с синхронизацией релизов апстрима. Со своей стороны наверх предложен [PR #1](https://github.com/hydraponique/3x-ui/pull/1): если его примут, этот форк будет отправлен в архив.

**Для кого:** хочется поднять свой VPN под 🇷🇺 / 🇧🇾 без танцев с правилами роутинга и обновлением geo-файлов.
**Сохраняет всё:** база, конфиги, клиенты, подписки, сертификаты — переходите на форк и обратно одной командой.

</div>

> [!NOTE]
> **Ревью кода в этом репозитории:** pull request-ы автоматически проверяет AI-ревьюер [CodeRabbit](https://github.com/apps/coderabbitai) (GitHub App, конфигурация — `.coderabbit.yaml`, управление — комментариями `@coderabbitai` в PR). Унаследованные от апстрима Claude-workflow (`claude-pr-review`, `claude-issue-analyst`) **удалены**: секрет `CLAUDE_CODE_OAUTH_TOKEN` в форке не настраивался, и они падали при каждом запуске. Команды `@claude review` / `@claude analyze` больше не действуют.

---

## 🎁 Что добавлено

<table width="100%">
<tr>
<td width="33%" align="center">

### 📡 Routing в подписку

В Happ-клиент сразу прилетает готовый профиль маршрутизации.

`DEFAULT` · `JSONSUB` · `WHITELIST` · своя ссылка

Меняется в один клик.

</td>
<td width="33%" align="center">

### 🌎 Geo-файлы из коробки

`geoip_ROSCOM.dat` и `geosite_ROSCOM.dat` уже в образе.

Кастомные RU/BY CIDR, "казённые" сервисы, Apple Push, минус РКН-листы.

</td>
<td width="33%" align="center">

### 🔄 Автообновление

Задайте расписание в разделе **Geodata** на дашборде — свежие geo-файлы
(включая ROSCOM) скачиваются сами. Разовое обновление — из меню `x-ui`.

Никаких кронов в системе.

</td>
</tr>
</table>

### Ещё мелочи

- 🎯 В выпадашках Xray-правил появились пресеты `🚀 RoscomVPN ...` для IP, доменов, блок-листов и сервисов.
- 📊 В разделе **Geodata** на дашборде ROSCOM-базы присутствуют в списке стандартных источников — добавляются в один клик.
- 🟢 На странице логина — метка **🚀 RoscomVPN**, чтобы случайно не перепутать с апстримом.

---

## 🔍 Как понять, какая у вас сейчас версия стоит

Зайдите в SSH и наберите:

```bash
x-ui
```

<table width="100%">
<tr>
<td width="50%" align="center">

### ✅ Открылось меню

```
1. Install x-ui
2. Update x-ui
3. ...
```

➜ У вас **Standalone**

Обновляйтесь способом **1** или **2**

</td>
<td width="50%" align="center">

### ❌ `command not found`

```
bash: x-ui: command not found
```

➜ У вас **Docker** (или ничего)

Обновляйтесь способом **3**

</td>
</tr>
</table>

---

## 📦 Установка

> [!TIP]
> Всё, что у вас уже настроено — **остаётся**. База `/etc/x-ui/x-ui.db`, сертификаты, inbounds, клиенты, подписки — не трогаются.

<details>
<summary><h3>🟢 Способ 1 · Тихое обновление (для standalone — рекомендуемый)</h3></summary>

**Лучший выбор**, если у вас уже стоит апстрим или предыдущая версия форка. Не задаёт вопросов, ничего не сбрасывает — просто берёт логин/пароль/порт из существующей базы и обновляет панель.

```bash
bash <(curl -Ls https://raw.githubusercontent.com/Tatasik/3x-ui/main/update.sh)
```

| Шаг | Действие |
|---|---|
| 1 | Остановит панель |
| 2 | Скачает свежий релиз форка |
| 3 | Распакует, поставит на место |
| 4 | Запустит панель обратно |

База, сертификаты, логин/пароль, порт — **всё остаётся**.

</details>

<details>
<summary><h3>🟡 Способ 2 · Интерактивная установка/обновление (для standalone)</h3></summary>

То же что способ 1, но **спросит** username / password / порт панели — удобно, если ставите впервые или хотите поменять учётные данные.

```bash
bash <(curl -Ls https://raw.githubusercontent.com/Tatasik/3x-ui/main/install.sh)
```

База, сертификаты, inbounds, клиенты, подписки — **остаются** (как и в способе 1). Меняется только бинарь, geo-файлы и `x-ui.sh`. Если на сервере уже что-то стоит — это просто обновление с возможностью переустановить логин/пароль.

</details>

<details>
<summary><h3>🐳 Способ 3 · Docker / Compose</h3></summary>

Откройте ваш `docker-compose.yml` и поменяйте одну строчку:

```diff
services:
  3xui:
-   image: ghcr.io/mhsanaei/3x-ui:latest
+   image: ghcr.io/Tatasik/3x-ui:latest
```

Затем:

```bash
docker compose pull && docker compose up -d
```

Всё остальное (volumes, env, network) трогать не надо. Доступные теги: `latest`, `6.11.x`. Архитектуры: `amd64`, `arm64`, `armv7`, `armv6`, `386`.

</details>

---

## 🔁 Не понравилось — откатываемся

Standalone:
```bash
bash <(curl -Ls https://raw.githubusercontent.com/Tatasik/3x-ui/main/install.sh)
```

Docker — поменять `image:` обратно на `ghcr.io/mhsanaei/3x-ui:latest` и `docker compose pull && up -d`.

База остаётся, ничего не теряется.

---

## ⚠️ Важно знать после установки

> [!WARNING]
> После обновления **Happ-клиенты сразу получат RoscomVPN-роутинг по умолчанию**. Это и есть смысл форка, но если хочется как раньше — зайдите в **Subscription Settings** → **Routing source** → выберите `Custom link` и оставьте поле пустым. ИЛИ выключите тумблер `Enable routing`. Применяется без перезапуска.

---

## 🙏 Спасибо

Этот форк — лишь надстройка. Вся базовая мощь панели — заслуга **[@MHSanaei](https://github.com/MHSanaei)** и его проекта **[3x-ui](https://github.com/MHSanaei/3x-ui)** (GPL-3.0).

RoscomVPN-надстройка (роутинг, geo-базы, Happ-профили) — заслуга **[@hydraponique](https://github.com/hydraponique)**; этот репозиторий — продолжение его [RoscomVPN-сборки](https://github.com/hydraponique/3x-ui).

## Database Options

3X-UI supports two backends, chosen during the install:

- **SQLite** (default) — a single file at `/etc/x-ui/x-ui.db`. Zero setup, ideal for small and medium deployments.
- **PostgreSQL** — recommended for high client counts or multi-node setups. The installer can install PostgreSQL locally for you, or accept a DSN to an existing server.

At runtime the backend is selected via environment variables (the installer writes these to `/etc/default/x-ui` for you):

```
XUI_DB_TYPE=postgres
XUI_DB_DSN=postgres://xui:password@127.0.0.1:5432/xui?sslmode=disable
```

### Migrating an existing SQLite install to PostgreSQL

```bash
x-ui migrate-db --dsn "postgres://xui:password@127.0.0.1:5432/xui?sslmode=disable"
# then set XUI_DB_TYPE and XUI_DB_DSN in /etc/default/x-ui and restart:
systemctl restart x-ui
```

The source SQLite file is left untouched; remove it manually once you have verified the new backend.

### Docker

The default `docker compose up -d` keeps using SQLite. To run with the bundled PostgreSQL service, uncomment the two `XUI_DB_*` env lines in `docker-compose.yml` and start with the profile:

```bash
docker compose --profile postgres up -d
```

The image bundles Fail2ban (enabled by default) to enforce per-client **IP limits**. Fail2ban bans offenders with `iptables`, which requires the `NET_ADMIN` capability. `docker-compose.yml` already grants it via `cap_add`; if you start the container with `docker run` instead, add the capabilities yourself, otherwise bans are logged but never applied:

```bash
docker run -d --cap-add=NET_ADMIN --cap-add=NET_RAW ... ghcr.io/Tatasik/3x-ui
```

## Environment Variables

| Variable | Description | Default |
| --- | --- | --- |
| `XUI_DB_TYPE` | Database backend: `sqlite` or `postgres` | `sqlite` |
| `XUI_DB_DSN` | PostgreSQL connection string (when `XUI_DB_TYPE=postgres`) | — |
| `XUI_DB_FOLDER` | Directory for the SQLite database file | `/etc/x-ui` |
| `XUI_DB_MAX_OPEN_CONNS` | Maximum open connections (PostgreSQL pool) | — |
| `XUI_DB_MAX_IDLE_CONNS` | Maximum idle connections (PostgreSQL pool) | — |
| `XUI_INIT_WEB_BASE_PATH` | The initial URI path for the web panel | `/` |
| `XUI_ENABLE_FAIL2BAN` | Enable Fail2ban-based IP-limit enforcement | `true` |
| `XUI_LOG_LEVEL` | Log verbosity (`debug`, `info`, `warning`, `error`) | `info` |
| `XUI_DEBUG` | Enable debug mode | `false` |
| `XUI_TUNNEL_HEALTH_MONITOR` | Enable the tunnel health monitor (probes a URL and restarts xray after repeated failures; a restart drops all clients) | `false` |
| `XUI_TUNNEL_HEALTH_PROXY` | Proxy the probe is sent through; point it at a local xray inbound so the probe tests the tunnel (e.g. `socks5://127.0.0.1:1080`). Empty means the probe only checks host connectivity | — |
| `XUI_TUNNEL_HEALTH_URL` | URL probed for tunnel health | `https://www.cloudflare.com/cdn-cgi/trace` |
| `XUI_TUNNEL_HEALTH_INTERVAL` | Interval between probes | `30s` |
| `XUI_TUNNEL_HEALTH_TIMEOUT` | Per-probe timeout | `10s` |
| `XUI_TUNNEL_HEALTH_FAILURES` | Consecutive failures before a restart is triggered | `3` |
| `XUI_TUNNEL_HEALTH_COOLDOWN` | Minimum delay between consecutive restarts | `5m` |
| `NODE_TOKEN_ENCRYPTION` | Encryption at rest for node API tokens: `off`, `migration`, or `required` (note: no `XUI_` prefix) | `off` |
| `XUI_NODE_TOKEN_KEY_FILE` | JSON keyring (mode `0600`) holding the active key id and its base64 32-byte keys | `/etc/x-ui/node_token_key.json` |
| `XUI_NODE_TOKEN_KEY` | A single base64 32-byte key, used only when the key file cannot be loaded | — |

The complete list is on the [environment variables reference](https://docs.sanaei.dev/docs/reference/env-vars).

## Supported Languages

The panel UI is available in 14 languages:

English · فارسی · العربية · 中文（简体） · 中文（繁體） · Español · Русский · Українська · Türkçe · Tiếng Việt · 日本語 · Bahasa Indonesia · Português (Brasil) · Slovenčina

## Contributing

Contributions are welcome. Please read the [Contributing Guide](/CONTRIBUTING.md) before opening an issue or pull request.

## A Special Thanks to

- [alireza0](https://github.com/alireza0/)

## Acknowledgment

- [Iran v2ray rules](https://github.com/FDeghy/Iran-v2ray-rules) (License: **GPL-3.0**): _Enhanced v2ray/xray and v2ray/xray-clients routing rules with built-in Iranian domains and a focus on security and adblocking._
- [Russia v2ray rules](https://github.com/runetfreedom/russia-v2ray-rules-dat) (License: **GPL-3.0**): _This repository contains automatically updated V2Ray routing rules based on data on blocked domains and addresses in Russia._

## Community Tools

Tools and integrations built by the community around 3x-ui.

- [terraform-provider-3x-ui](https://github.com/batonogov/terraform-provider-threexui) (License: **MIT**): _Manage inbounds, clients, panel settings, and Xray configuration as code with Terraform / OpenTofu._
- [3X-UI Manager](https://github.com/yukh975/3X-UI-Manager) (License: **MIT**): _Native Android client for 3x-ui — dashboard, inbounds, clients with QR sharing, nodes and multi-panel management. Available on F-Droid._
- [3x-ui-exporter](https://github.com/nike38rus/3x-ui-exporter) (License: **MIT**): _Lightweight Prometheus exporter and Grafana dashboard for 3x-ui and Xray Core — real-time traffic throughput, active clients, open sockets, balancers, and latency health._
- [xui-rs](https://github.com/LineGM/xui-rs) (License: **Unlicense**): _Typed async Rust SDK for managing clients and inbounds, with support for WebSocket events._

## Support project

**If this project is helpful to you, you may wish to give it a**:star2:

Если RoscomVPN-надстройка вам не нужна — ставьте оригинал и поддержите автора:

<a href="https://www.buymeacoffee.com/MHSanaei" target="_blank">
  <img src="https://img.shields.io/badge/Buy%20MHSanaei-a%20coffee-yellow?style=for-the-badge&logo=buymeacoffee" alt="Buy MHSanaei a coffee">
</a>

#### Источники geo-данных

- [Loyalsoldier/v2ray-rules-dat](https://github.com/Loyalsoldier/v2ray-rules-dat) — основной `geoip` / `geosite`
- [FDeghy/Iran-v2ray-rules](https://github.com/FDeghy/Iran-v2ray-rules) — `geoip_IR` / `geosite_IR`
- [runetfreedom/russia-v2ray-rules-dat](https://github.com/runetfreedom/russia-v2ray-rules-dat) — `geoip_RU` / `geosite_RU`
- [hydraponique/roscomvpn-geoip](https://github.com/hydraponique/roscomvpn-geoip) + [roscomvpn-geosite](https://github.com/hydraponique/roscomvpn-geosite) — `geoip_ROSCOM` / `geosite_ROSCOM`
- [hydraponique/roscomvpn-routing](https://github.com/hydraponique/roscomvpn-routing) — DEEPLINK-профили для Happ

---

<div align="center">

### Понравилось — ставь ⭐

**Сделано с ❤️ к свободному интернету**

</div>
