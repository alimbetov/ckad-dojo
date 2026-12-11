# CERT-DOJO unified personal deployment (candidate)

Single trusted learner, shared history across their devices. Not a public multi-user service. Existing deploy/ocp remains unchanged. App runs as uid 10001, read-only root, internal backend network. Nginx requires Basic authentication on all routes and publishes only host loopback. Explicit private-proxy-spring opt-in enables both tracks; never publish backend port 8765 or share credentials.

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
