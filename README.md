# LogHunter

## Русский

Анализатор JSON Lines и HTTP access-логов: частота ошибок, коды ответов, популярные маршруты, динамика по времени и экспорт JSON. Не хранит IP-адреса, параметры запроса и содержимое сообщений в отчёте.

Python 3.11+. Запуск из корня:

```bash
python -m loghunter examples/access.log --output report.json
python -m loghunter examples/access.log
```

Тесты: `python -m unittest discover -s tests -v`.

## English

Analyze JSON Lines and HTTP access logs: error rates, status codes, popular routes, time buckets and JSON export. Reports omit IP addresses, query strings and message bodies.

Python 3.11+. Run from the repository root:

```bash
python -m loghunter examples/access.log --output report.json
python -m loghunter examples/access.log
```

Tests: `python -m unittest discover -s tests -v`.

Early portfolio release / Первая версия для портфолио.
