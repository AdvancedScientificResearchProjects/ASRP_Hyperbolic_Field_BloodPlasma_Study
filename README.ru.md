**[English](README.md) | Русский**

<div align="center">

<picture><source media="(max-width: 600px)" srcset="guide/assets/banner/hero-banner-mobile.ru.svg"><img src="guide/assets/banner/hero-banner.ru.svg" width="100%" alt="Blood Plasma Study: три пробирки с подписями контроль, канал 19 и канал 21, заголовок и три посчитанных числа: доноры и фотографии, триплеты для слепой оценки, слепые прогоны (сгенерированная иллюстрация)"></picture>

<details><summary>Описание рисунка</summary>

Сгенерированная иллюстрация, не скриншот. Слева три пробирки: контроль, канал 19 и канал 21; заголовок; три числа, посчитанные по репозиторию: 7 доноров и 101 фотографий, 19 триплетов для слепой оценки, 10 слепых прогонов провайдеров. Подвал: данных о времени свёртывания и биохимии в репозитории нет.

</details>

# ИССЛЕДОВАНИЕ ПЛАЗМЫ КРОВИ ПОД ГИПЕРБОЛИЧЕСКИМИ ПОЛЯМИ

**<!-- claim:s-blood-plasma-dataset-overview -->Экспериментальные наборы данных, результаты визуализации и аналитические материалы воздействия излучателей гиперболических полей на плазму крови.<!-- /claim:s-blood-plasma-dataset-overview --> Включает исходные данные, документацию контролируемой среды и ссылки на протоколы.**

| Репозиторий | Статус |
|---|---|
| `Hyperbolic_Field_BloodPlasma_Study` | <!-- claim:s-blood-plasma-status-active-preliminary -->Active Research (предварительно; содержание обновлено 26 марта 2026)<!-- /claim:s-blood-plasma-status-active-preliminary --> |

**Часть экосистемы Advanced Scientific Research Projects (ASRP)**

