# Certification Dojo

Практическая подготовка к сертификациям Java, Oracle Database, Kubernetes, Spring и AWS. Репозиторий сохраняет имя ckad-dojo; CKAD остаётся самостоятельным треком.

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
