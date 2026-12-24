**[English](RESULTS.md) | Русский**

[← Blood Plasma Study](../README.ru.md) · [Указатель гида](README.ru.md)

<div align="center">

# Результаты как заявлены и как их читать

</div>

## Результаты как заявлены

Этот раздел сохраняет таблицы результатов прежнего README. Это **то, что говорил README**, а не находки, подтверждённые репозиторием: следующий раздел и [Свидетельства](EVIDENCE.ru.md) показывают, что выдерживает проверку собственными отчётами репозитория.

### Ключевые метрики

| Метрика | Значение · Статус в прежнем README |
|---|---|
| Доноры | 7 пациентов<br>Завершено |
| Всего фотографий | 101 изображение<br>Завершено |
| Образцы | 40+ одноканальных<br>Завершено |
| Длительность облучения | ~1ч 12мин на пациента<br>Завершено |
| Температура | 17°C постоянно<br>Monitored |
| ИИ-провайдеры | 8 моделей LLM + CV<br>Завершено |
| Статистическая значимость | p = 0.027 (Gemini)<br>Значимо |

### Валидация гипотезы

<div align="center">
<a href="assets/diagrams/redraw-dates.ru.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/redraw-dates-mobile.ru.svg"><img src="assets/diagrams/redraw-dates.ru.svg" width="100%" alt="Семь дат сбора по донорам, с 2026-01-24 по 2026-02-07, и четыре датированных отчёта, с 2026-02-25 по 2026-03-14"></picture></a>

<details><summary>Описание рисунка</summary>

Два ряда датированных блоков со стрелками. Сборы по донорам: пациент 01 24.01.2026, 02 28.01, 03 29.01, 04 30.01, 05 31.01, 06 01.02, 07 07.02. Затем четыре отчёта: анализ ИИ 25.02.2026, LLM-зрение 26.02.2026, сравнительный 12.03.2026, анализ CV/МЛ 14.03.2026.

</details>

Исходная схема: <a href="../original_research/charts/mermaid/root_3.png"><code>original_research/charts/mermaid/root_3.png</code></a>
</div>

### Сравнительные результаты

<a href="../original_research/charts/photos_by_patient.png"><img src="../original_research/charts/photos_by_patient.png" width="60%" alt="Круговая диаграмма 101 фотографии по анонимным кодам доноров, Пациент 01 - Пациент 07: 13, 25, 16, 4, 10, 3 и 30 процентов"></a>

Фотографии по кодам доноров (101 фотография; только анонимные коды и доли, без имён). Показано как в прежнем README: доноры не независимые единицы, а доли описывают объём выборки, а не результат.

<div align="center">
<a href="../original_research/charts/comparative_results.png"><img src="../original_research/charts/comparative_results.png" width="100%" alt="График сравнительных результатов из прежнего README: контроль, канал 19 и канал 21"></a>
<a href="../original_research/charts/channel_effects.png"><img src="../original_research/charts/channel_effects.png" width="100%" alt="График эффектов каналов из прежнего README"></a>
</div>

| Параметр | Контроль · Канал 19 (ускорение) · Канал 21 (замедление) |
|---|---|
| Фото со сгустками | <!-- claim:f-claimed-vs-shown-and-ecosystem-readme-photos-with-clots-rate -->62-65%<br>71-78%<br>*Канал 21 (замедление):* 41-54%<!-- /claim:f-claimed-vs-shown-and-ecosystem-readme-photos-with-clots-rate --> |
| Количество сгустков (среднее) | 8.92<br><!-- claim:f-claimed-vs-shown-and-ecosystem-readme-clot-count-minus-37 -->5.64 **(−37%)**<!-- /claim:f-claimed-vs-shown-and-ecosystem-readme-clot-count-minus-37 --><br>*Канал 21 (замедление):* 8.69 (−3%) |
| Общая площадь сгустков | 0.90%<br><!-- claim:f-claimed-vs-shown-and-ecosystem-readme-clot-area-minus-42 -->0.52% **(−42%)**<!-- /claim:f-claimed-vs-shown-and-ecosystem-readme-clot-area-minus-42 --><br>*Канал 21 (замедление):* 0.58% (−35%) |
| Случаи лизиса | 0<br>**1 (единственный канал)**<br>*Канал 21 (замедление):* 0 |
| Контраст GLCM | <!-- claim:f-claimed-vs-shown-and-ecosystem-readme-glcm-contrast-plus-28 -->4.12<br>5.26 **(+28%)**<!-- /claim:f-claimed-vs-shown-and-ecosystem-readme-glcm-contrast-plus-28 --><br>*Канал 21 (замедление):* 4.16 (+1%) |
| Плотность краёв | 0.0016<br>0.0012 (−25%)<br>*Канал 21 (замедление):* <!-- claim:f-claimed-vs-shown-and-ecosystem-readme-edge-density-ch21-plus-113 -->0.0034 **(+113%)**<!-- /claim:f-claimed-vs-shown-and-ecosystem-readme-edge-density-ch21-plus-113 --> |

