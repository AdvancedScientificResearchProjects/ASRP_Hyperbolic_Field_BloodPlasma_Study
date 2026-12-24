**[English](METHODS.md) | Русский**

[← Blood Plasma Study](../README.ru.md) · [Указатель гида](README.ru.md)

<div align="center">

# Методы анализа и отчёты

</div>

## Методы анализа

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

Прежний README называл провайдерами «8 моделей LLM + CV». <!-- claim:f-blinded-llm-and-cv-ml-providers-count-overstated -->В слепом сравнении фактически участвовали <!--n:blinded_providers-->4<!--/n--> семейства провайдеров в <!--n:blinded_runs-->10<!--/n--> прогонах<!-- /claim:f-blinded-llm-and-cv-ml-providers-count-overstated --> (см. [Результаты](RESULTS.ru.md)); колонка статуса фиксирует, что прогон завершён, а не что его результат есть находка.

### Слепота и чего она не делает

Слепые промпты скрывают названия каналов и контекст эксперимента, а буквы вердиктов после прогона переводятся обратно в каналы. <!-- claim:f-blinded-llm-and-cv-ml-blind-mapping-fixed -->**Порядок меток фиксирован, а не случаен:** A всегда контроль, B всегда канал 19, C всегда канал 21 (`BLIND_MAP` в `original_research/scripts/llm_analysis/data.py`).<!-- /claim:f-blinded-llm-and-cv-ml-blind-mapping-fixed --> Провайдер, склонный к букве B, поэтому выглядит так, будто узнаёт канал 19. <!-- claim:f-blinded-llm-and-cv-ml-resize-bug-512px -->Ранние версии отчёта (1.0-3.0) посчитаны на изображениях, ошибочно уменьшенных до 512×512 пикселей; Mistral остался на этом размере.<!-- /claim:f-blinded-llm-and-cv-ml-resize-bug-512px -->

### Шкала стадий свёртывания

| Стадия | Описание |
|---|---|
| none / нет | Нет видимого свёртывания: прозрачная или однородная плазма |
| early_fibrin / ранний фибрин | Начальное образование фибрина: слабые нити, плёнки или помутнение |
| partial_clot / частичный сгусток | Определённая масса сгустка, не полностью консолидирована |
| full_coagulation / полная коагуляция | Большой, плотный, хорошо сформированный сгусток, занимающий значительный объём |
| lysis / лизис | Разложение сгустка: потрескавшаяся, фрагментированная или растворяющаяся сеть фибрина |

### Использованные ML-модели

| Модель | Разработчик · Тип · Назначение |
|---|---|
| SAM-2 | Meta<br>Сегментация<br>*Назначение:* Сегментация сгустков |
| SigLIP2-base | Google<br>Классификация zero-shot<br>*Назначение:* Классификация стадий свёртывания |
| DINOv2-small | <!-- claim:s-blood-plasma-dinov2-small-listed -->Meta<br>Эмбеддинги изображений<br>*Назначение:* Извлечение признаков<!-- /claim:s-blood-plasma-dinov2-small-listed --> |
| Claude Opus 4.6 | <!-- claim:s-blood-plasma-claude-opus-direct-vision -->Anthropic<br>Мультимодальная LLM<br>*Назначение:* Прямой визуальный анализ<!-- /claim:s-blood-plasma-claude-opus-direct-vision --> |

## Отчёты

### Все отчёты

