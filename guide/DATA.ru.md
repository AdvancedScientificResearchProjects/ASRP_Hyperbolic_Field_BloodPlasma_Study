**[English](DATA.md) | Русский**

[← Blood Plasma Study](../README.ru.md) · [Указатель гида](README.ru.md)

<div align="center">

# Данные и фотографии

</div>

## Данные и фотографии

Набор данных: фотографии пробирок с плазмой (<!--n:photos-->101<!--/n-->) от <!--n:donors_ru-->7 доноров<!--/n-->, отсканированные протоколы в PDF (<!--n:pdfs-->11<!--/n-->) и журналы по донорам.<!-- /claim:f-design-protocol-prereg-obs-dataset-101-photos-7-donors --> <!-- claim:s-blood-plasma-counts-rederived -->Числа заново выведены из файлов `analysis.json` по донорам и из дерева файлов (`tools/facts.py`) и сходятся с цифрами README папки исследования.<!-- /claim:s-blood-plasma-counts-rederived --> Сырой материал чувствителен (см. [Этика](ETHICS.ru.md)): журналы доноров содержат группу крови и поминутные времена, поэтому здесь только агрегаты.

<div align="center">
<a href="assets/diagrams/units.ru.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/units-mobile.ru.svg"><img src="assets/diagrams/units.ru.svg" width="100%" alt="Четыре блока слева направо: доноры, независимая единица, меньше десяти; фотографии, много на донора и не независимы; триплеты для слепой оценки от пяти доноров; слепые прогоны, повторы тех же триплетов у четырёх провайдеров"></picture></a>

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

**Строки про покадровую съёмку описывают планируемую систему, а не набор данных.** В репозитории лежат <!--n:photos-->101<!--/n--> отдельных снимков, а не серия на 24-48 часов<!-- /claim:f-design-protocol-prereg-null-timelapse-not-in-dataset -->; покадровая съёмка к тому же указана как будущая рекомендация (см. [Открытые вопросы](OPEN.ru.md)).

### Категории фотографий

Прежний README перечислял такие категории <!--n:photos-->101<!--/n--> фотографий:

| Категория | Количество · Описание |
|---|---|
| Размеченные одноканальные | <!-- claim:f-design-protocol-prereg-obs-photo-categories-40-15-34-12 -->40 фото<br>13 контроль, 14 канал 19, 13 канал 21<!-- /claim:f-design-protocol-prereg-obs-photo-categories-40-15-34-12 --> |
| Одноканальные, выведенные из EXIF | 15 фото<br>Один донор, канал выведен по меткам времени камеры |
| Многоканальные сравнения | 34 фото<br>2-6 пробирок на фото, всего 75 пробирок |
| Неклассифицированные | 12 фото<br>Метки протокола нет |

Категории дают в сумме 101 фотографию. <!-- claim:f-design-protocol-prereg-obs-single-channel-67-vs-40 -->Отчёт по CV считает те же снимки как 67 одноканальных и 34 многопробирочных, поэтому число одноканальных зависит от того, включены ли снимки, выведенные из EXIF.<!-- /claim:f-design-protocol-prereg-obs-single-channel-67-vs-40 -->

### Просмотр фотографий

Фотографии лежат по донорам в `original_research/data/patient-XX/photos/` (в `original/` файлы HEIC, в `jpg/` конвертированные копии). Откройте [`original_research/data/`](../original_research/data/); в папке каждого донора также PDF-протоколы, `metadata.json` (EXIF) и журналы `en/` и `ru/`.

Просмотр всех фотографий (анонимные коды доноров и числа):

- [original_research/data/patient-01/photos/](../original_research/data/patient-01/photos/) — <!-- claim:s-blood-plasma-photos-per-donor -->Пациент 01 (13 фото)<!-- /claim:s-blood-plasma-photos-per-donor -->
- [original_research/data/patient-02/photos/](../original_research/data/patient-02/photos/) — Пациент 02 (25 фото)
- [original_research/data/patient-03/photos/](../original_research/data/patient-03/photos/) — Пациент 03 (16 фото)
- [original_research/data/patient-04/photos/](../original_research/data/patient-04/photos/) — Пациент 04 (4 фото)
- [original_research/data/patient-05/photos/](../original_research/data/patient-05/photos/) — Пациент 05 (10 фото)
- [original_research/data/patient-06/photos/](../original_research/data/patient-06/photos/) — Пациент 06 (3 фото)
- [original_research/data/patient-07/photos/](../original_research/data/patient-07/photos/) — Пациент 07 (30 фото)

