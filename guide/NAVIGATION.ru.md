**[English](NAVIGATION.md) | Русский**

[← Blood Plasma Study](../README.ru.md) · [Указатель гида](README.ru.md)

<div align="center">

# Навигация и структура

</div>

## Навигация и структура

С чего начинать, зависит от вопроса:

*Если нужно · Читать*

- Что за исследование и как оно проводилось<br>[Исследование](STUDY.ru.md), затем `original_research/reports/experiment_protocol_ru.md`
- Выдерживают ли утверждения проверку<br>[Свидетельства](EVIDENCE.ru.md), у каждой строки путь к источнику
- Числа как заявлены и как их читать<br>[Результаты](RESULTS.ru.md)
- Все диаграммы и схемы с их папкой<br>[Галерея рисунков](FIGURES.ru.md)
- Фотографии и подсчёты<br>[Данные и фотографии](DATA.ru.md), затем `original_research/data/`
- Код анализа и четыре датированных отчёта<br>[Методы анализа](METHODS.ru.md), затем `original_research/scripts/` и `original_research/reports/`
- Патент, регистрация, статья<br>[Патент, регистрация, публикация](PUBLICATIONS.ru.md)
- Что не решено<br>[Открытые вопросы](OPEN.ru.md)

В репозитории три части. `original_research/` содержит всё, что дал эксперимент (данные, код, результаты, отчёты, графики). `ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/` — зеркало хаба программы: README программы и документы задач. <!-- claim:s-blood-plasma-mirror-diverges -->Оно не идентично корневому README по байтам (расходящаяся копия, <!--n:mirror_files-->47<!--/n--> файла), поэтому корень и зеркало могут противоречить друг другу.<!-- /claim:s-blood-plasma-mirror-diverges --> `OSF_PREREGISTRATION.md` хранит текст регистрации. <!-- claim:s-blood-plasma-restructure-2026-11-19 -->Главная страница и `guide/` добавлены 2026-11-19; ни один существующий файл не перемещён, не изменён и не удалён, а прежний README сохранён байт в байт<!-- /claim:s-blood-plasma-restructure-2026-11-19 --> в [`archive/`](../archive/README_2026-11-19_pre-showcase.md).

### Дерево папок

<!-- tree -->
```
Hyperbolic_Field_BloodPlasma_Study/
├── README.md                               # главная страница (английская)
├── README.ru.md                            # главная страница (русская)
├── guide/                                  # страницы-детали X.md + X.ru.md; assets/ = сгенерированные SVG
├── archive/                                # прежний README, сохранён байт в байт
├── tools/                                  # инструменты витрины: факты, визуалы, выдержки, проверка без потерь
├── tests/                                  # регрессионный гейт витрины
├── OSF_PREREGISTRATION.md                  # текст предварительной регистрации OSF (двуязычный)
├── original_research/                      # все данные, код, результаты и отчёты
│   ├── README.md                           # вход в папку исследования
│   ├── data/                               # 7 папок доноров: фото, PDF-протоколы, журналы (чувствительно)
│   ├── processed/                          # сводный JSON по донорам
│   ├── results/                            # 47 файлов результатов LLM в 48 папках прогонов
│   ├── reports/                            # протокол + 4 отчёта анализа (EN и RU)
│   ├── scripts/                            # 22 файла Python: llm_analysis/, cv_analysis/
│   ├── notebooks/                          # cv_analysis.ipynb, 42.9 МБ
│   ├── charts/                             # 3 сводных графика + 11 PNG Mermaid
│   ├── en/                                 # английский документационный хаб
│   └── ru/                                 # русский документационный хаб
└── ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/  # зеркало хаба программы: README + 6 документов задач (47 файла)
```
<!-- /tree -->

### Быстрые ссылки

- [К главной странице](../README.ru.md)
- [Указатель гида](README.ru.md)
- [Связь с патентом](PUBLICATIONS.ru.md#связь-с-патентом)
- [Ключевые результаты](RESULTS.ru.md#результаты-как-заявлены)
- [Галерея и данные](DATA.ru.md#данные-и-фотографии)
- [Отчёты](METHODS.ru.md#отчёты)
- [Команда исследования](ECOSYSTEM.ru.md#команда-исследования)
- [Текущие задачи](ECOSYSTEM.ru.md#текущие-задачи)
- [Экосистема ASRP](ECOSYSTEM.ru.md#экосистема-asrp)
- [Контакты](ETHICS.ru.md#контакты)

## Отчёты и документы задач

Четыре датированных отчёта лежат в `original_research/reports/` (у каждого файл на английском и на русском) и перечислены со ссылками на странице [Методы анализа](METHODS.ru.md#отчёты). Документы задач (`ISSUE_1_UPDATED.md` ... `ISSUE_8_UPDATED.md`, <!--n:issue_docs_ru-->6 документов<!--/n-->) содержат протокол (задача 3), хаб программы (задача 2), биохимический план (задача 5), систему съёмки (задача 6) и план публикации (задача 8); они в зеркальной папке `ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/`.