[![ASRP](https://img.shields.io/badge/ASRP-Research-blue)](https://github.com/AdvancedScientificResearchProjects)
![Язык](https://img.shields.io/badge/Язык-EN%2FRU-brightgreen)
![Статус](https://img.shields.io/badge/Статус-Активно-green)
<!-- badges -->
![Donors](https://img.shields.io/badge/%D0%B4%D0%BE%D0%BD%D0%BE%D1%80%D0%BE%D0%B2-7-1f6feb?style=flat-square)
![Photographs](https://img.shields.io/badge/%D1%84%D0%BE%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%B9-101-8957e5?style=flat-square)
![Blinded runs](https://img.shields.io/badge/%D1%81%D0%BB%D0%B5%D0%BF%D1%8B%D1%85_%D0%BF%D1%80%D0%BE%D0%B3%D0%BE%D0%BD%D0%BE%D0%B2-10-34d399?style=flat-square)
<!-- /badges -->

[![💛 Поддержать](https://img.shields.io/badge/💛%20Support%20our%20work-asrp.tech%2Fpatrons-FBBF24?style=for-the-badge)](https://asrp.tech/en/patrons)

> **Если эта работа вам полезна, поддержите нас.** 7 уровней меценатства: от Главного Филантропа до Индивидуального Вкладчика.
>
> **Поддержать:** <https://asrp.tech/en/patrons><br>
> **Инвестиционные запросы:** _в ожидании, URL будет добавлен при появлении_

</div>

> Это публичный исследовательский репозиторий. Результаты предварительные и порождают гипотезы. Патентная заявка — притязание в области интеллектуальной собственности, а не подтверждение этого исследования.

## Коротко

- **Что это.** <!-- claim:s-blood-plasma-pilot-design -->Поисковый пилот: плазма <!--n:donors_ru-->7 доноров<!--/n-->, разделённая на контроль без обработки и две настройки излучателя гиперболического поля (канал 19, метка «ускорение времени»; канал 21, метка «замедление времени»), сфотографированная телефоном.<!-- /claim:s-blood-plasma-pilot-design --> <!--n:photos-->101<!--/n--> фотографию оценивают компьютерное зрение, модели зрения и LLM-провайдеры с видением.
- **Что есть.** <!-- claim:s-blood-plasma-dataset-inventory -->Настоящий согласованный набор данных: <!--n:photos-->101<!--/n--> фотографий, <!--n:pdfs_ru-->11 протоколов<!--/n--> в PDF, <!--n:result_files_ru-->47 файлов<!--/n--> результатов LLM<!-- /claim:s-blood-plasma-dataset-inventory -->, <!--n:ml_result_files_ru-->102 файла<!--/n--> ML-выходов по фото, около <!--n:scripts_lines-->7290<!--/n--> строк кода анализа, четыре датированных отчёта.
- **Что показано.** <!-- claim:f-blinded-llm-and-cv-ml-gemini-comp-blinded-57-9 -->Лучший слепой прогон LLM выбрал канал 19 в <!--n:gemini_ch19-->11<!--/n--> из <!--n:triplets_ru-->19 триплетов<!--/n--> (<!--n:gemini_pct-->57.9<!--/n-->%)<!-- /claim:f-blinded-llm-and-cv-ml-gemini-comp-blinded-57-9 -->, но буква B всегда канал 19, а точное одностороннее p равно <!--n:gemini_p_exact-->0.024<!--/n-->; <!-- claim:s-blood-plasma-others-at-or-below-chance -->остальные провайдеры на уровне случайности или ниже<!-- /claim:s-blood-plasma-others-at-or-below-chance -->; <!-- claim:f-blinded-llm-and-cv-ml-dino-probe-not-significant -->ни одна модель CV не достигает p ниже 0.05. Авторы называют лучший результат CV «наводящим, но неубедительным».<!-- /claim:f-blinded-llm-and-cv-ml-dino-probe-not-significant -->
- **Что не установлено.** <!-- claim:f-design-protocol-prereg-null-no-coagulation-measurement -->В репозитории нет измерений времени свёртывания, фибриногена, D-димера, PT и APTT.<!-- /claim:f-design-protocol-prereg-null-no-coagulation-measurement --> <!-- claim:s-blood-plasma-previous-readme-overclaim -->Прежний README называл p = 0.027 «значимым» и сигнал «воспроизводимым»; собственные отчёты репозитория этого не подтверждают.<!-- /claim:s-blood-plasma-previous-readme-overclaim --> <!-- claim:f-design-protocol-prereg-null-no-emitter-specification -->Спецификации излучателей нет.<!-- /claim:f-design-protocol-prereg-null-no-emitter-specification -->
- **ИС.** Патентная связь — <!-- claim:s-blood-plasma-patent-filed-not-granted -->заявка KZ 2025/1095.1, подана и не выдана; репозиторий не называет заявителей.<!-- /claim:s-blood-plasma-patent-filed-not-granted -->
- **С чего начать.** [Свидетельства](guide/EVIDENCE.ru.md) (заявлено и показано, с источниками), затем [Результаты](guide/RESULTS.ru.md).
- **Что открыто.** <!-- claim:s-blood-plasma-open-items -->Расходящиеся документы протокола, непроверенный сдвиг часов и публикация, статус которой репозиторий не фиксирует<!-- /claim:s-blood-plasma-open-items -->: см. [Открытые вопросы](guide/OPEN.ru.md).

## Быстрая навигация

| &nbsp;&nbsp;Иконка&nbsp;&nbsp; | Раздел | Что внутри |
|:---:|---|---|
| <img src="guide/assets/icons/study.svg" width="44" alt="иконка исследования"> | **[Исследование](guide/STUDY.ru.md)** | что такое пилот, гипотеза, дизайн и протокол, ID образцов |
| <img src="guide/assets/icons/data.svg" width="44" alt="иконка данных"> | **[Данные и фотографии](guide/DATA.ru.md)** | <!--n:photos-->101<!--/n--> фотографий, съёмка, категории, объём данных |
| <img src="guide/assets/icons/methods.svg" width="44" alt="иконка методов"> | **[Методы анализа](guide/METHODS.ru.md)** | читатели CV, zero-shot и LLM, слепота, датированные отчёты |
| <img src="guide/assets/icons/results.svg" width="44" alt="иконка результатов"> | **[Результаты](guide/RESULTS.ru.md)** | прежние таблицы, затем пересчитанные слепые подсчёты |
| <img src="guide/assets/icons/figures.svg" width="44" alt="иконка рисунков"> | **[Галерея рисунков](guide/FIGURES.ru.md)** | все диаграммы и схемы репозитория с папкой-источником |
| <img src="guide/assets/icons/evidence.svg" width="44" alt="иконка свидетельств"> | **[Свидетельства](guide/EVIDENCE.ru.md)** | заявлено и показано, у каждой строки путь к источнику |
| <img src="guide/assets/icons/publications.svg" width="44" alt="иконка публикаций"> | **[Патент, регистрация, публикация](guide/PUBLICATIONS.ru.md)** | заявка KZ, регистрация OSF, план статьи |
| <img src="guide/assets/icons/ecosystem.svg" width="44" alt="иконка экосистемы"> | **[Команда, задачи, экосистема](guide/ECOSYSTEM.ru.md)** | команда, таблица задач, соседние исследования |
| <img src="guide/assets/icons/navigation.svg" width="44" alt="иконка навигации"> | **[Навигация и структура](guide/NAVIGATION.ru.md)** | где что лежит, маршруты чтения, дерево папок |
| <img src="guide/assets/icons/open.svg" width="44" alt="иконка вопросов"> | **[Открытые вопросы](guide/OPEN.ru.md)** | что расходится, что не проверено |
| <img src="guide/assets/icons/ethics.svg" width="44" alt="иконка этики"> | **[Этика, поддержка, контакты](guide/ETHICS.ru.md)** | данные доноров, классификация, корпоративный контакт |

Полный список: [указатель гида](guide/README.ru.md).

**На этой странице:** [Что за исследование](#что-за-исследование) · [Дизайн и протокол](#дизайн-и-протокол) · [Данные и фотографии](#данные-и-фотографии) · [Методы анализа](#методы-анализа-и-отчёты) · [Результаты](#результаты-и-как-их-читать) · [Заявлено и показано](#заявлено-и-показано) · [Патент и регистрация](#публикации-патент-и-регистрация) · [Команда](#команда-исследования) · [Задачи](#текущие-задачи) · [Экосистема](#экосистема-asrp) · [Структура](#навигация-и-структура) · [Открытые вопросы](#открытые-вопросы) · [Этика](#этика-и-безопасность) · [Контакты](#контакты) · [Лицензия](#оговорка-и-лицензия)

---

## Что за исследование

<!-- excerpt STUDY 0 -->
Репозиторий документирует **небольшой поисковый пилот** о влиянии излучателей гиперболического поля на плазму крови. <!-- claim:s-blood-plasma-study-definition-channels -->Плазма <!--n:donors_ru-->7 доноров<!--/n--> делится на контроль без обработки и два образца, помещённых на излучатели с настройками «канал 19» и «канал 21».<!-- /claim:s-blood-plasma-study-definition-channels --> <!-- claim:f-design-protocol-prereg-null-no-emitter-specification -->Названия каналов — только метки: репозиторий называет канал 19 «ускорением времени», а канал 21 «замедлением времени» и нигде не приводит частоту, мощность или геометрию излучателей.<!-- /claim:f-design-protocol-prereg-null-no-emitter-specification --> <!-- claim:s-blood-plasma-method-phone-led-photos -->После экспозиции пробирки фотографируют телефоном на светодиодной панели, а <!--n:photos-->101<!--/n--> фотографий оценивают компьютерное зрение, модели зрения и LLM-провайдеры с видением.<!-- /claim:s-blood-plasma-method-phone-led-photos -->

Гипотеза протокола (задача 1): воздействие гиперболического поля влияет на динамику свёртывания плазмы через временну́ю модуляцию: быстрый сгусток с последующим лизисом на канале 19, отложенный, но плотный сгусток на канале 21.<!-- /claim:f-design-protocol-prereg-hypothesis-temporal-modulation,f-issues-protocol-and-publication-primary-hypothesis-temporal-modulation --> <!-- claim:f-design-protocol-prereg-patent-first-biological-test -->Исследование названо первым биологическим испытанием излучателей из патентной заявки и плазменной ветвью программы 2026-2027 по гиперболическим полям<!-- /claim:f-design-protocol-prereg-patent-first-biological-test --> (см. [Публикации, патент, регистрация](guide/PUBLICATIONS.ru.md)).

**Чем оно не является.** Во всём репозитории нет ни одного измерения времени свёртывания, фибриногена, D-димера, PT или APTT. Всё ниже фотографий вычислено по картинкам. Собственный отчёт авторов по компьютерному зрению называет лучший результат «наводящим, но неубедительным» (suggestive but inconclusive). <!-- claim:f-design-protocol-prereg-def-exploratory-pilot -->Исследование нужно читать как порождающее гипотезы, а не как доказательство влияния поля на свёртывание<!-- /claim:f-design-protocol-prereg-def-exploratory-pilot --> (см. [Свидетельства](guide/EVIDENCE.ru.md)).

*Репозиторий · Статус*

- `Hyperbolic_Field_BloodPlasma_Study`<br>Active Research (заявлено самим репозиторием; содержание обновлено 26 марта 2026)

**Организация:** Advanced Scientific Research Projects (ASRP), часть экосистемы ASRP. Репозиторий публичный.
<!-- /excerpt -->

Полная страница: [Исследование](guide/STUDY.ru.md)

---

## Дизайн и протокол

<!-- excerpt STUDY 1 -->
<div align="center">
<a href="guide/assets/diagrams/study-design.ru.svg"><picture><source media="(max-width: 600px)" srcset="guide/assets/diagrams/study-design-mobile.ru.svg"><img src="guide/assets/diagrams/study-design.ru.svg" width="100%" alt="Поток слева направо: доноры, три условия (контроль, канал 19, канал 21), фотографии, три вида читателей (классический CV отвергнут самим репозиторием, CV и zero-shot модели слабо, LLM-провайдеры частично); блок перечисляет, чего нет в репозитории: времени свёртывания, биохимии, спецификации излучателей"></picture></a>

<details><summary>Описание рисунка</summary>

Поток слева направо. 7 доноров дают плазму. Плазма каждого донора делится на три условия: контроль без воздействия, канал 19 (метка: ускорение времени) и канал 21 (метка: замедление времени); экспозиция около часа. Пробирки фотографируют телефоном на светодиодной панели: 101 фотографий. Фотографии оценивают три вида читателей: классическое компьютерное зрение, модели зрения и zero-shot, и LLM-провайдеры с видением, вслепую и без слепоты (10 слепых прогонов, 4 провайдера). Измерений времени свёртывания и биохимии в репозитории нет.

</details>
</div>

Резюме протокола (`original_research/reports/experiment_protocol_ru.md`) сообщает:

- <!--n:donors_ru-->7 доноров<!--/n-->; <!-- claim:f-design-protocol-prereg-method-centrifuge-2000rpm-5min -->кровь центрифугируют (2000 об/мин, 5 мин) и отделяют плазму.<!-- /claim:f-design-protocol-prereg-method-centrifuge-2000rpm-5min -->
- Плазму из 4 пробирок объединяют и делят на 4 образца: 2 контрольных (не облучались, стояли в 1,5 м от излучателей), 1 образец в излучателе канала 19, 1 образец в излучателе канала 21.<!-- /claim:f-design-protocol-prereg-method-four-samples-split -->
- Облучение около 1 ч 12 мин на донора; объём 1 мл на образец (в некоторых случаях 1,5 мл); температура 17°C постоянно (система умного дома).<!-- /claim:f-design-protocol-prereg-method-exposure-conditions -->
- Съёмка: <!-- claim:f-design-protocol-prereg-method-photography-setup -->камера смартфона (HEIC, конвертация в JPG), подсветка снизу (светодиодная панель)<!-- /claim:f-design-protocol-prereg-method-photography-setup -->, стеклянные пробирки, искусственное освещение.
- Лабораторную работу (забор крови, центрифугирование, оборудование) относят к внешнему специалисту по плазме из независимой лаборатории<!-- /claim:f-design-protocol-prereg-method-external-lab-attribution -->; руководитель исследования автор экспериментальной программы.

**Документы протокола расходятся** по нескольким пунктам (время экспозиции, тип пробирок, режим центрифугирования, антикоагулянт)<!-- /claim:s-blood-plasma-protocols-disagree -->; различия перечислены на странице [Открытые вопросы](guide/OPEN.ru.md), здесь ни одно не разрешено. <!-- claim:s-blood-plasma-prereg-design -->Предрегистрированный дизайн (OSF): смешанный дизайн между донорами и внутри доноров, 5-10 доноров и 30-60 аликвот, первичные исходы время образования сгустка и скорость его деградации, ANOVA с двусторонним p ниже .05 и сравнениями Tukey-Kramer.<!-- /claim:s-blood-plasma-prereg-design --> <!-- claim:f-design-protocol-prereg-null-registered-outcomes-not-measured -->Времена свёртывания никогда не измерялись; их заменяют фотографии.<!-- /claim:f-design-protocol-prereg-null-registered-outcomes-not-measured -->

<a href="guide/assets/diagrams/redraw-overview.ru.svg"><picture><source media="(max-width: 600px)" srcset="guide/assets/diagrams/redraw-overview-mobile.ru.svg"><img src="guide/assets/diagrams/redraw-overview.ru.svg" width="100%" alt="Обзор исследования: доноры, центрифугирование, воздействие на канал 19, канал 21 и контроль, съёмка, ИИ/МЛ и статистика, отчёты"></picture></a>

<details><summary>Описание рисунка</summary>

Блок-схема. Доноры крови, 7 пациентов, затем центрифугирование, затем воздействие гиперболического поля, которое делится на четыре: покадровая съёмка, канал 19 (ускорение времени, только заявлено), канал 21 (замедление времени, только заявлено) и контроль (без воздействия). Съёмка продолжается анализом ИИ/МЛ, статистическим анализом и научными отчётами.

</details>

Исходная схема: <a href="original_research/charts/mermaid/root_1.png"><code>original_research/charts/mermaid/root_1.png</code></a>
<!-- /excerpt -->

Полная страница: [Исследование](guide/STUDY.ru.md#дизайн-и-протокол)

---

## Данные и фотографии

<!-- excerpt DATA 0 stop=^###.Просмотр -->
Набор данных: фотографии пробирок с плазмой (<!--n:photos-->101<!--/n-->) от <!--n:donors_ru-->7 доноров<!--/n-->, отсканированные протоколы в PDF (<!--n:pdfs-->11<!--/n-->) и журналы по донорам.<!-- /claim:f-design-protocol-prereg-obs-dataset-101-photos-7-donors --> <!-- claim:s-blood-plasma-counts-rederived -->Числа заново выведены из файлов `analysis.json` по донорам и из дерева файлов (`tools/facts.py`) и сходятся с цифрами README папки исследования.<!-- /claim:s-blood-plasma-counts-rederived --> Сырой материал чувствителен (см. [Этика](guide/ETHICS.ru.md)): журналы доноров содержат группу крови и поминутные времена, поэтому здесь только агрегаты.

<div align="center">
<a href="guide/assets/diagrams/units.ru.svg"><picture><source media="(max-width: 600px)" srcset="guide/assets/diagrams/units-mobile.ru.svg"><img src="guide/assets/diagrams/units.ru.svg" width="100%" alt="Четыре блока слева направо: доноры, независимая единица, меньше десяти; фотографии, много на донора и не независимы; триплеты для слепой оценки от пяти доноров; слепые прогоны, повторы тех же триплетов у четырёх провайдеров"></picture></a>

<details><summary>Описание рисунка</summary>

Четыре блока со стрелками. 7 доноров. 101 фотографий, они не независимы: один донор даёт много снимков. 19 триплетов для слепой оценки (по одному снимку на условие) от 5 доноров. Вердикты провайдеров: Gemini 19, Perplexity 33, GPT-5 55 и Groq 57 по повторным прогонам тех же триплетов: это повторы, а не новые данные.

</details>
</div>

### Спецификации визуализации

| Параметр | Значение |
|---|---|
| Камера | Камера смартфона с высоким разрешением |
| Разрешение | <!-- claim:f-design-protocol-prereg-method-resolution-4032x3024 -->4032×3024 (12 MP)<!-- /claim:f-design-protocol-prereg-method-resolution-4032x3024 --> |
| Формат | <!-- claim:s-blood-plasma-heic-98 --><!--n:heic-->98<!--/n--> оригиналов HEIC и копии JPG<!-- /claim:s-blood-plasma-heic-98 --> |
| Частота кадров по документам | <!-- claim:s-blood-plasma-timelapse-documented-params -->1 кадр в 5 минут<!-- /claim:s-blood-plasma-timelapse-documented-params --> |
| Длительность по документам | 24-48 часов на образец |
| Всего кадров по документам | ~500-1000 на образец |
| Образцы в сравнении | <!-- claim:s-blood-plasma-triplets-19 -->19 триплетов (5 доноров)<!-- /claim:s-blood-plasma-triplets-19 --> |

**Строки про покадровую съёмку описывают планируемую систему, а не набор данных.** В репозитории лежат <!--n:photos-->101<!--/n--> отдельных снимков, а не серия на 24-48 часов<!-- /claim:f-design-protocol-prereg-null-timelapse-not-in-dataset -->; покадровая съёмка к тому же указана как будущая рекомендация (см. [Открытые вопросы](guide/OPEN.ru.md)).

### Категории фотографий

Прежний README перечислял такие категории <!--n:photos-->101<!--/n--> фотографий:

| Категория | Количество · Описание |
|---|---|
| Размеченные одноканальные | <!-- claim:f-design-protocol-prereg-obs-photo-categories-40-15-34-12 -->40 фото<br>13 контроль, 14 канал 19, 13 канал 21<!-- /claim:f-design-protocol-prereg-obs-photo-categories-40-15-34-12 --> |
| Одноканальные, выведенные из EXIF | 15 фото<br>Один донор, канал выведен по меткам времени камеры |
| Многоканальные сравнения | 34 фото<br>2-6 пробирок на фото, всего 75 пробирок |
| Неклассифицированные | 12 фото<br>Метки протокола нет |

Категории дают в сумме 101 фотографию. <!-- claim:f-design-protocol-prereg-obs-single-channel-67-vs-40 -->Отчёт по CV считает те же снимки как 67 одноканальных и 34 многопробирочных, поэтому число одноканальных зависит от того, включены ли снимки, выведенные из EXIF.<!-- /claim:f-design-protocol-prereg-obs-single-channel-67-vs-40 -->
<!-- /excerpt -->

Полная страница: [Данные и фотографии](guide/DATA.ru.md)

---

## Методы анализа и отчёты

<!-- excerpt METHODS 0 stop=^###.Шкала -->
<!--n:photos-->101<!--/n--> фотографий оценивают три вида читателей. Ни один не измеряет свёртывание напрямую: каждый читает картинку.

1. **Классическое компьютерное зрение.** SAM-2 выделяет область плазмы, а цветовые правила HSV считают «сгустки» (отчёт от 2026-02-25). <!-- claim:f-early-reports-and-planned-work-cv-segment-analysis-rejected-95-false-positive -->Более поздний отчёт самого репозитория отвергает этот детектор: «<!--n:cv_false_pos-->95<!--/n-->%+ false positive rate», стенки стеклянной пробирки приняты за плазму (отчёт от 2026-02-26).<!-- /claim:f-early-reports-and-planned-work-cv-segment-analysis-rejected-95-false-positive -->
2. **Модели CV и zero-shot.** <!-- claim:s-blood-plasma-cv-models-method -->Замороженный DINOv2-large с линейным пробом (leave-one-set-out по <!--n:triplets_ru-->19 триплетов<!--/n-->), SigLIP2, BiomedCLIP и исключённый как не подходящий по распределению MedSigLIP (отчёт от 2026-03-14).<!-- /claim:s-blood-plasma-cv-models-method -->
3. **LLM-провайдеры с видением.** <!-- claim:s-blood-plasma-llm-providers-method -->Фото или триплеты отправляют в GPT-5, Groq Llama 4 Scout, Gemini 2.5 flash-lite, Perplexity sonar-pro и Mistral Pixtral с промптами без слепоты (реальные названия каналов) и слепыми промптами («Sample A/B/C»).<!-- /claim:s-blood-plasma-llm-providers-method --> <!-- claim:s-blood-plasma-claude-unblinded-only -->Claude использовался только в проходе без слепоты от 2026-02-26.<!-- /claim:s-blood-plasma-claude-unblinded-only -->

### Провайдеры анализа (как в прежнем README)

| Провайдер | Модель · Тип анализа · Статус |
|---|---|
| ASRP Science-LLM | SAM-2 + SigLIP2 + DINOv2<br>Computer Vision + ML<br>*Статус:* Завершено |
| Claude Opus 4.6 | Multimodal<br>LLM Vision<br>*Статус:* Завершено |
| Gemini 2.5 Flash | Google<br>LLM Vision<br><!-- claim:s-blood-plasma-table-gemini-p0027 -->*Статус:* Завершено (p=0.027)<!-- /claim:s-blood-plasma-table-gemini-p0027 --> |
| GPT-5 | OpenAI<br>LLM Vision<br>*Статус:* Завершено |
| Perplexity | Perplexity<br>LLM Vision<br>*Статус:* Завершено |
| DINOv2 Linear Probe | Meta<br>Computer Vision<br><!-- claim:s-blood-plasma-table-dino-p015 -->*Статус:* Завершено (p=0.15)<!-- /claim:s-blood-plasma-table-dino-p015 --> |
| BiomedCLIP | Specialized Medical<br>Medical CV<br>*Статус:* <!-- claim:s-blood-plasma-table-biomedclip-chance -->Уровень случайности (36.8%)<!-- /claim:s-blood-plasma-table-biomedclip-chance --> |
| MedSigLIP | Specialized Medical<br>Medical CV<br>*Статус:* Вне распределения |

Прежний README называл провайдерами «8 моделей LLM + CV». <!-- claim:f-blinded-llm-and-cv-ml-providers-count-overstated -->В слепом сравнении фактически участвовали <!--n:blinded_providers-->4<!--/n--> семейства провайдеров в <!--n:blinded_runs-->10<!--/n--> прогонах<!-- /claim:f-blinded-llm-and-cv-ml-providers-count-overstated --> (см. [Результаты](guide/RESULTS.ru.md)); колонка статуса фиксирует, что прогон завершён, а не что его результат есть находка.

### Слепота и чего она не делает

Слепые промпты скрывают названия каналов и контекст эксперимента, а буквы вердиктов после прогона переводятся обратно в каналы. <!-- claim:f-blinded-llm-and-cv-ml-blind-mapping-fixed -->**Порядок меток фиксирован, а не случаен:** A всегда контроль, B всегда канал 19, C всегда канал 21 (`BLIND_MAP` в `original_research/scripts/llm_analysis/data.py`).<!-- /claim:f-blinded-llm-and-cv-ml-blind-mapping-fixed --> Провайдер, склонный к букве B, поэтому выглядит так, будто узнаёт канал 19. <!-- claim:f-blinded-llm-and-cv-ml-resize-bug-512px -->Ранние версии отчёта (1.0-3.0) посчитаны на изображениях, ошибочно уменьшенных до 512×512 пикселей; Mistral остался на этом размере.<!-- /claim:f-blinded-llm-and-cv-ml-resize-bug-512px -->
<!-- /excerpt -->

### Отчёты

<!-- excerpt METHODS 1 stop=^###.Конвейер -->
### Все отчёты

| # | Отчёт · Дата · Статус · Прямая ссылка |
|---|---|
| 1 | <!-- claim:s-blood-plasma-report-protocol -->Протокол эксперимента<br>2026-02<br>*Статус:* Завершено<!-- /claim:s-blood-plasma-report-protocol --><br>*Прямая ссылка:* [EN](original_research/reports/experiment_protocol_en.md) \| [RU](original_research/reports/experiment_protocol_ru.md) |
| 2 | <!-- claim:s-blood-plasma-report-0225 -->Мультипровайдерный AI-анализ изображений<br>2026-02-25<br>*Статус:* Завершено<!-- /claim:s-blood-plasma-report-0225 --><br>*Прямая ссылка:* [EN](original_research/reports/2026-02-25_ai-analysis/report_en.md) \| [RU](original_research/reports/2026-02-25_ai-analysis/report_ru.md) |
| 3 | <!-- claim:s-blood-plasma-report-0226 -->LLM Vision анализ сгустков<br>2026-02-26<br>*Статус:* Завершено<!-- /claim:s-blood-plasma-report-0226 --><br>*Прямая ссылка:* [EN](original_research/reports/2026-02-26_llm-vision-analysis/report_en.md) \| [RU](original_research/reports/2026-02-26_llm-vision-analysis/report_ru.md) |
| 4 | <!-- claim:s-blood-plasma-report-0312 -->Сравнительный анализ LLM<br>2026-03-12<br>*Статус:* Завершено<!-- /claim:s-blood-plasma-report-0312 --><br>*Прямая ссылка:* [EN](original_research/reports/2026-03-12_comparative-llm-analysis/report_en.md) \| [RU](original_research/reports/2026-03-12_comparative-llm-analysis/report_ru.md) |
| 5 | <!-- claim:s-blood-plasma-report-0314 -->Computer Vision + ML анализ<br>2026-03-14<br>*Статус:* Завершено<!-- /claim:s-blood-plasma-report-0314 --><br>*Прямая ссылка:* [EN](original_research/reports/2026-03-14_cv-ml-analysis/report_en.md) \| [RU](original_research/reports/2026-03-14_cv-ml-analysis/report_ru.md) |
| 6 | <!-- claim:s-blood-plasma-report-biochem-in-production -->Интеграция биохимического анализа<br>In Progress<br>*Статус:* In Production<!-- /claim:s-blood-plasma-report-biochem-in-production --><br>*Прямая ссылка:* [Issue #5](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_BloodPlasma_Study/issues/5) |

У отчёта 6 нет файла отчёта: биохимических данных в репозитории нет<!-- /claim:f-claimed-vs-shown-and-ecosystem-audit-biochem-panel-not-done --> (см. [Свидетельства](guide/EVIDENCE.ru.md)).
<!-- /excerpt -->

Полная страница: [Методы анализа](guide/METHODS.ru.md)

---

## Результаты и как их читать

<!-- excerpt RESULTS 1 -->
<div align="center">
<a href="guide/assets/diagrams/blinded-results.ru.svg"><picture><source media="(max-width: 600px)" srcset="guide/assets/diagrams/blinded-results-mobile.ru.svg"><img src="guide/assets/diagrams/blinded-results.ru.svg" width="100%" alt="Горизонтальные столбцы доли слепых вердиктов с каналом 19: Gemini 57.9 процента в одном прогоне, Perplexity 36.4, Groq 33.3, GPT-5 23.6, линия случайности на 33.3 процента"></picture></a>

<details><summary>Описание рисунка</summary>

Горизонтальные столбцы: доля слепых вердиктов, назвавших канал 19 самым свёрнутым образцом, и линия случайности 33.3 процента. Gemini 57.9 процента из 19 вердиктов, один прогон (выше случайности, один прогон). Perplexity 36.4 из 33, Groq 33.3 из 57, GPT-5 23.6 из 55 (на уровне случайности или ниже). Числа пересчитаны по сырым файлам результатов.

</details>
</div>

Слепые вердикты пересчитаны по сырым файлам `results.json` скриптом `tools/facts.py`; <!-- claim:s-blood-plasma-verdicts-recounted -->итоги равны сводной таблице отчёта.<!-- /claim:s-blood-plasma-verdicts-recounted -->

| Провайдер | Прогонов · Вердиктов · Канал 19 · Контроль · Канал 21 · Доля канала 19 |
|---|---|
| Gemini 2.5 flash-lite | <!-- claim:f-blinded-llm-and-cv-ml-gemini-comp-blinded-57-9 --><!--n:gemini_runs-->1<!--/n--><br><!--n:gemini_n-->19<!--/n--><br>*Канал 19:* <!--n:gemini_ch19-->11<!--/n--><br>*Контроль:* <!--n:gemini_ctrl-->5<!--/n--><br>*Канал 21:* <!--n:gemini_ch21-->3<!--/n--><br>*Доля канала 19:* <!--n:gemini_pct-->57.9<!--/n-->%<!-- /claim:f-blinded-llm-and-cv-ml-gemini-comp-blinded-57-9 --> |
| Perplexity sonar-pro | <!--n:perplexity_runs-->3<!--/n--><br><!--n:perplexity_n-->33<!--/n--><br><!-- claim:f-blinded-llm-and-cv-ml-perplexity-comp-blinded-36-4 -->*Канал 19:* <!--n:perplexity_ch19-->12<!--/n--><br>*Контроль:* <!--n:perplexity_ctrl-->8<!--/n--><br>*Канал 21:* <!--n:perplexity_ch21-->13<!--/n--><br>*Доля канала 19:* <!--n:perplexity_pct-->36.4<!--/n-->%<!-- /claim:f-blinded-llm-and-cv-ml-perplexity-comp-blinded-36-4 --> |
| Groq Llama 4 Scout | <!-- claim:f-blinded-llm-and-cv-ml-groq-comp-blinded-chance --><!--n:groq_runs-->3<!--/n--><br><!--n:groq_n-->57<!--/n--><br>*Канал 19:* <!--n:groq_ch19-->19<!--/n--><br>*Контроль:* <!--n:groq_ctrl-->26<!--/n--><br>*Канал 21:* <!--n:groq_ch21-->12<!--/n--><br>*Доля канала 19:* <!--n:groq_pct-->33.3<!--/n-->%<!-- /claim:f-blinded-llm-and-cv-ml-groq-comp-blinded-chance --> |
| GPT-5 | <!-- claim:f-blinded-llm-and-cv-ml-gpt5-comp-blinded-ch21-bias --><!--n:openai_runs-->3<!--/n--><br><!--n:openai_n-->55<!--/n--><br>*Канал 19:* <!--n:openai_ch19-->13<!--/n--><br>*Контроль:* <!--n:openai_ctrl-->13<!--/n--><br>*Канал 21:* <!--n:openai_ch21-->29<!--/n--><br>*Доля канала 19:* <!--n:openai_pct-->23.6<!--/n-->%<!-- /claim:f-blinded-llm-and-cv-ml-gpt5-comp-blinded-ch21-bias --> |

Что из этого следует:

- **Один провайдер выше случайности, и в одном прогоне.** Gemini выбрал канал 19 в <!--n:gemini_ch19-->11<!--/n--> из <!--n:gemini_n-->19<!--/n--> триплетов (<!--n:gemini_pct-->57.9<!--/n-->%). <!-- claim:s-blood-plasma-p-exact-0024 -->Точная односторонняя биномиальная вероятность <!--n:gemini_ch19-->11<!--/n--> и более из <!--n:gemini_n-->19<!--/n--> при 1/3 равна <!--n:gemini_p_exact-->0.024<!--/n--><!-- /claim:s-blood-plasma-p-exact-0024 --> (посчитано здесь; отчёты и прежний README называют 0.027, а скрипта, который это выводит, в репозитории нет). <!-- claim:s-blood-plasma-uncorrected-multiple-testing -->Это один тест из многих, без поправки на множественные сравнения.<!-- /claim:s-blood-plasma-uncorrected-multiple-testing -->
- **Позиция смешана с каналом.** <!-- claim:f-blinded-llm-and-cv-ml-position-confounded-with-channel -->Канал 19 всегда буква B, поэтому <!--n:gemini_ch19-->11<!--/n--> выборов буквы B у Gemini не отличить от предпочтения второй позиции.<!-- /claim:f-blinded-llm-and-cv-ml-position-confounded-with-channel -->
- **Остальные провайдеры на уровне случайности или ниже** (Perplexity <!--n:perplexity_pct-->36.4<!--/n-->%, Groq <!--n:groq_pct-->33.3<!--/n-->%, GPT-5 <!--n:openai_pct-->23.6<!--/n-->% при <!--n:chance_pct-->33.3<!--/n-->%). <!-- claim:f-blinded-llm-and-cv-ml-previous-readme-reproducible-signal -->«Воспроизводимый сигнал на разных моделях» верен, только если эти прогоны не считать.<!-- /claim:f-blinded-llm-and-cv-ml-previous-readme-reproducible-signal -->
- **Ни одна модель CV не достигает p ниже 0.05.** <!-- claim:f-blinded-llm-and-cv-ml-dino-probe-not-significant -->Лучшая, проб DINOv2, даёт <!--n:dino_probe-->47.4<!--/n-->% (9 из <!--n:triplets-->19<!--/n-->, точное p <!--n:dino_probe_p-->0.1462<!--/n--><!-- /claim:f-blinded-llm-and-cv-ml-dino-probe-not-significant -->); авторы называют это «наводящим, но неубедительным». <!-- claim:f-claimed-vs-shown-and-ecosystem-audit-dino-signal-is-tube-context -->Обрезка по плазме снижает результат с <!--n:dino_full-->47.8<!--/n-->% (целое фото) до <!--n:dino_sam-->34.3<!--/n-->%: сигнал в контексте пробирки, а не в жидкости.<!-- /claim:f-claimed-vs-shown-and-ecosystem-audit-dino-signal-is-tube-context -->
- **Промпт имеет значение.** <!-- claim:f-blinded-llm-and-cv-ml-priming-batch-perplexity-0-vs-53 -->На тех же изображениях Perplexity выбирал канал 19 в <!--n:perplexity_unblinded-->0<!--/n-->% вердиктов без слепоты и в <!--n:perplexity_blinded-->53<!--/n-->% слепых.<!-- /claim:f-blinded-llm-and-cv-ml-priming-batch-perplexity-0-vs-53 -->
- **Единица это донор.** <!-- claim:f-design-protocol-prereg-obs-independent-unit-is-donor --><!--n:triplets_ru-->19 триплетов<!--/n--> получены от <!--n:triplet_donors-->5<!--/n--> доноров; повторные прогоны тех же триплетов доноров не добавляют.<!-- /claim:f-design-protocol-prereg-obs-independent-unit-is-donor -->
<!-- /excerpt -->

Полная страница: [Результаты](guide/RESULTS.ru.md) (там сохранены таблицы прежнего README)

---

## Заявлено и показано

<!-- excerpt EVIDENCE 0 -->
<div align="center">
<a href="guide/assets/diagrams/claimed-vs-shown.ru.svg"><picture><source media="(max-width: 600px)" srcset="guide/assets/diagrams/claimed-vs-shown-mobile.ru.svg"><img src="guide/assets/diagrams/claimed-vs-shown.ru.svg" width="100%" alt="Шесть строк: эффект (заявлено подтверждение гипотезы, показано наводящее, но неубедительное, частично), значимость (заявлено p 0.027 значимо, показан один прогон, буква B всегда канал 19, слабо), сгустки (заявлено минус 37 и 42 процента, детектор отвергнут собственным отчётом репозитория), биохимия (заявлен фибриноген, данных нет, нет в репо), патент (заявлена защищённая технология, показана заявка, только заявлено), статья (планировалась на апрель-май 2026, рукописи нет, в планах)"></picture></a>

<details><summary>Описание рисунка</summary>

Шесть строк слева направо: тема, что говорят тексты, что показывают данные и код, слово-состояние. Эффект на свёртывание: README пишет, что гипотеза подтверждена; отчёты называют лучший результат CV наводящим, но неубедительным, p 0.1462 (частично). Значимость: README называет p = 0.027 значимым; один прогон из 19 вердиктов, точное одностороннее p 0.024, позиция смешана с каналом (слабо). Число сгустков: -37 и -42 процента в README; у CV-детектора за ними более 95 процентов ложных срабатываний по собственному отчёту репозитория (отвергнуто). Биохимия: фибриноген r = 0.72 заявлен, данных нет (нет в репо). Патент: README пишет, что технология защищена; это заявка (только заявлено). Статья: планировалась на апрель-май 2026, рукописи нет (в планах).

</details>
</div>

Вывод в одном абзаце: <!-- claim:f-claimed-vs-shown-and-ecosystem-audit-verdict-pilot-weak-analysis -->это **пилот с настоящим набором данных** (<!--n:photos-->101<!--/n--> фотографий от <!--n:donors_ru-->7 доноров<!--/n-->, сохранены, посчитаны и согласованы) и **слабый, в основном отрицательный анализ этих данных**.<!-- /claim:f-claimed-vs-shown-and-ecosystem-audit-verdict-pilot-weak-analysis --> Самое сильное число — один слепой прогон Gemini (<!--n:gemini_ch19-->11<!--/n--> из <!--n:triplets_ru-->19 триплетов<!--/n-->), который не отличить от предпочтения позиции; <!-- claim:s-blood-plasma-cv-at-or-below-chance -->результаты компьютерного зрения на уровне случайности или ниже; а README и документы задач формулируют эффект сильнее, чем отчёты под ними.<!-- /claim:s-blood-plasma-cv-at-or-below-chance --> <!-- claim:s-blood-plasma-no-evidence-either-way -->Ничто здесь не показывает, что поле влияет на свёртывание, и ничто не показывает, что не влияет: эксперимент свёртывание не измерял.<!-- /claim:s-blood-plasma-no-evidence-either-way --> У каждой строки ниже есть файл (и строка), который её поддерживает.
<!-- /excerpt -->

Полная страница: [Свидетельства](guide/EVIDENCE.ru.md)

---

## Публикации, патент и регистрация

<!-- excerpt PUBLICATIONS 0 -->
Исследование названо первым биологическим испытанием излучателей гиперболического поля, описанных в патентной **заявке**: KZ 2025/1095.1, «Фрактальная биомедицинская система» (FBHFS). Заявка — это притязание в области интеллектуальной собственности. Она не является выданным патентом и не подтверждает ни метод, ни результаты этого исследования. Прежний README писал, что исследование «использует технологию, защищённую патентом»; <!-- claim:s-blood-plasma-patent-filed-status -->репозиторий патента и таблица программы в том же README указывают статус «Подан».<!-- /claim:s-blood-plasma-patent-filed-status --> Репозиторий не называет заявителей; заявка не является выданным патентом.

<div align="center">
<a href="guide/assets/diagrams/redraw-patent.ru.svg"><picture><source media="(max-width: 600px)" srcset="guide/assets/diagrams/redraw-patent-mobile.ru.svg"><img src="guide/assets/diagrams/redraw-patent.ru.svg" width="100%" alt="Патентная заявка KZ 2025/1095.1 (не выданный патент) и три исследования, использующие излучатели"></picture></a>

<details><summary>Описание рисунка</summary>

Блок-схема. KZ 2025/1095.1, Фрактальная БСГП, 14 марта 2025 (заявка, не выданный патент), защищает (заявлено) излучатели гиперболических полей, которые используются в трёх исследованиях: исследование кровяной плазмы, исследование кристаллов DAAT и сельскохозяйственное исследование.

</details>

Исходная схема: <a href="original_research/charts/mermaid/root_2.png"><code>original_research/charts/mermaid/root_2.png</code></a>
</div>

- **Репозиторий патента:** [Kazpatent_Fractal_Biomedical_System_Patent](https://github.com/denisbanchenko/Kazpatent_Fractal_Biomedical_System_Patent)
- **Задача патента 6 (связь с исследованиями):** [схема связи](https://github.com/denisbanchenko/Kazpatent_Fractal_Biomedical_System_Patent/issues/6)
- **Задача 9 здесь:** «ПАТЕНТНАЯ ЗАЯВКА: ФРАКТАЛЬНАЯ БИОМЕДИЦИНСКАЯ СИСТЕМА (KZ 2025/1095.1)», <!-- claim:s-blood-plasma-issues-9-critical -->приоритет Critical, открыта<!-- /claim:s-blood-plasma-issues-9-critical --> (см. [Команда, задачи, экосистема](guide/ECOSYSTEM.ru.md)).

Исследование не публикует спецификацию излучателей, поэтому не может служить доказательством в заявке<!-- /claim:f-design-protocol-prereg-patent-no-emitter-spec-in-study -->; репозиторий упоминает патент как сопровождающий нарратив.
<!-- /excerpt -->

### Предварительная регистрация OSF

<!-- excerpt PUBLICATIONS 1 -->
README сообщает, что исследование было предварительно зарегистрировано на OSF до сбора данных<!-- /claim:f-claimed-vs-shown-and-ecosystem-readme-preregistered-before-data --> (текст регистрации в [`OSF_PREREGISTRATION.md`](OSF_PREREGISTRATION.md)).

*Параметр · Значение*

- Проект OSF<br>[osf.io/8q42f](https://osf.io/8q42f)<!-- /claim:s-blood-plasma-osf-project-8q42f -->
- DOI<br><!-- claim:f-design-protocol-prereg-prereg-date-2026-01-25 -->[10.17605/OSF.IO/GWA9E](https://doi.org/10.17605/OSF.IO/GWA9E)<!-- /claim:f-design-protocol-prereg-prereg-date-2026-01-25 -->
- Дата<br>25 января 2026<!-- /claim:s-blood-plasma-prereg-date -->
- Тип<br>Предварительная регистрация OSF
- Название<br>Хроно-регуляторная и биохрональная терапия: структура темпоральной регуляции в физиологии человека
- Авторы (README)<br>Овсянникова, Банченко, Капустин, Савельев, внешний специалист по плазме и др.
- Предрегистрированный дизайн<br><!-- claim:s-blood-plasma-prereg-design-outcomes -->Смешанный дизайн, 5-10 доноров, 30-60 аликвот; первичные исходы время образования сгустка и скорость деградации; аналитики ослеплены<!-- /claim:s-blood-plasma-prereg-design-outcomes -->

Две оговорки. <!-- claim:s-blood-plasma-prereg-not-before-data -->Регистрация датирована 25 января 2026, а как минимум один журнал донора в репозитории датирован раньше, поэтому «до сбора данных» для этого донора не выполняется.<!-- /claim:s-blood-plasma-prereg-not-before-data --> И предрегистрированные первичные исходы (время образования сгустка, скорость деградации) не измерялись; их заменяют фотографии (см. [Свидетельства](guide/EVIDENCE.ru.md)). <!-- claim:f-design-protocol-prereg-review-prereg-title-general-theme -->Название регистрации — общая тема, а не «плазма»; репозиторий нигде не цитирует опубликованную статью под таким названием.<!-- /claim:f-design-protocol-prereg-review-prereg-title-general-theme -->

Существует сопутствующая регистрация исследования дрожжей (OSF osf.io/vxkum); у двух исследований общие каналы 17, 19 и 21<!-- /claim:f-design-protocol-prereg-obs-yeast-companion-shared-channels --> (см. [Команда, задачи, экосистема](guide/ECOSYSTEM.ru.md)). <!-- claim:f-design-protocol-prereg-open-osf-contents-not-verified -->Регистрация — внешняя запись: её содержание здесь не проверялось.<!-- /claim:f-design-protocol-prereg-open-osf-contents-not-verified -->
<!-- /excerpt -->

Полная страница: [Патент, регистрация, публикация](guide/PUBLICATIONS.ru.md)

---

## Команда исследования

<!-- excerpt ECOSYSTEM 0 -->
### Руководство

| # | Имя · Роль · Обязанности · Email |
|---|---|
| 1 | ОВСЯННИКОВА ВАЛЕРИЯ АЛЕКСАНДРОВНА<br>CBE (главный биомедицинский инженер) / руководитель департамента биомедицинских исследований; главный исследователь и руководитель экспериментальных работ; соавтор технологии<br>*Обязанности:* Автор экспериментальной программы и методологии; разработчик исследовательской инфраструктуры и аппаратных установок; исследования полного цикла; физика гиперболических полей<br>*Email:* [valeriaovseannicova@asrp.tech](mailto:valeriaovseannicova@asrp.tech) |
| 2 | БАНЧЕНКО ДЕНИС ЮРЬЕВИЧ<br>CEO ASRP / директор программы; соавтор технологии<br>*Обязанности:* Физика гиперболических полей; системы возбуждения; линзирование и фокусировка; ПО управления<br>*Email:* [info@asrp.tech](mailto:info@asrp.tech) |
| 3 | КАПУСТИН МИХАЙЛО МИХАЙЛОВИЧ<br>CTO / директор департамента информационных технологий и ИИ; соавтор технологии<br>*Обязанности:* ИТ/ИИ инфраструктура; системы данных; техническая платформа; системы управления<br>*Email:* [mykhailokapustin@asrp.tech](mailto:mykhailokapustin@asrp.tech) |
| 4 | ЗМИЕНКО КИРИЛЛ<br>Главный ИИ-инженер<br>*Обязанности:* Анализ нейронными сетями; координация мульти-LLM; специализированные модели зрения<br>*Email:* [kyrylzmiienko@asrp.tech](mailto:kyrylzmiienko@asrp.tech) |
| 5 | ОВСЯННИКОВ АЛЕКСАНДР<br>Главный инженер по аппаратному обеспечению; инженер технологии<br>*Обязанности:* Электрические и силовые системы; системы возбуждения гиперболических излучателей; проектирование силовых компонентов<br>*Email:* [alexandrovsyannikov@asrp.tech](mailto:alexandrovsyannikov@asrp.tech) |

### Коллабораторы

| Имя | Организация · Роль · Email |
|---|---|
| САВЕЛЬЕВ ИВАН | ASRP.science<br>Директор по науке / главный редактор<br>*Email:* не приводится (конфиденциальность) |

Второй коллаборатор, независимый специалист по плазме крови из внешней лаборатории, указан в прежнем README за забор крови и центрифугирование. Имя и личный контакт здесь намеренно не повторяются (см. [Этика и контакты](guide/ETHICS.ru.md)); с этим человеком связываются через ASRP.

Роли приведены по прежнему README. <!-- claim:s-blood-plasma-git-account-18-of-66 -->Репозиторий также фиксирует один аккаунт GitHub с 18 из 66 коммитов<!-- /claim:s-blood-plasma-git-account-18-of-66 -->, который не назван ни в одной таблице команды.
<!-- /excerpt -->

---

## Текущие задачи

<!-- excerpt ECOSYSTEM 1 -->
| Задача # | Название · Статус · Приоритет · Исполнители |
|---|---|
| [#9](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_BloodPlasma_Study/issues/9) | <!-- claim:s-blood-plasma-issue9-open -->ПАТЕНТНАЯ ЗАЯВКА: ФРАКТАЛЬНАЯ БИОМЕДИЦИНСКАЯ СИСТЕМА (KZ 2025/1095.1)<br>Открыто<br>*Приоритет:* Критический<!-- /claim:s-blood-plasma-issue9-open --><br>*Исполнители:* Valeria Ovseannicova, Denis Banchenko, Mykhailo Kapustin |
| [#8](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_BloodPlasma_Study/issues/8) | <!-- claim:s-blood-plasma-issue8-publication-open -->ПОДГОТОВКА НАУЧНОЙ СТАТЬИ<br>Открыто<!-- /claim:s-blood-plasma-issue8-publication-open --><br>*Приоритет:* Высокий<br>*Исполнители:* Ivan Savelyev |
| [#7](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_BloodPlasma_Study/issues/7) | <!-- claim:s-blood-plasma-issue7-blind-open -->ПРОТОКОЛ ОСЛЕПЛЕНИЯ<br>Открыто<!-- /claim:s-blood-plasma-issue7-blind-open --><br>*Приоритет:* Средний<br>*Исполнители:* Kyryl Zmiienko |
| [#6](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_BloodPlasma_Study/issues/6) | <!-- claim:s-blood-plasma-issue6-timelapse-open -->СИСТЕМА ПОКАДРОВОЙ СЪЁМКИ<br>Открыто<!-- /claim:s-blood-plasma-issue6-timelapse-open --><br>*Приоритет:* Средний<br>*Исполнители:* Valeria Ovseannicova, Kyryl Zmiienko |
| [#5](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_BloodPlasma_Study/issues/5) | <!-- claim:s-blood-plasma-issue5-biochem-open -->ИНТЕГРАЦИЯ БИОХИМИЧЕСКОГО АНАЛИЗА<br>Открыто<!-- /claim:s-blood-plasma-issue5-biochem-open --><br>*Приоритет:* Средний<br>*Исполнители:* Valeria Ovseannicova |
| [#4](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_BloodPlasma_Study/issues/4) | <!-- claim:s-blood-plasma-issue4-30-donors -->РАСШИРЕНИЕ БАЗЫ ДОНОРОВ ДО 30 УЧАСТНИКОВ<br>Открыто<!-- /claim:s-blood-plasma-issue4-30-donors --><br>*Приоритет:* Низкий<br>*Исполнители:* Valeria Ovseannicova |
| [#3](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_BloodPlasma_Study/issues/3) | <!-- claim:s-blood-plasma-issue3-protocol-open -->ПРОТОКОЛ КРОВЯНОЙ ПЛАЗМЫ<br>Открыто<!-- /claim:s-blood-plasma-issue3-protocol-open --><br>*Приоритет:* Низкий<br>*Исполнители:* Valeria Ovseannicova |
| [#2](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_BloodPlasma_Study/issues/2) | <!-- claim:s-blood-plasma-issue2-hub-open -->ПРОГРАММА ИССЛЕДОВАНИЙ ГИПЕРБОЛИЧЕСКИХ ПОЛЕЙ ASRP 2026-2027: ГЛАВНЫЙ ХАБ<br>Открыто<!-- /claim:s-blood-plasma-issue2-hub-open --><br>*Приоритет:* Низкий<br>*Исполнители:* Denis Banchenko |
| [#1](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_BloodPlasma_Study/issues/1) | <!-- claim:s-blood-plasma-issue1-protocol-open -->ПРОТОКОЛ ИССЛЕДОВАНИЯ СВЁРТЫВАНИЯ ПЛАЗМЫ КРОВИ ПОД ГИПЕРБОЛИЧЕСКИМИ ПОЛЯМИ<br>Открыто<!-- /claim:s-blood-plasma-issue1-protocol-open --><br>*Приоритет:* Низкий<br>*Исполнители:* Valeria Ovseannicova |

В таблице <!--n:issues_listed-->9<!--/n--> задач. <!-- claim:f-claimed-vs-shown-and-ecosystem-audit-issue-docs-only-6-of-9 -->Документы задач в репозитории есть только для 1, 2, 3, 5, 6 и 8 (<!--n:issue_docs_ru-->6 документов<!--/n--> в `ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/`); задачи 4, 7 и 9 существуют лишь как строки таблицы<!-- /claim:f-claimed-vs-shown-and-ecosystem-audit-issue-docs-only-6-of-9 -->, поэтому список нельзя сверить с GitHub отсюда.
<!-- /excerpt -->

---

## Экосистема ASRP

<!-- excerpt ECOSYSTEM 2 -->
### Связанные исследовательские репозитории

Прежний README утверждает, что все репозитории ниже используют излучатели гиперболического поля, на которые подана патентная заявка KZ 2025/1095.1<!-- /claim:s-blood-plasma-all-repos-patented-emitters --> (заявка, а не выданный патент; см. [Патент, регистрация, публикация](guide/PUBLICATIONS.ru.md)).

| # | Репозиторий · Прямая ссылка · Направление исследования · Статус |
|---|---|
| 1 | Blood Plasma Study<br>[Открыть](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_BloodPlasma_Study)<br>*Направление исследования:* Свёртываемость крови<br>*Статус:* Активно |
| 2 | DAAT Crystal Study<br>[Открыть](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_DAAT_Crystal_Study)<br>*Направление исследования:* Взаимодействие человек-кристалл<br>*Статус:* Активно |
| 3 | Agricultural Study<br>[Открыть](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_Agricultural_Study)<br>*Направление исследования:* Рост растений и грибов<br>*Статус:* Расширяется |
| 4 | Emitter Programs<br>[Открыть](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_Emitter_Programs)<br>*Направление исследования:* ПО управления излучателями<br>*Статус:* Разработка |
| 5 | Saccharomyces cerevisiae Study<br>[Открыть](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_SaccharomycesCerevisiae_Study)<br>*Направление исследования:* Динамика деления дрожжей: сопутствующее исследование, общие каналы CH17/19/21<br>*Статус:* Активно |

Исследования — соседи; код и данные одного не импортируются в другое.<!-- /claim:f-claimed-vs-shown-and-ecosystem-eco-siblings-no-shared-code-or-data --> ПО управления излучателями из репозитория 4 в этот репозиторий не входит.

### Патентные репозитории

| # | Репозиторий · Прямая ссылка · Патент · Статус |
|---|---|
| 1 | Fractal FBHFS Patent<br>[Открыть](https://github.com/denisbanchenko/Kazpatent_Fractal_Biomedical_System_Patent)<br>*Патент:* KZ 2025/1095.1<br>*Статус:* Подан |

Данные и код этого исследования импортированы из более раннего рабочего репозитория<!-- /claim:f-claimed-vs-shown-and-ecosystem-eco-data-imported-from-earlier-repo --> (`HyperbolicField-BloodPlasma-Study`).
<!-- /excerpt -->

Полная страница: [Команда, задачи, экосистема](guide/ECOSYSTEM.ru.md)

---

## Навигация и структура

<!-- excerpt NAVIGATION 0 stop=^###.Быстрые -->
С чего начинать, зависит от вопроса:

*Если нужно · Читать*

- Что за исследование и как оно проводилось<br>[Исследование](guide/STUDY.ru.md), затем `original_research/reports/experiment_protocol_ru.md`
- Выдерживают ли утверждения проверку<br>[Свидетельства](guide/EVIDENCE.ru.md), у каждой строки путь к источнику
- Числа как заявлены и как их читать<br>[Результаты](guide/RESULTS.ru.md)
- Все диаграммы и схемы с их папкой<br>[Галерея рисунков](guide/FIGURES.ru.md)
- Фотографии и подсчёты<br>[Данные и фотографии](guide/DATA.ru.md), затем `original_research/data/`
- Код анализа и четыре датированных отчёта<br>[Методы анализа](guide/METHODS.ru.md), затем `original_research/scripts/` и `original_research/reports/`
- Патент, регистрация, статья<br>[Патент, регистрация, публикация](guide/PUBLICATIONS.ru.md)
- Что не решено<br>[Открытые вопросы](guide/OPEN.ru.md)

В репозитории три части. `original_research/` содержит всё, что дал эксперимент (данные, код, результаты, отчёты, графики). `ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/` — зеркало хаба программы: README программы и документы задач. <!-- claim:s-blood-plasma-mirror-diverges -->Оно не идентично корневому README по байтам (расходящаяся копия, <!--n:mirror_files-->47<!--/n--> файла), поэтому корень и зеркало могут противоречить друг другу.<!-- /claim:s-blood-plasma-mirror-diverges --> `OSF_PREREGISTRATION.md` хранит текст регистрации. <!-- claim:s-blood-plasma-restructure-2026-11-19 -->Главная страница и `guide/` добавлены 2026-11-19; ни один существующий файл не перемещён, не изменён и не удалён, а прежний README сохранён байт в байт<!-- /claim:s-blood-plasma-restructure-2026-11-19 --> в [`archive/`](archive/README_2026-11-19_pre-showcase.md).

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
<!-- /excerpt -->

Полная страница: [Навигация и структура](guide/NAVIGATION.ru.md)

---

## Открытые вопросы

<!-- excerpt OPEN 0 mode=headings -->
- [Документы протокола расходятся](guide/OPEN.ru.md#документы-протокола-расходятся)
- [Ось времени](guide/OPEN.ru.md#ось-времени)
- [Подсчёты и статистика](guide/OPEN.ru.md#подсчёты-и-статистика)
- [Внутри отчётов](guide/OPEN.ru.md#внутри-отчётов)
- [Модели и провайдеры](guide/OPEN.ru.md#модели-и-провайдеры)
- [Вне файлов](guide/OPEN.ru.md#вне-файлов)
- [Не проверено](guide/OPEN.ru.md#не-проверено)
<!-- /excerpt -->

Полная страница: [Открытые вопросы](guide/OPEN.ru.md)

---

## Этика и безопасность

<!-- excerpt ETHICS 0 stop=^###.Утверждения -->
Исследование работает с плазмой крови доноров-людей. В репозитории лежат журналы доноров (группа крови, поминутные времена сессий), отсканированные PDF-протоколы со встроенными фотографиями и метаданные EXIF. <!-- claim:s-blood-plasma-pages-aggregates-only -->**Поэтому на этих страницах только агрегаты:** ни один донор не описан по отдельности<!-- /claim:s-blood-plasma-pages-aggregates-only -->, доноры названы только номерами. <!-- claim:f-claimed-vs-shown-and-ecosystem-audit-consent-screening-not-in-repo -->Информированное согласие и скрининг доноров прописаны в задаче протокола (задача 3), но **документа о согласии в репозитории нет**, а резюме протокола упоминает доноров на антибиотиках<!-- /claim:f-claimed-vs-shown-and-ecosystem-audit-consent-screening-not-in-repo --> (см. [Открытые вопросы](guide/OPEN.ru.md)). Работать с сырым материалом доноров следует по классификации ниже.

### Классификация данных

*Уровень · Доступ · Маркировка · Описание*

- ПУБЛИЧНЫЙ<br>Открытый<br>ЗЕЛЁНЫЙ<br>*Описание:* Общая информация
- ИССЛЕДОВАТЕЛЬСКИЙ<br>Только команда<br>ЖЁЛТЫЙ<br>*Описание:* Исследовательские данные
- ОГРАНИЧЕННЫЙ<br>Основная команда<br>КРАСНЫЙ<br>*Описание:* Конфиденциальный анализ
- ВНУТРЕННИЙ<br>Только директор<br>ЧЁРНЫЙ<br>*Описание:* Только обзор уровня директора

Материалы по донорам (`original_research/data/`) следует считать ОГРАНИЧЕННЫМИ. Репозиторий публичный<!-- /claim:s-blood-plasma-donor-data-restricted -->, поэтому всё, что в нём лежит, видно любому читателю. <!-- claim:s-blood-plasma-donor-data-review-needed -->Нужен просмотр журналов доноров, PDF и данных по фото, а также проверка истории git<!-- /claim:s-blood-plasma-donor-data-review-needed -->; эта реструктуризация не меняла и не удаляла ни одного файла данных.
<!-- /excerpt -->

Полная страница: [Этика, поддержка, контакты](guide/ETHICS.ru.md)

---

## Контакты

<!-- excerpt ETHICS 1 -->
### Корпоративный контакт

*Поле · Значение*

- Организация<br>ТОО "Перспективные Научно-Исследовательские Разработки" / Advanced Scientific Research Projects LLP
- Страна<br>Республика Казахстан
- Веб-сайт<br>[asrp.tech](https://asrp.tech)
- Email<br>info@asrp.tech

### Контакты команды

*Имя · Email · Роль*

- Валерия Овсянникова<br>[valeriaovseannicova@asrp.tech](mailto:valeriaovseannicova@asrp.tech)<br>CBE / руководитель департамента биомедицинских исследований, главный исследователь и руководитель экспериментальных работ
- Денис Банченко<br>[info@asrp.tech](mailto:info@asrp.tech)<br>CEO / программный директор
- Михайло Капустин<br>[mykhailokapustin@asrp.tech](mailto:mykhailokapustin@asrp.tech)<br>CTO / ИТ и ИИ
- Кирилл Змиенко<br>[kyrylzmiienko@asrp.tech](mailto:kyrylzmiienko@asrp.tech)<br>Главный ИИ-инженер
- Иван Савельев<br>не приводится (конфиденциальность)<br>Директор по науке / ASRP.science
- Александр Овсянников<br>[alexandrovsyannikov@asrp.tech](mailto:alexandrovsyannikov@asrp.tech)<br>Главный инженер оборудования

Все адреса выше — адреса корпоративного домена. С внешним коллаборатором связываются через ASRP.
<!-- /excerpt -->

---

## Оговорка и лицензия

**© 2026 Перспективные Научно-Исследовательские Разработки (ПНИР). Все права защищены.**

Этот репозиторий — публичная исследовательская запись. Результаты предварительные, порождают гипотезы и не являются клиническими; патентная заявка — притязание в области интеллектуальной собственности, а не подтверждение. Главная страница и страницы в `guide/` реструктурированы <!--n:as_of-->2026-11-19<!--/n-->; прежний README сохранён байт в байт в [`archive/`](archive/README_2026-11-19_pre-showcase.md).

<div align="center">

---

**Последнее обновление:** 26 марта 2026 (содержание); реструктуризация витрины <!--n:as_of-->2026-11-19<!--/n--><br>
**Статус:** Активное исследование<br>
**Язык документации:** English \| Русский (полностью двуязычная)

---

**АКТИВНОЕ ИССЛЕДОВАНИЕ**

**НАУКА НА ОСНОВЕ ДАННЫХ**

**ДВУЯЗЫЧНАЯ ДОКУМЕНТАЦИЯ**

</div>