| # | Отчёт · Дата · Статус · Прямая ссылка |
|---|---|
| 1 | <!-- claim:s-blood-plasma-report-protocol -->Протокол эксперимента<br>2026-02<br>*Статус:* Завершено<!-- /claim:s-blood-plasma-report-protocol --><br>*Прямая ссылка:* [EN](../original_research/reports/experiment_protocol_en.md) \| [RU](../original_research/reports/experiment_protocol_ru.md) |
| 2 | <!-- claim:s-blood-plasma-report-0225 -->Мультипровайдерный AI-анализ изображений<br>2026-02-25<br>*Статус:* Завершено<!-- /claim:s-blood-plasma-report-0225 --><br>*Прямая ссылка:* [EN](../original_research/reports/2026-02-25_ai-analysis/report_en.md) \| [RU](../original_research/reports/2026-02-25_ai-analysis/report_ru.md) |
| 3 | <!-- claim:s-blood-plasma-report-0226 -->LLM Vision анализ сгустков<br>2026-02-26<br>*Статус:* Завершено<!-- /claim:s-blood-plasma-report-0226 --><br>*Прямая ссылка:* [EN](../original_research/reports/2026-02-26_llm-vision-analysis/report_en.md) \| [RU](../original_research/reports/2026-02-26_llm-vision-analysis/report_ru.md) |
| 4 | <!-- claim:s-blood-plasma-report-0312 -->Сравнительный анализ LLM<br>2026-03-12<br>*Статус:* Завершено<!-- /claim:s-blood-plasma-report-0312 --><br>*Прямая ссылка:* [EN](../original_research/reports/2026-03-12_comparative-llm-analysis/report_en.md) \| [RU](../original_research/reports/2026-03-12_comparative-llm-analysis/report_ru.md) |
| 5 | <!-- claim:s-blood-plasma-report-0314 -->Computer Vision + ML анализ<br>2026-03-14<br>*Статус:* Завершено<!-- /claim:s-blood-plasma-report-0314 --><br>*Прямая ссылка:* [EN](../original_research/reports/2026-03-14_cv-ml-analysis/report_en.md) \| [RU](../original_research/reports/2026-03-14_cv-ml-analysis/report_ru.md) |
| 6 | <!-- claim:s-blood-plasma-report-biochem-in-production -->Интеграция биохимического анализа<br>In Progress<br>*Статус:* In Production<!-- /claim:s-blood-plasma-report-biochem-in-production --><br>*Прямая ссылка:* [Issue #5](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_BloodPlasma_Study/issues/5) |

У отчёта 6 нет файла отчёта: биохимических данных в репозитории нет<!-- /claim:f-claimed-vs-shown-and-ecosystem-audit-biochem-panel-not-done --> (см. [Свидетельства](EVIDENCE.ru.md)).

### Конвейер анализа

<div align="center">
<a href="assets/diagrams/redraw-pipeline.ru.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/redraw-pipeline-mobile.ru.svg"><img src="assets/diagrams/redraw-pipeline.ru.svg" width="100%" alt="Конвейер анализа: сырые изображения, предобработка, этапы CV и LLM, сравнение, статистика, итоговые отчёты"></picture></a>

<details><summary>Описание рисунка</summary>

Блок-схема. Сырые изображения, затем предобработка, которая делится на этап 1 CV-анализ (SAM-2, SigLIP2, DINOv2) и этап 2 LLM-зрение (Claude Opus 4.6). Оба ведут к этапу 3 сравнительная кросс-валидация, затем этап 4 статистический (ANOVA, t-тесты, p-значения), затем итоговые отчёты.

</details>

Исходная схема: <a href="../original_research/charts/mermaid/root_5.png"><code>original_research/charts/mermaid/root_5.png</code></a>
</div>

### Схемы протокола и покадровой съёмки

Прежний README иллюстрировал протокол и систему съёмки двумя схемами Mermaid. Здесь они перерисованы в общем стиле с теми же блоками и подписями; исходные PNG остаются в репозитории.

<div align="center">
<a href="assets/diagrams/redraw-protocol.ru.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/redraw-protocol-mobile.ru.svg"><img src="assets/diagrams/redraw-protocol.ru.svg" width="100%" alt="Протокол эксперимента: забор крови, центрифугирование, отбор плазмы, облучение, съёмка, анализ, отчёты"></picture></a>

<details><summary>Описание рисунка</summary>

Блок-схема. Забор крови, 4 пробирки на донора; центрифугирование, 2000 об/мин 5 минут; отбор плазмы, перераспределение по образцам; облучение, около 1 часа 12 минут, которое делится на фотографирование (до, во время, после), канал 19 ускорение, канал 21 замедление и контроль без воздействия. Съёмка продолжается анализом ИИ/МЛ (несколько провайдеров), статистикой (ANOVA, t-тесты) и отчётами (научные статьи). Протокольные документы репозитория расходятся по времени облучения, типу пробирок и режиму центрифугирования.

</details>

Исходная схема: <a href="../original_research/charts/mermaid/root_6.png"><code>original_research/charts/mermaid/root_6.png</code></a>
<a href="assets/diagrams/redraw-timelapse.ru.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/redraw-timelapse-mobile.ru.svg"><img src="assets/diagrams/redraw-timelapse.ru.svg" width="100%" alt="Планируемая система покадровой съёмки: образцы плазмы, камера, кадр раз в пять минут, предобработка, анализ LLM и CV, сравнение"></picture></a>

<details><summary>Описание рисунка</summary>

Блок-схема слева направо. Образцы плазмы, затем камера 4K, затем съёмка кадров, затем предобработка, которая делится на анализ LLM и анализ CV, оба заканчиваются сравнением. Это описание планируемой системы; набор данных остаётся отдельными снимками.

</details>

Исходная схема: <a href="../original_research/charts/mermaid/root_4.png"><code>original_research/charts/mermaid/root_4.png</code></a>
</div>

### Ссылки

Код лежит в `original_research/scripts/` (<!--n:scripts_py-->22<!--/n--> файла Python, <!-- claim:s-blood-plasma-code-volume -->около <!--n:scripts_lines-->7290<!--/n--> строк<!-- /claim:s-blood-plasma-code-volume -->): `llm_analysis/` (providers, prompts, imaging, data, parsing, run_batch, run_comparative, run_multi_tube, run_single) и `cv_analysis/` (segment, ml_models, скрипты запуска, выходы по фото). <!-- claim:s-blood-plasma-no-script-for-p-values -->Ни один скрипт не считает p-значения из отчётов; они есть только в тексте отчётов.<!-- /claim:s-blood-plasma-no-script-for-p-values -->

## Ещё схемы, перерисованные из прежнего README и задач программы

Каждая схема ниже была Mermaid-PNG; она перерисована с тем же содержанием, оригинал остаётся в репозитории.

<div align="center">
<a href="assets/diagrams/redraw-donor-flow.ru.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/redraw-donor-flow-mobile.ru.svg"><img src="assets/diagrams/redraw-donor-flow.ru.svg" width="100%" alt="Протокол по плазме крови в одиннадцать шагов"></picture></a>

<details><summary>Описание рисунка</summary>

Одиннадцать шагов по порядку: набор доноров, забор крови, разделение плазмы, подготовка триплетов, воздействие гиперболического поля, покадровая съёмка (в планах), анализ свёртываемости, биохимические маркеры (нет в репо), анализ LLM/CV, статистика, финальный отчёт.

</details>

Исходная схема: <a href="../ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/charts/mermaid/issue_3_1.png"><code>ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/charts/mermaid/issue_3_1.png</code></a>
</div>

<div align="center">
<a href="assets/diagrams/redraw-biochem.ru.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/redraw-biochem-mobile.ru.svg"><img src="assets/diagrams/redraw-biochem.ru.svg" width="100%" alt="Схема интеграции биохимии, биохимической ветви в репозитории нет"></picture></a>

<details><summary>Описание рисунка</summary>

Плазма ведёт к свёртываемости и к биохимии (нет в репо); обе ведут к анализу изображений, затем корреляция LLM/CV, затем статистика, затем отчёт.

</details>

Исходная схема: <a href="../ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/charts/mermaid/issue_5_1.png"><code>ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/charts/mermaid/issue_5_1.png</code></a>
</div>

<div align="center">
<a href="assets/diagrams/redraw-issue6-imaging.ru.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/redraw-issue6-imaging-mobile.ru.svg"><img src="assets/diagrams/redraw-issue6-imaging.ru.svg" width="100%" alt="Планируемая схема покадровой съёмки из задачи 6"></picture></a>

<details><summary>Описание рисунка</summary>

Блок-схема слева направо. Образцы плазмы, затем камера, затем съёмка кадров, затем предобработка, которая делится на анализ LLM и анализ CV, оба заканчиваются сравнением. Это описание планируемой системы; набор данных остаётся отдельными снимками.

</details>

Исходная схема: <a href="../ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/charts/mermaid/issue_6_1.png"><code>ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/charts/mermaid/issue_6_1.png</code></a>
</div>
