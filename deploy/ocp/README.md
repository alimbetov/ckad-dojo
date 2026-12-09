# OCP personal website — closed deployment

This is a **single-person** deployment of the qualified study simulator, not a public multi-user service. Every authenticated device uses the same SQLite learning history. The backend is isolated and not published; Nginx enforces Basic authentication on every route and is published only on host loopback. Never expose plain HTTP to the internet, or publish port 8765. Do not share credentials with other learners.

## Start on a machine with Docker and Compose v2

From the repository root:

```sh
cd deploy/ocp
mkdir -p auth
chmod 700 auth
docker run --rm -it --entrypoint htpasswd -v "$PWD/auth:/auth" httpd:2.4-alpine -cB /auth/users.htpasswd ocp
chmod 644 auth/users.htpasswd
docker compose up --build -d --wait
docker compose ps
```

Enter a strong unique password at the interactive prompt. For Windows PowerShell, use `New-Item -ItemType Directory -Force auth` and `docker run --rm -it --entrypoint htpasswd -v "${PWD}/auth:/auth" httpd:2.4-alpine -cB /auth/users.htpasswd ocp`, then the same compose commands. Restrict the auth directory to the operator. Never commit credentials. The file must be readable by the Nginx worker.

Open **http://127.0.0.1:8080** on the deployment machine, authenticate as ocp, choose EN / RU / EN + RU.

## Access from another computer securely, without a public domain

On the client, tunnel over an existing SSH login:

```sh
ssh -N -L 8080:127.0.0.1:8080 USER@YOUR_VPS
```

Open http://127.0.0.1:8080 on the client. SSH encrypts the transport. Do not open 8080 or 8765 in the firewall. For phone access use a trusted private VPN with a secure tunnel, or HTTPS below.

## Public DNS name, private authenticated website (optional)

Provision DNS for a domain you control, a host-level TLS reverse proxy with a valid certificate and firewall allowing HTTPS only (plus separately restricted SSH). Example host Nginx configuration **after obtaining the certificate**:

```nginx
server {
    listen 443 ssl;
    server_name ocp.example.kz;
    ssl_certificate /etc/letsencrypt/live/ocp.example.kz/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/ocp.example.kz/privkey.pem;
    location / {
        proxy_pass http://127.0.0.1:8080;
        proxy_set_header Host $host;
        proxy_set_header Authorization $http_authorization;
        proxy_set_header X-Forwarded-Proto https;
    }
}
```

Replace the sample domain/certificate paths; validate with nginx -t before reload. Do not enable a public plaintext route. Certificate provisioning/renewal, DNS and host configuration are operator-specific and not performed by Compose. Basic authentication is for a single trusted user; no individual user accounts or tenant isolation.

## Persistence and backup

Named volume study-data persists through restart/recreate/down (without -v). **Never use down -v on personal data.** Create a consistent online SQLite snapshot:

```sh
docker compose exec -T app python simulator/backup_sqlite.py /data/attempts.sqlite3 /data/backup-2026-12-09.sqlite3
docker compose cp app:/data/backup-2026-12-09.sqlite3 ./backup-2026-12-09.sqlite3
```

Choose a fresh filename each time, and store the copied backup securely outside the server. The snapshot is integrity-checked and does not overwrite existing files. Before importing/restoring a database, stop the deployment and retain a backup of the current volume; do not replace an open SQLite database. Restore and migration of existing local history are not automated in this increment. Use a fresh volume first. For upgrades pull the intended qualified SHA, back up, then docker compose up --build -d --wait. Do not automatically deploy arbitrary branch HEAD.

## Qualification boundary

CI runs an authenticated Docker smoke test with disposable credentials: 401 without credentials, 401 wrong password, CSRF rejection, bilingual question, SQLite backup and restart/recreate persistence. Local loopback-only behavior remains the default outside containers. The HTTP backend is still a single-user stdlib server, not an internet-facing production HTTP server. Image tags are not digest pinned. No real VPS, TLS certificate, DNS, external login or remote deployment has been provisioned by the repository changes. Actual CI acceptance is required before using this package as the stable deployment baseline.
