# Autonomous local OCP image

Single trusted operator only. No authentication: publish only to host loopback, never LAN or internet. The container listens on all container interfaces so Docker can forward traffic. Do not attach untrusted containers to its network. Keep the existing authenticated Compose deployment for remote access.

From repository root:

```sh
docker build -f deploy/ocp/Dockerfile.local -t ocp-dojo:local .
docker run -d --name ocp-dojo --restart unless-stopped -p 127.0.0.1:8765:8765 -v ocp-data:/data --cap-drop ALL --security-opt no-new-privileges --read-only --tmpfs /tmp ocp-dojo:local
```

Open http://localhost:8765. Use a fresh Docker-managed named volume, not a host bind mount. Existing volume ownership must allow UID 10001 to write. Never use chmod 777. Do not remove ocp-data when replacing the container.

Check `docker ps` and `docker logs ocp-dojo`. Backup:

```sh
docker exec ocp-dojo python simulator/backup_sqlite.py /data/attempts.sqlite3 /data/backup.sqlite3
docker cp ocp-dojo:/data/backup.sqlite3 ./backup.sqlite3
```

Choose a new backup filename each time. Restore only with application stopped, after preserving existing volume and checking backup integrity. Restore is not yet automated.

Native amd64 and arm64 CI smoke tests use disposable volumes. Publishing is explicit workflow_dispatch only, after both native tests and simulator regression pass. Use immutable SHA tags, not latest. GHCR visibility and actual image download require separate verification. No Railway dependency.
