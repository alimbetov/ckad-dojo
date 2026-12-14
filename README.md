# Certification Dojo

Практическая подготовка к сертификациям Java, Oracle Database, Kubernetes, Spring и AWS. Репозиторий сохраняет имя ckad-dojo; CKAD остаётся самостоятельным треком.

## Быстрый запуск CERT-DOJO — Java 25 + Spring

Два режима: локальный Python (без Docker) или защищённый Docker Compose (один пользователь, несколько устройств). Текущий банк — 1000 Java + 600 Spring, тренировочные задания; не независимый экзаменационный резерв.

### Получить проект

- [Скачать актуальный исходный код main (ZIP)](https://github.com/alimbetov/ckad-dojo/archive/refs/heads/main.zip) — текущая версия, CI необходимо проверять.
- [Скачать квалифицированный R12 (ZIP)](https://github.com/alimbetov/ckad-dojo/archive/6aceaf41dc573401ae2b6fbf01919dac25bf386d.zip) — фиксированный SHA с 40/40 успешных workflow до миграции.

Основная постоянная ветка — `main`. Не использовать `git reset --hard` для обновления существующего checkout; историю обучения и SQLite-базы сохранить отдельно.

```bash
git clone --branch main https://github.com/alimbetov/ckad-dojo.git
cd ckad-dojo
```

Для существующей копии: проверить отсутствие незакоммиченных изменений, выполнить `git switch main` и `git pull --ff-only origin main`. Для рабочего VPS выбирать SHA с пройденным CI, а не автоматически развёртывать HEAD.

### Вариант A — Python 3.12+

Из корня репозитория:

```bash
python simulator/app.py
```

Windows: `py -3.12 simulator/app.py`. Открыть [Dashboard](http://127.0.0.1:8765/dashboard). Остановка — Ctrl+C. Данные по умолчанию в ~/.cert-dojo; этот режим доступен только с локального компьютера.

### Вариант B — Docker Compose

Требуется запущенный Docker Desktop (Windows/macOS) или Docker Engine + Compose v2 (Linux). Проверить `docker version` и `docker compose version`.

Из корня репозитория выполнить `cd deploy/cert-dojo`.

**Windows PowerShell — первоначальная настройка:**

```powershell
New-Item -ItemType Directory -Force auth
docker run --rm -it --entrypoint htpasswd -v "${PWD}/auth:/auth" httpd:2.4-alpine -cB /auth/users.htpasswd dojo
```

**Linux / macOS — первоначальная настройка:**

```bash
mkdir -p auth
chmod 700 auth
docker run --rm -it --entrypoint htpasswd -v "$PWD/auth:/auth" httpd:2.4-alpine -cB /auth/users.htpasswd dojo
chmod 644 auth/users.htpasswd
```

Задать собственный пароль. Если auth/users.htpasswd уже существует, пропустить создание (флаг -c перезаписывает файл).

**Запуск на любой ОС:**

```bash
docker compose up --build -d --wait
docker compose ps
```

Открыть [http://127.0.0.1:8080/dashboard](http://127.0.0.1:8080/dashboard), логин dojo и заданный пароль.

| Экран | Python | Docker |
|---|---|---|
| Dashboard | [8765/dashboard](http://127.0.0.1:8765/dashboard) | [8080/dashboard](http://127.0.0.1:8080/dashboard) |
| Java | [8765/](http://127.0.0.1:8765/) | [8080/](http://127.0.0.1:8080/) |
| Spring Practice | [8765/spring](http://127.0.0.1:8765/spring) | [8080/spring](http://127.0.0.1:8080/spring) |
| Spring Exam | [8765/spring/exam](http://127.0.0.1:8765/spring/exam) | [8080/spring/exam](http://127.0.0.1:8080/spring/exam) |
| Galaxy | [8765/galaxy](http://127.0.0.1:8765/galaxy) | [8080/galaxy](http://127.0.0.1:8080/galaxy) |
| Heatmap | [8765/heatmap](http://127.0.0.1:8765/heatmap) | [8080/heatmap](http://127.0.0.1:8080/heatmap) |
| Code Lab | [8765/code-lab](http://127.0.0.1:8765/code-lab) | [8080/code-lab](http://127.0.0.1:8080/code-lab) |
| Analytics | [8765/analytics](http://127.0.0.1:8765/analytics) | [8080/analytics](http://127.0.0.1:8080/analytics) |

Для Docker: `docker compose logs -f` — логи; `docker compose stop` — остановка; `docker compose up -d --wait` — повторный запуск. Не использовать `docker compose down -v` с рабочими данными. Python и Docker используют разные базы; автоматической миграции нет.

Подробно: [Docker, Windows/macOS/Linux, VPS, обновление, backup/restore и диагностика](deploy/cert-dojo/README.md) · [Локальный Python](simulator/README.md). Unified Compose — кандидат до успешной exact-SHA квалификации; наружу не публиковать порты 8080/8765 без защищённого доступа.

## Roadmap (2026-12-09)

Приоритет определён для Senior Java Backend → Solution Architect / DevOps. Сроки — оценка, а не гарантия. Одновременно: один основной трек и один вспомогательный.

| Order | Priority | Exam | Weeks | Status |
|---|---|---|---|---|
| 1 | P0 | OCP Java SE 25 (1Z0-831; сверить MyLearn) | 6–8 | Planned |
| 2 | P0 | CKAD | 4–6 | Planned |
| 3 | P1 | Oracle Database SQL (1Z0-071; сравнить 1Z0-171) | 2–3 | Planned |
| 4 | P1 | Oracle Database Program with PL/SQL (1Z0-149) | 3–4 | Planned |
| 5 | P1 | CKA | 4–6 | Planned |
| 6 | P2 | Spring Professional (проверить актуальную версию) | 3–5 | Planned |
| 7 | P2 | AWS Developer Associate (проверить переход DVA-C02/C03) | 4–6 | Planned |
| 8 | P2 | AWS Solutions Architect Associate | 4–6 | Planned |
| 9 | P3 | CKS (после CKA) | 4–6 | Planned |
| 10 | P3 | AWS Solutions Architect Professional (проверить SAP-C02/C03) | 8–12 | Planned |
| 11 | P3 | AWS DevOps Engineer Professional | 6–10 | Planned |
| 12 | P3 | AWS Security Specialty | 6–8 | Planned |

Java 21 (1Z0-830) — сравнительная учебная база, не обязательная отдельная покупка. Перед оплатой каждого экзамена проверить активный код, язык, сроки, prerequisites, стоимость и официальные objectives. Для PL/SQL проверить требования именно к выдаче credential, не только к регистрации.

## Educational content standard

This repository is a bilingual study library, not an application-development project. Questions and correct answers are in English; theory and detailed rationales are in English and Russian. See [editorial standard](docs/CONTENT-STANDARD.md) · [Exam Assurance Standard v2.0](docs/EXAM-ASSURANCE.md). OCP25: 1000 study questions + 250 separate mock items (targets, not authored counts).

## Method

- Diagnostic → objective map → theory → original questions → reproducible labs → error journal → timed mocks → readiness gate.
- 10 часов в неделю: 6 Java, 3 Kubernetes, 1 повторение SQL. После Java основной трек CKAD; после CKAD — SQL и PL/SQL. Не покупать экзамены заранее без готовности.
- Internal readiness gate: пять разных unseen timed mocks ≥90%, без подсказок, каждый достаточно представленный домен ≥85%; целевой результат 96%; для практических экзаменов — проверяемое состояние ресурсов в чистом окружении. Это внутренние критерии, не официальные проходные баллы.
- Только оригинальные задания и открытые спецификации; никаких exam dumps.
- Статусы: PLANNED → IN_PROGRESS → PRACTICED → MOCK_READY → EXAM_PASSED. Последний статус только после фактической сдачи.

## Official references

- [Oracle certification](https://www.oracle.com/education/certification/) · [Oracle MyLearn](https://mylearn.oracle.com/) · [Java 25 docs](https://docs.oracle.com/en/java/javase/25/)
- [Oracle Database documentation](https://docs.oracle.com/en/database/)
- [CKAD](https://training.linuxfoundation.org/certification/certified-kubernetes-application-developer-ckad/) · [CKA](https://training.linuxfoundation.org/certification/certified-kubernetes-administrator-cka/) · [Kubernetes docs](https://kubernetes.io/docs/)
- [AWS official exam guides](https://docs.aws.amazon.com/aws-certification/latest/examguides/) · [Spring docs](https://spring.io/projects/spring-boot)

## First increment

OCP25 and CKAD diagnostics, Java 21→25 delta, Oracle SQL/PLSQL starter labs, objective tracking and repeatable verification. Curriculum coverage and exam readiness must be tracked independently.

## Start studying

- [OCP Java 25](tracks/ocp-java25/README.md) — [bank index](tracks/ocp-java25/BANK-INDEX.md) · [J01 study guide](tracks/ocp-java25/modules/J01/README.md)
- [CKAD](tracks/ckad/README.md) — timed starter lab
- [Oracle SQL / PL/SQL](tracks/oracle-db/README.md) — starter lab
- [Progress and qualification](progress/README.md)
