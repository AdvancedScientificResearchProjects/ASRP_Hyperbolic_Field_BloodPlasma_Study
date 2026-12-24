**[English](EVIDENCE.md) | Русский**

[← Blood Plasma Study](../README.ru.md) · [Указатель гида](README.ru.md)

<div align="center">

# Свидетельства: заявлено и показано

</div>

## Заявлено и показано

<div align="center">
<a href="assets/diagrams/claimed-vs-shown.ru.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/claimed-vs-shown-mobile.ru.svg"><img src="assets/diagrams/claimed-vs-shown.ru.svg" width="100%" alt="Шесть строк: эффект (заявлено подтверждение гипотезы, показано наводящее, но неубедительное, частично), значимость (заявлено p 0.027 значимо, показан один прогон, буква B всегда канал 19, слабо), сгустки (заявлено минус 37 и 42 процента, детектор отвергнут собственным отчётом репозитория), биохимия (заявлен фибриноген, данных нет, нет в репо), патент (заявлена защищённая технология, показана заявка, только заявлено), статья (планировалась на апрель-май 2026, рукописи нет, в планах)"></picture></a>

<details><summary>Описание рисунка</summary>

Шесть строк слева направо: тема, что говорят тексты, что показывают данные и код, слово-состояние. Эффект на свёртывание: README пишет, что гипотеза подтверждена; отчёты называют лучший результат CV наводящим, но неубедительным, p 0.1462 (частично). Значимость: README называет p = 0.027 значимым; один прогон из 19 вердиктов, точное одностороннее p 0.024, позиция смешана с каналом (слабо). Число сгустков: -37 и -42 процента в README; у CV-детектора за ними более 95 процентов ложных срабатываний по собственному отчёту репозитория (отвергнуто). Биохимия: фибриноген r = 0.72 заявлен, данных нет (нет в репо). Патент: README пишет, что технология защищена; это заявка (только заявлено). Статья: планировалась на апрель-май 2026, рукописи нет (в планах).

</details>
</div>

Вывод в одном абзаце: <!-- claim:f-claimed-vs-shown-and-ecosystem-audit-verdict-pilot-weak-analysis -->это **пилот с настоящим набором данных** (<!--n:photos-->101<!--/n--> фотографий от <!--n:donors_ru-->7 доноров<!--/n-->, сохранены, посчитаны и согласованы) и **слабый, в основном отрицательный анализ этих данных**.<!-- /claim:f-claimed-vs-shown-and-ecosystem-audit-verdict-pilot-weak-analysis --> Самое сильное число — один слепой прогон Gemini (<!--n:gemini_ch19-->11<!--/n--> из <!--n:triplets_ru-->19 триплетов<!--/n-->), который не отличить от предпочтения позиции; <!-- claim:s-blood-plasma-cv-at-or-below-chance -->результаты компьютерного зрения на уровне случайности или ниже; а README и документы задач формулируют эффект сильнее, чем отчёты под ними.<!-- /claim:s-blood-plasma-cv-at-or-below-chance --> <!-- claim:s-blood-plasma-no-evidence-either-way -->Ничто здесь не показывает, что поле влияет на свёртывание, и ничто не показывает, что не влияет: эксперимент свёртывание не измерял.<!-- /claim:s-blood-plasma-no-evidence-either-way --> У каждой строки ниже есть файл (и строка), который её поддерживает.

## Задокументировано в репозитории

*Что поддерживают файлы · Источник*

