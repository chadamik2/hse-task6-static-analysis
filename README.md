# Домашнее задание 6. Статический анализ и CI

- [Аналитическая часть отчёта](reports/analysis.md)
- [Диагностика до исправлений](reports/before.md)
- [Дополнительная проверка тестов](reports/test-diagnostics.md)
- [Фактический отчёт в GitHub Actions](https://github.com/chadamik2/hse-task6-static-analysis/actions/workflows/static-analysis.yml)

На странице успешного запуска откройте **Summary**. Блок **Artifacts** содержит архив `static-analysis-report` с Markdown-отчётом.

## Локальный запуск

Понадобятся Python 3.12 и Java 17 в `PATH`. Запустите из корня проекта в активированном виртуальном окружении:

```shell
python -m pip install -r requirements-ci.txt
python scripts/static_analysis.py
```

Фактический отчёт записывается в `reports/static-analysis.md`. Системные тесты запускают учебный Java-сервер на порту 7000 и останавливают его по завершении. Для анализа тестового кода отдельно выполните:

```shell
python -m vulture tests
python -m bandit -r tests
```

Ожидаемые замечания дополнительных проверок разобраны в [диагностике тестов](reports/test-diagnostics.md).
