# CERT-DOJO unified personal deployment (candidate)

Single trusted learner, shared history across their devices. Not a public multi-user service. Existing deploy/ocp remains unchanged. App runs as uid 10001, read-only root, internal backend network. Nginx requires Basic authentication on all routes and publishes only host loopback. Explicit private-proxy-spring opt-in enables both tracks; never publish backend port 8765 or share credentials.

## Русская инструкция: запуск и эксплуатация

### 1. Предварительные условия

- Windows/macOS: запустить Docker Desktop с Linux containers; Linux: Docker Engine и Compose v2.
- Проверить `docker version`, `docker compose version`, свободный порт 8080.
- Использовать полный checkout проекта (build context — корень репозитория), а не отдельно скачанную папку deploy.
- Рабочее развёртывание — только после проверки CI конкретного SHA.

### 2. Получение проекта

```bash
git clone --branch feat/certification-dojo-r0 https://github.com/alimbetov/ckad-dojo.git
cd ckad-dojo/deploy/cert-dojo
```

Для существующего checkout проверить `git status`, перейти на нужную ветку и обновить через `git pull --ff-only origin feat/certification-dojo-r0`.

### 3. Создание пользователя (один раз)

PowerShell:

```powershell
New-Item -ItemType Directory -Force auth
docker run --rm -it --entrypoint htpasswd -v "${PWD}/auth:/auth" httpd:2.4-alpine -cB /auth/users.htpasswd dojo
```

Linux/macOS:

```bash
mkdir -p auth
chmod 700 auth
docker run --rm -it --entrypoint htpasswd -v "$PWD/auth:/auth" httpd:2.4-alpine -cB /auth/users.htpasswd dojo
chmod 644 auth/users.htpasswd
```

Пароль вводится интерактивно. Если файл уже существует, не выполнять команду с -c повторно. Для смены пароля использовать ту же команду с -B вместо -cB. Не добавлять auth и .env в Git. Если Nginx не может читать файл, проверить права доступа к bind mount, не делать каталог общедоступным.

### 4. Сборка и запуск

```bash
docker compose config --quiet
docker compose up --build -d --wait
docker compose ps
```

Открыть http://127.0.0.1:8080/dashboard, логин dojo. Другие маршруты приведены в [корневом README](../../README.md#быстрый-запуск-cert-dojo--java-25--spring).

Если порт занят: скопировать .env.example в .env (`Copy-Item .env.example .env` в PowerShell, `cp .env.example .env` в Linux/macOS), установить CERT_DOJO_HTTP_PORT=8081, повторить up и открыть http://127.0.0.1:8081/dashboard. Не менять loopback-привязку.

### 5. Управление

| Действие | Команда |
|---|---|
| Состояние | `docker compose ps` |
| Логи приложения | `docker compose logs --tail=100 app` |
| Логи proxy | `docker compose logs --tail=100 proxy` |
| Остановка | `docker compose stop` |
| Возобновление | `docker compose up -d --wait` |
| Удалить контейнеры, сохранить volume | `docker compose down` |

### 6. Обновление

Перед обновлением сделать внешний backup по инструкции ниже. Из корня проекта проверить `git status`, получить выбранный проверенный коммит (`git fetch origin`, `git checkout --detach <QUALIFIED_SHA>`). В deploy/cert-dojo выполнить `docker compose up --build -d --wait` и проверить Dashboard, оба тренажёра и историю. Не запускать старый образ поверх изменённой схемы базы без проверки совместимости; rollback при необходимости использует сохранённый комплект баз и предыдущий проверенный SHA. Автоматический rollback пока не реализован.

### 7. Диагностика

| Симптом | Проверка |
|---|---|
| Docker daemon недоступен | Запустить Docker Desktop/Engine, проверить docker version |
| Port already allocated | Изменить CERT_DOJO_HTTP_PORT |
| HTTP 401 | Проверить логин dojo и пароль |
| Proxy не стартует | Проверить наличие auth/users.htpasswd, права и логи proxy |
| App unhealthy | Проверить логи app; не удалять volume |
| После обновления CSRF 403 | Обновить страницу и продолжить сохранённую попытку |
| С другого устройства не открывается | Loopback — намеренное ограничение; использовать SSH/VPN или HTTPS, не открывать HTTP наружу |

### 8. Данные