- Набор данных существует как описан: <!--n:donors_ru-->7 доноров<!--/n-->, <!--n:photos-->101<!--/n--> фотографий, <!--n:pdfs_ru-->11 протоколов<!--/n-->; <!--n:photos-->101<!--/n--> сходятся с журналами по донорам<br>`original_research/README.md:77`
- Один слепой прогон Gemini выбрал канал 19 в <!--n:gemini_ch19-->11<!--/n--> из <!--n:gemini_n-->19<!--/n--> триплетов (пересчёт по сырым результатам: B=<!--n:gemini_ch19-->11<!--/n-->, A=<!--n:gemini_ctrl-->5<!--/n-->, C=<!--n:gemini_ch21-->3<!--/n-->)<br>`original_research/reports/2026-03-12_comparative-llm-analysis/report_en.md:114`
- Ни одна модель CV не достигает p ниже 0.05 на <!--n:triplets_ru-->19 триплетов<!--/n-->; <!-- claim:f-claimed-vs-shown-and-ecosystem-audit-no-cv-model-significant,f-blinded-llm-and-cv-ml-zero-shot-models-at-chance -->zero-shot модели на уровне случайности или ниже (26-37%)<!-- /claim:f-claimed-vs-shown-and-ecosystem-audit-no-cv-model-significant,f-blinded-llm-and-cv-ml-zero-shot-models-at-chance --><br>`original_research/reports/2026-03-14_cv-ml-analysis/report_en.md:231`
- Обрезка по плазме убирает сигнал DINOv2 (<!--n:dino_full-->47.8<!--/n-->% на целом фото, <!--n:dino_sam-->34.3<!--/n-->% на обрезке SAM-2): сигнал в контексте пробирки<br>`original_research/reports/2026-03-14_cv-ml-analysis/report_en.md:277`
- Эффект подсказки реален: на тех же фото Perplexity дал <!--n:perplexity_unblinded-->0<!--/n-->% канала 19 без слепоты и <!--n:perplexity_blinded-->53<!--/n-->% вслепую<br>`original_research/reports/2026-03-12_comparative-llm-analysis/report_en.md:296`
- Репозиторий отвергает собственный CV-детектор сгустков: более <!--n:cv_false_pos-->95<!--/n-->% ложных срабатываний, детектируются артефакты стекла<br>`original_research/reports/2026-02-26_llm-vision-analysis/report_en.md:228`
- Ровно одна фотография из <!--n:photos-->101<!--/n--> показывает лизис (канал 19): наблюдение n=1<!-- /claim:f-claimed-vs-shown-and-ecosystem-audit-one-lysis-photo-n1 --><br>`original_research/reports/2026-02-26_llm-vision-analysis/report_en.md:150`
- Версии отчёта 1.0-3.0 использовали изображения, ошибочно уменьшенные до 512×512 (ошибка предобработки)<br>`original_research/reports/2026-03-12_comparative-llm-analysis/report_en.md:9`
- Слепые метки идут в фиксированном порядке (A контроль, B канал 19, C канал 21); перемешивания нигде нет<br>`original_research/scripts/llm_analysis/data.py:18`
- Собственный вердикт авторов о лучшем результате CV: «suggestive but inconclusive» (p=<!--n:dino_probe_p-->0.1462<!--/n--> на 19 наборах)<br>`original_research/reports/2026-03-14_cv-ml-analysis/report_en.md:253`

## Заявлено, но не доказано

*Утверждение в файлах · Что показывает репозиторий · Источник*