Эти числа взяты из первого отчёта (CV и ML). Его детектор сгустков тот самый, который репозиторий позже сам отвергает (<!--n:cv_false_pos-->95<!--/n-->%+ ложных срабатываний, стенки стекла приняты за плазму). Единственный случай лизиса — одна фотография из <!--n:photos-->101<!--/n-->.

### Ключевые выводы (прежний README)

| Канал | Эффект · Интерпретация |
|---|---|
| Канал 19 | <!-- claim:f-claimed-vs-shown-and-ecosystem-readme-ch19-older-accelerated -->На 37% меньше сгустков, на 42% меньше площадь, ЕДИНСТВЕННЫЙ канал с лизисом<br>Образцы выглядят «СТАРШЕ»: ускоренный жизненный цикл свёртывания<!-- /claim:f-claimed-vs-shown-and-ecosystem-readme-ch19-older-accelerated --> |
| Канал 21 | <!-- claim:f-claimed-vs-shown-and-ecosystem-readme-ch21-younger-delayed -->41% доля сгустков против 65% в контроле, плотное образование<br>Образцы выглядят «МОЛОЖЕ»: замедленное начало свёртывания<!-- /claim:f-claimed-vs-shown-and-ecosystem-readme-ch21-younger-delayed --> |
| Контроль | Базовая динамика свёртывания<br>Нормальное свёртывание без воздействия |

### Статистическая значимость (прежний README)

| Модель | Точность · P-значение · Статус |
|---|---|
| Gemini 2.5 Flash | 57.9%<br>p = 0.027<br>*Статус:* Статистически значимо |
| DINOv2 Linear Probe | 47.4%<br>p = 0.15<br>*Статус:* Предположительно |
| GPT-5 Batch | <!-- claim:f-claimed-vs-shown-and-ecosystem-readme-gpt5-perplexity-batch -->46.7%<br>-<br>*Статус:* Согласованно<!-- /claim:f-claimed-vs-shown-and-ecosystem-readme-gpt5-perplexity-batch --> |
| Perplexity Batch | 53.3%<br>-<br>*Статус:* Согласованно |

Прежний README заключал: если бы эффекта не существовало, все модели показывали бы около 33% (уровень случайности); вместо этого разные архитектуры показывают 46-58% точности; «это не доказательство эффекта, но воспроизводимый сигнал на разных моделях». Следующий раздел сверяет эту фразу с сырыми файлами результатов.

## Как читать числа

<div align="center">
<a href="assets/diagrams/blinded-results.ru.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/blinded-results-mobile.ru.svg"><img src="assets/diagrams/blinded-results.ru.svg" width="100%" alt="Горизонтальные столбцы доли слепых вердиктов с каналом 19: Gemini 57.9 процента в одном прогоне, Perplexity 36.4, Groq 33.3, GPT-5 23.6, линия случайности на 33.3 процента"></picture></a>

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

## Ещё схемы, перерисованные из прежнего README и задач программы

Каждая схема ниже была Mermaid-PNG; она перерисована с тем же содержанием, оригинал остаётся в репозитории.

<div align="center">
<a href="assets/diagrams/redraw-data-metrics.ru.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/redraw-data-metrics-mobile.ru.svg"><img src="assets/diagrams/redraw-data-metrics.ru.svg" width="100%" alt="Колонки контроля, канала 19 и канала 21 со значениями из прежнего README, только заявлено"></picture></a>

<details><summary>Описание рисунка</summary>

Три колонки. Контроль, базовый: сгустков 8.92, площадь 0.90%, текстура 4.12, край 0.0016, LLM 65%. Канал 19, ускорение времени: кол-во 5.64 (-37%), площадь 0.52% (-42%), текстура 5.26 (+28%), край 0.0012 (-25%), LLM 78% (+13%), один случай лизиса. Канал 21, замедление времени: кол-во 8.69 (-3%), площадь 0.58% (-35%), текстура 4.16 (+1%), край 0.0034 (+113%), LLM 41% (-24%). Значения как в прежнем README; только заявлено.

</details>

Исходная схема: <a href="../original_research/charts/mermaid/data_2.png"><code>original_research/charts/mermaid/data_2.png</code></a>
</div>

<div align="center">
<a href="assets/diagrams/redraw-data-flow.ru.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/redraw-data-flow-mobile.ru.svg"><img src="assets/diagrams/redraw-data-flow.ru.svg" width="100%" alt="Образцы плазмы, три условия, приведённые числа сгустков и площади, только заявлено"></picture></a>

<details><summary>Описание рисунка</summary>

Образцы плазмы делятся на контроль (норма: 8.92 сгустков, площадь 0.90%), канал 19 (быстрее: 5.64 сгустков, площадь 0.52%, +28% текстуры) и канал 21 (медленнее: 8.69 сгустков, площадь 0.58%, +113% края). Значения только заявлены.

</details>

Исходная схема: <a href="../original_research/charts/mermaid/data_3.png"><code>original_research/charts/mermaid/data_3.png</code></a>
</div>