Три SQLite-файла находятся в named volume academy-data, внутри /data/live. Локальный Python и прежний deploy/ocp используют отдельное хранилище. Не подключать один и тот же SQLite volume к двум работающим приложениям. Для миграции остановить исходный процесс и отдельно проверить/перенести данные. Не выполнять down -v.

## Start
From repository root:

```sh
cd deploy/cert-dojo
mkdir -p auth
chmod 700 auth
docker run --rm -it --entrypoint htpasswd -v "$PWD/auth:/auth" httpd:2.4-alpine -cB /auth/users.htpasswd dojo
chmod 644 auth/users.htpasswd
docker compose up --build -d --wait
docker compose ps
```

Open http://127.0.0.1:8080/dashboard, user dojo. Java /, Spring /spring, Spring timed /spring/exam, Analytics /analytics. PowerShell: create auth with New-Item -ItemType Directory -Force auth and use "${PWD}/auth:/auth" for the bind mount. Do not commit credentials. Optional .env CERT_DOJO_HTTP_PORT=8081 if 8080 is occupied. All three files are initialized by dashboard healthcheck in /data/live; named volume academy-data is separate from the old OCP package.

## Secure remote access
SSH tunnel: ssh -N -L 8080:127.0.0.1:8080 USER@YOUR_VPS (adjust remote port if changed). Phone: trusted VPN or host-level HTTPS proxy to loopback with valid certificate. Preserve Authorization on host proxy, Nginx strips it before backend. Never expose HTTP 8080/8765 publicly. See ../ocp/README.md for host TLS example. DNS/certificates/VPS provisioning not included. One application replica only.

## Backup and restore
Stop both services for an application-consistent set. Use unique names and never docker compose down -v on real data.

```sh
docker compose stop proxy app
docker compose run --rm --no-deps -T app python simulator/backup_academy.py backup /data/live /data/snapshot-001
docker compose cp app:/data/snapshot-001 ./snapshot-001
docker compose up -d --wait
```

The snapshot includes attempts.sqlite3, attempts-spring.sqlite3, attempts-spring-timed.sqlite3 and SHA-256 manifest. Protect offline copy (contains learning history and question snapshots). Restore only with stopped writers and a verified complete bundle; retain original /data/live by renaming it, never overwrite. Example restoring from the snapshot already in the named volume:

```sh
docker compose stop proxy app
docker compose run --rm --no-deps -T app sh -ec 'mv /data/live /data/live-before-restore-001; python simulator/backup_academy.py restore /data/snapshot-001 /data/live'
docker compose up -d --wait
```

If restore fails, do not start the app until original directory is restored or valid restored set is present. External bundle import: mount trusted backup directory read-only using compose run -v /absolute/backup:/import:ro (ensure uid 10001 can traverse/read files without making backups public), then run python simulator/backup_academy.py restore /import /data/live on a fresh volume (or after moving original live). Never copy over open SQLite databases. Deadline continues during outage. Existing OCP data migration is manual; do not mount same SQLite volume into two running apps.

## Qualification boundary
New exact-SHA workflow checks auth on both tracks, CSRF separation, isolated ports, uid, three session persistence, offline backup/restore and resumed sessions. No real server deployment, certificate, registry publishing or automated rollback yet. Images use mutable base tags; native unified ARM64 qualification is separate. Study-only, no independent exam admission.

## Optional Motivation MVP / Мотивационный модуль

After backup and qualification of the selected SHA, set `CERT_DOJO_MOTIVATION=1` in the existing `.env` (do not replace credentials), then `docker compose up -d --wait`. Open http://127.0.0.1:8080/motivation with existing Basic authentication. `CERT_DOJO_MOTIVATION_TZ=Asia/Almaty` is the default; mission calendar is pinned on first use. Disabling the flag preserves the additive SQLite tables. The feature is Java-only and never changes exam readiness. Dedicated qualification uses `motivation_smoke.py` only on a disposable volume; never run CI cleanup on real data.

The R11 candidate adds explicit motivation links on home/dashboard, a home/dashboard/study/center progress panel and finalized-attempt feedback. Set `CERT_DOJO_MOTIVATION=1` in the existing `.env` before recreating app; the flag stays opt-in. The container healthcheck now uses /health (liveness only); the Compose smoke test still checks real dashboard rendering. Home/dashboard do not freeze missions.