- Задача 1 объявляет «Hypothesis Supported»<br><!-- claim:f-claimed-vs-shown-and-ecosystem-audit-issue1-hypothesis-supported-no-test -->Анализ за ней — CV и описания LLM без слепоты и без проверки гипотез<!-- /claim:f-claimed-vs-shown-and-ecosystem-audit-issue1-hypothesis-supported-no-test --><br>`ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/ISSUE_1_UPDATED.md:482`
- README: p = 0.027 (Gemini) «Significant»<br>Один прогон из 19 вердиктов, односторонний, без поправки; точный биномиальный <!--n:gemini_p_exact-->0.024<!--/n-->, позиция буквы смешана с каналом<br>`README.md:84` (сохранён в `archive/README_2026-11-19_pre-showcase.md`)
- Задача 8: «statistically significant findings ready for publication»<br><!-- claim:f-claimed-vs-shown-and-ecosystem-audit-issue8-significant-no-test -->За цифрами −37% и −42% по сгусткам нет теста<!-- /claim:f-claimed-vs-shown-and-ecosystem-audit-issue8-significant-no-test --><br>`ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/ISSUE_8_UPDATED.md:317`
- Рецензируемая статья, апрель-май 2026<br>План: рукописи и записи о подаче в репозитории нет<br>`ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/ISSUE_8_UPDATED.md:50`
- Зарегистрировано до сбора данных<br>Дата 25 января 2026, при этом среди журналов доноров есть сессия с более ранней датой<br>`OSF_PREREGISTRATION.md:3`
- Биохимия: фибриноген r = 0.72, D-димер только на канале 19<br>Заявлено как предварительное без данных, n и метода<!-- /claim:f-claimed-vs-shown-and-ecosystem-audit-fibrinogen-r072-no-data -->; папки данных помечены как планируемые и отсутствуют<br>`ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/ISSUE_5_UPDATED.md:179`
- Покадровая съёмка, 1 кадр в 5 минут в течение 24-48 ч<br>Набор данных — <!--n:photos-->101<!--/n--> отдельных снимков; покадровая съёмка указана и как будущая рекомендация<br>`README.md:159` (в архиве)
- Канал 19 это «ускорение времени», канал 21 «замедление времени»<br>Это метки каналов; частота, мощность или геометрия нигде не приведены<br>`original_research/reports/experiment_protocol_en.md:15`
- «Воспроизводимый сигнал на разных моделях»<br>Большинство слепых прогонов на уровне случайности или ниже (GPT-5 <!--n:openai_pct-->23.6<!--/n-->%, Groq <!--n:groq_pct-->33.3<!--/n-->%)<br>`README.md:448` (в архиве)
- Канал 19 «consistently identified as most coagulated» (отчёт 03-12)<!-- /claim:s-blood-plasma-consistently-most-coagulated --><br>Собственная сводная таблица показывает GPT-5 <!--n:openai_pct-->23.6<!--/n-->% и Groq <!--n:groq_pct-->33.3<!--/n-->%<br>`original_research/reports/2026-03-12_comparative-llm-analysis/report_en.md:379`
- Информированное согласие и скрининг доноров прописаны в задаче протокола<br>Документа о согласии в репозитории нет, а резюме протокола сообщает, что часть доноров принимала антибиотики<br>`ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/ISSUE_3_UPDATED.md:33`
- «Исследование использует технологию, защищённую патентом»<br>KZ 2025/1095.1 это заявка, а не выданный патент (репозиторий не называет заявителей); сам репозиторий пишет лишь «Подан»<br>`README.md:90` (в архиве)
- Расширение до 30 доноров (задача 4)<br>План, приоритет Low<br>`README.md:311` (в архиве)

## Ещё не сделано

*Пункт · Состояние · Источник*

- Измерение времени свёртывания (предрегистрированные первичные исходы)<br>В репозитории нет<br>`OSF_PREREGISTRATION.md` (дизайн), файла данных нет
- Биохимическая панель (фибриноген, D-димер, PT, APTT)<br>«In progress» / «In production»; данных нет<br>`README.md:273` (в архиве)
- Случайные слепые метки<br>Фиксированный порядок A/B/C; задача 7 «протокол слепого анализа» открыта<br>`original_research/scripts/llm_analysis/data.py:18`
- Спецификация излучателей каналов 19 и 21<br>Здесь не опубликована<br>`original_research/reports/experiment_protocol_en.md:15`
- Рукопись<br>Только план<br>`ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/ISSUE_8_UPDATED.md:50`
- Больше доноров (30)<br>План, приоритет Low<br>`README.md:311` (в архиве)

Хронология датированных файлов на рисунке ниже. Статусы «Завершено» в прежнем README фиксируют, что документ существует, а не что результат установлен.

<div align="center">
<a href="assets/diagrams/timeline.ru.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/timeline-mobile.ru.svg"><img src="assets/diagrams/timeline.ru.svg" width="100%" alt="Семь датированных строк: предварительная регистрация OSF 2026-01-25, четыре отчёта с 2026-02-25 по 2026-03-14, последнее обновление содержания README 2026-03-26 и запланированная рецензируемая статья на апрель-май 2026 без рукописи в репозитории"></picture></a>

<details><summary>Описание рисунка</summary>

Семь датированных строк: предварительная регистрация OSF 2026-01-25; четыре отчёта 2026-02-25, 2026-02-26, 2026-03-12 и 2026-03-14; последнее обновление содержания README 2026-03-26; и только как план рецензируемая статья на апрель-май 2026, для которой в репозитории нет рукописи.

</details>
</div>