### Объём данных

*Тип данных · Объём · Расположение*

- Всего фотографий<br><!--n:photos-->101<!--/n--> изображение<br>`original_research/data/patient-XX/photos/`
- PDF-протоколы<br>~637 МБ по прежнему README (<!--n:pdfs_ru-->11 протоколов<!--/n-->; <!-- claim:s-blood-plasma-pdf-volume --><!--n:pdf_mb-->667<!--/n--> МБ в десятичных единицах, около 636 МиБ<!-- /claim:s-blood-plasma-pdf-volume -->)<br>`original_research/data/patient-XX/`
- Ноутбуки Jupyter<br><!--n:notebook_mb-->42.9<!--/n--> МБ<br>`original_research/notebooks/`
- JSON-файлы анализа<br>~1.2 МБ<br>`original_research/data/patient-XX/en/`, `original_research/processed/`
- Файлы результатов LLM<br><!--n:result_files_ru-->47 файлов<!--/n--> в <!--n:result_folders-->48<!--/n--> папках<br>`original_research/results/`
- Выходы ML по фото<br><!--n:ml_result_files_ru-->102 файла<!--/n--><br>`original_research/scripts/cv_analysis/ml_results/`
- Отчёты<br><!--n:reports_dated-->4<!--/n--> датированных отчёта и протокол<br>`original_research/reports/`

PDF-протоколы (по 19,7-93,5 МБ) <!-- claim:s-blood-plasma-git-blobs-tree-size -->лежат обычными блобами Git, не в Git LFS; рабочее дерево около 1,8 ГБ<!-- /claim:s-blood-plasma-git-blobs-tree-size -->. Структура папок: см. [Навигация и структура](NAVIGATION.ru.md).

## Ещё схемы, перерисованные из прежнего README и задач программы

Каждая схема ниже была Mermaid-PNG; она перерисована с тем же содержанием, оригинал остаётся в репозитории.

<div align="center">
<a href="assets/diagrams/redraw-data-photos.ru.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/redraw-data-photos-mobile.ru.svg"><img src="assets/diagrams/redraw-data-photos.ru.svg" width="100%" alt="Круговая диаграмма 101 фотографии по анонимным кодам доноров, Пациент 01-07"></picture></a>

<details><summary>Описание рисунка</summary>

Круговая диаграмма 101 фотографии по анонимным кодам доноров: пациент 01 13, 02 25, 03 16, 04 4, 05 10, 06 3, 07 30 фотографий.

</details>

Исходная схема: <a href="../original_research/charts/mermaid/data_1.png"><code>original_research/charts/mermaid/data_1.png</code></a> · <a href="../ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/charts/mermaid/advdataretry_1.png"><code>ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/charts/mermaid/advdataretry_1.png</code></a>
</div>

<div align="center">
<a href="assets/diagrams/redraw-data-dates.ru.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/redraw-data-dates-mobile.ru.svg"><img src="assets/diagrams/redraw-data-dates.ru.svg" width="100%" alt="Семь дат сбора с числом фотографий по кодам доноров"></picture></a>

<details><summary>Описание рисунка</summary>

Семь блоков со стрелками: 24 янв P01 13 фотографий, 28 янв P02 25, 29 янв P03 16, 30 янв P04 4, 31 янв P05 10, 1 фев P06 3, 7 фев P07 30.

</details>

Исходная схема: <a href="../original_research/charts/mermaid/data_4.png"><code>original_research/charts/mermaid/data_4.png</code></a> · <a href="../ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/charts/mermaid/advdata_2.png"><code>ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/charts/mermaid/advdata_2.png</code></a>
</div>
