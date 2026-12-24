**English | [Русский](README.ru.md)**

<div align="center">

<picture><source media="(max-width: 600px)" srcset="guide/assets/banner/hero-banner-mobile.en.svg"><img src="guide/assets/banner/hero-banner.en.svg" width="100%" alt="Blood Plasma Study: three test tubes labelled control, channel 19 and channel 21, the title, and three computed figures: donors and photographs, blinded triplets, blinded runs (generated illustration)"></picture>

<details><summary>Figure description</summary>

Generated illustration, not a screenshot. Three test tubes labelled control, channel 19 and channel 21 on the left; the title; three figures computed from the repository: 7 donors and 101 photographs, 19 blinded triplets, 10 blinded provider runs. Footer: no clotting-time or biochemical data in the repository.

</details>

# HYPERBOLIC FIELD BLOOD PLASMA STUDY

**<!-- claim:s-blood-plasma-dataset-overview -->Experimental datasets, imaging results and analytical materials from blood plasma exposure to hyperbolic field emitters.<!-- /claim:s-blood-plasma-dataset-overview --> Includes raw data, controlled environment documentation and protocol references.**

| Repository | Status |
|---|---|
| `Hyperbolic_Field_BloodPlasma_Study` | <!-- claim:s-blood-plasma-status-active-preliminary -->Active Research (preliminary; content last updated 26 March 2026)<!-- /claim:s-blood-plasma-status-active-preliminary --> |

**Part of the Advanced Scientific Research Projects (ASRP) Ecosystem**

[![ASRP](https://img.shields.io/badge/ASRP-Research-blue)](https://github.com/AdvancedScientificResearchProjects)
![Language](https://img.shields.io/badge/Language-EN%2FRU-brightgreen)
![Status](https://img.shields.io/badge/Status-Active-green)
<!-- badges -->
![Donors](https://img.shields.io/badge/donors-7-1f6feb?style=flat-square)
![Photographs](https://img.shields.io/badge/photographs-101-8957e5?style=flat-square)
![Blinded runs](https://img.shields.io/badge/blinded_runs-10-34d399?style=flat-square)
<!-- /badges -->

[![💛 Support our work](https://img.shields.io/badge/💛%20Support%20our%20work-asrp.tech%2Fpatrons-FBBF24?style=for-the-badge)](https://asrp.tech/en/patrons)

> **If this work is valuable to you, support us.** 7 patron tiers from Principal Philanthropist to Individual Contributor.
>
> **Support:** <https://asrp.tech/en/patrons><br>
> **Investment inquiries:** _pending, URL to be provided when available_

</div>

> This is a public research repository. The results are preliminary and hypothesis-generating. A patent application is an IP claim, not validation of this study.

<!-- legacy-anchors --><a name="hyperbolic-field-blood-plasma-study--исследование-плазмы-крови-после-воздействия-гиперболических-полей"></a><a name="research-at-a-glance--исследование-в-цифрах"></a><a name="quick-navigation--быстрая-навигация"></a><a name="quick-links--быстрые-ссылки"></a>
## At a glance

- **What it is.** <!-- claim:s-blood-plasma-pilot-design -->An exploratory pilot: plasma from <!--n:donors-->7<!--/n--> donors, split into an untreated control and two hyperbolic-field emitter settings (channel 19, label "time acceleration"; channel 21, label "time deceleration"), photographed with a phone.<!-- /claim:s-blood-plasma-pilot-design --> The <!--n:photos-->101<!--/n--> photographs are scored by computer vision, vision models and LLM vision providers.
- **What exists.** <!-- claim:s-blood-plasma-dataset-inventory -->A real, consistent dataset: <!--n:photos-->101<!--/n--> photographs, <!--n:pdfs-->11<!--/n--> scanned protocols, <!--n:result_files-->47<!--/n--> LLM result files<!-- /claim:s-blood-plasma-dataset-inventory -->, <!--n:ml_result_files-->102<!--/n--> per-photo ML outputs, about <!--n:scripts_lines-->7290<!--/n--> lines of analysis code, four dated reports.
- **What was shown.** <!-- claim:f-blinded-llm-and-cv-ml-gemini-comp-blinded-57-9 -->The best blinded LLM run picked channel 19 in <!--n:gemini_ch19-->11<!--/n--> of <!--n:triplets-->19<!--/n--> triplets (<!--n:gemini_pct-->57.9<!--/n-->%)<!-- /claim:f-blinded-llm-and-cv-ml-gemini-comp-blinded-57-9 -->, but letter B is always channel 19 and the exact one-sided p is <!--n:gemini_p_exact-->0.024<!--/n-->; <!-- claim:s-blood-plasma-others-at-or-below-chance -->the other providers are at or below chance<!-- /claim:s-blood-plasma-others-at-or-below-chance -->; <!-- claim:f-blinded-llm-and-cv-ml-dino-probe-not-significant -->no computer-vision model reaches p below 0.05. The authors call the best CV result "suggestive but inconclusive".<!-- /claim:f-blinded-llm-and-cv-ml-dino-probe-not-significant -->
- **What is not established.** <!-- claim:f-design-protocol-prereg-null-no-coagulation-measurement -->There is no clotting-time, fibrinogen, D-dimer, PT or APTT measurement in the repository.<!-- /claim:f-design-protocol-prereg-null-no-coagulation-measurement --> <!-- claim:s-blood-plasma-previous-readme-overclaim -->The previous README listed p = 0.027 as "Significant" and called the signal "reproducible"; the repository's own reports do not support that.<!-- /claim:s-blood-plasma-previous-readme-overclaim --> <!-- claim:f-design-protocol-prereg-null-no-emitter-specification -->No emitter specification is given.<!-- /claim:f-design-protocol-prereg-null-no-emitter-specification -->
- **IP.** The patent connection is <!-- claim:s-blood-plasma-patent-filed-not-granted -->an application, KZ 2025/1095.1, filed and not granted; the repository does not name the applicants.<!-- /claim:s-blood-plasma-patent-filed-not-granted -->
- **Where to start.** [Evidence](guide/EVIDENCE.md) (claimed versus shown, with sources), then [Results](guide/RESULTS.md).
- **What is open.** <!-- claim:s-blood-plasma-open-items -->Protocol documents that disagree, an unverified clock offset, and a publication whose status the repository does not record<!-- /claim:s-blood-plasma-open-items -->: see [Open questions](guide/OPEN.md).

## Quick navigation

| &nbsp;&nbsp;Icon&nbsp;&nbsp; | Section | What is inside |
|:---:|---|---|
| <img src="guide/assets/icons/study.svg" width="44" alt="study icon"> | **[The study](guide/STUDY.md)** | what the pilot is, hypothesis, design and protocol, sample IDs |
| <img src="guide/assets/icons/data.svg" width="44" alt="data icon"> | **[Data and photographs](guide/DATA.md)** | <!--n:photos-->101<!--/n--> photographs, imaging, categories, data volume |
| <img src="guide/assets/icons/methods.svg" width="44" alt="methods icon"> | **[Analysis methods](guide/METHODS.md)** | CV, zero-shot and LLM readers, blinding, the dated reports |
| <img src="guide/assets/icons/results.svg" width="44" alt="results icon"> | **[Results](guide/RESULTS.md)** | the earlier tables, then the blinded counts recomputed |
| <img src="guide/assets/icons/figures.svg" width="44" alt="figures icon"> | **[Figures gallery](guide/FIGURES.md)** | every chart and diagram of the repository, with its source folder |
| <img src="guide/assets/icons/evidence.svg" width="44" alt="evidence icon"> | **[Evidence](guide/EVIDENCE.md)** | claimed versus shown, with a source path for every row |
| <img src="guide/assets/icons/publications.svg" width="44" alt="publications icon"> | **[Patent, preregistration, publication](guide/PUBLICATIONS.md)** | the KZ application, the OSF registration, the paper plan |
| <img src="guide/assets/icons/ecosystem.svg" width="44" alt="ecosystem icon"> | **[Team, issues, ecosystem](guide/ECOSYSTEM.md)** | team, issue table, sibling studies |
| <img src="guide/assets/icons/navigation.svg" width="44" alt="navigation icon"> | **[Navigation and structure](guide/NAVIGATION.md)** | where things are, reading routes, folder tree |
| <img src="guide/assets/icons/open.svg" width="44" alt="open icon"> | **[Open questions](guide/OPEN.md)** | what disagrees, what is not verified |
| <img src="guide/assets/icons/ethics.svg" width="44" alt="ethics icon"> | **[Ethics, support, contact](guide/ETHICS.md)** | donor data, classification, corporate contact |

Full list: [guide index](guide/README.md).

**On this page:** [What this study is](#what-this-study-is) · [Design and protocol](#design-and-protocol) · [Data and photographs](#data-and-photographs) · [Analysis methods](#analysis-methods-and-reports) · [Results](#results-and-how-to-read-them) · [Claimed versus shown](#claimed-versus-shown) · [Patent and preregistration](#publications-patent-and-preregistration) · [Team](#research-team) · [Issues](#active-issues) · [Ecosystem](#asrp-ecosystem) · [Structure](#navigation-and-structure) · [Open questions](#open-questions) · [Ethics](#ethics-and-security) · [Contact](#contact) · [License](#disclaimer-and-license)

---

<!-- legacy-anchors --><a name="research-overview--обзор-исследования"></a>
## What this study is

<!-- excerpt STUDY 0 -->
This repository documents a **small, exploratory pilot** of the effect of hyperbolic-field emitters on blood plasma. <!-- claim:s-blood-plasma-study-definition-channels -->Plasma from <!--n:donors-->7<!--/n--> donors is split into an untreated control and two samples placed on emitters set to "channel 19" and "channel 21".<!-- /claim:s-blood-plasma-study-definition-channels --> <!-- claim:f-design-protocol-prereg-null-no-emitter-specification -->The channel names are labels only: the repository calls channel 19 "time acceleration" and channel 21 "time deceleration" and gives no frequency, power or geometry of the emitters.<!-- /claim:f-design-protocol-prereg-null-no-emitter-specification --> <!-- claim:s-blood-plasma-method-phone-led-photos -->After exposure the tubes are photographed with a phone on an LED panel, and the <!--n:photos-->101<!--/n--> photographs are scored by computer vision, vision models and LLM vision providers.<!-- /claim:s-blood-plasma-method-phone-led-photos -->

The hypothesis of the protocol issue is that hyperbolic-field exposure affects plasma coagulation dynamics through temporal modulation: a fast clot followed by lysis on channel 19, a delayed but dense clot on channel 21.<!-- /claim:f-design-protocol-prereg-hypothesis-temporal-modulation,f-issues-protocol-and-publication-primary-hypothesis-temporal-modulation --> <!-- claim:f-design-protocol-prereg-patent-first-biological-test -->The study is the first biological test of the emitters described in the patent application and the plasma branch of the 2026-2027 hyperbolic-field programme<!-- /claim:f-design-protocol-prereg-patent-first-biological-test --> (see [Publications, patent, preregistration](guide/PUBLICATIONS.md)).

**What it is not.** There is no clotting-time, fibrinogen, D-dimer, PT or APTT measurement anywhere in the repository. Everything below the photographs is computed from pictures. The authors' own computer-vision report calls its best result "suggestive but inconclusive". <!-- claim:f-design-protocol-prereg-def-exploratory-pilot -->Read the study as hypothesis-generating, not as evidence that the field affects coagulation<!-- /claim:f-design-protocol-prereg-def-exploratory-pilot --> (see [Evidence](guide/EVIDENCE.md)).

*Repository · Status*

- `Hyperbolic_Field_BloodPlasma_Study`<br>Active Research (self-declared; content last updated 26 March 2026)

**Organization:** Advanced Scientific Research Projects (ASRP), part of the ASRP ecosystem. The repository is public.
<!-- /excerpt -->

Full page: [The study](guide/STUDY.md)

---

<!-- legacy-anchors --><a name="research-methodology--методология-исследования"></a><a name="experimental-protocol--протокол-эксперимента"></a><a name="sample-identification--идентификация-образцов"></a>
## Design and protocol

<!-- excerpt STUDY 1 -->
<div align="center">
<a href="guide/assets/diagrams/study-design.en.svg"><picture><source media="(max-width: 600px)" srcset="guide/assets/diagrams/study-design-mobile.en.svg"><img src="guide/assets/diagrams/study-design.en.svg" width="100%" alt="Flow from left to right: donors, three conditions (control, channel 19, channel 21), photographs, three kinds of reader (classical CV rejected by the repository, CV and zero-shot models weak, LLM vision providers partly); a box lists what is not in the repository: clotting time, biochemistry, emitter specification"></picture></a>

<details><summary>Figure description</summary>

Flow from left to right. 7 donors give plasma. Each donor's plasma is split into three conditions: untreated control, channel 19 (labelled time acceleration) and channel 21 (labelled time deceleration), exposed for roughly an hour. The tubes are photographed with a phone on an LED panel, giving 101 photographs. Three kinds of reader score the photographs: classical computer vision, computer-vision and zero-shot models, and LLM vision providers, run unblinded and blinded (10 blinded runs by 4 providers). No clotting-time or biochemical measurement exists in the repository.

</details>
</div>

The protocol summary (`original_research/reports/experiment_protocol_en.md`) states:

- <!--n:donors-->7<!--/n--> donors; <!-- claim:f-design-protocol-prereg-method-centrifuge-2000rpm-5min -->blood is centrifuged (2000 RPM, 5 min) and the plasma separated.<!-- /claim:f-design-protocol-prereg-method-centrifuge-2000rpm-5min -->
- Plasma from 4 tubes is combined and split into 4 samples: 2 controls (not irradiated, placed 1.5 m from the emitters), 1 sample in the channel 19 emitter, 1 sample in the channel 21 emitter.<!-- /claim:f-design-protocol-prereg-method-four-samples-split -->
- Irradiation is about 1 h 12 min per donor; volume 1 ml per sample (some 1.5 ml); temperature 17°C constant (smart home system).<!-- /claim:f-design-protocol-prereg-method-exposure-conditions -->
- Photography: <!-- claim:f-design-protocol-prereg-method-photography-setup -->smartphone camera (HEIC, converted to JPG), backlight from below (LED panel)<!-- /claim:f-design-protocol-prereg-method-photography-setup -->, glass test tubes, artificial lighting.
- Laboratory work (blood collection, centrifugation, equipment) is attributed to an external plasma specialist of an independent laboratory<!-- /claim:f-design-protocol-prereg-method-external-lab-attribution -->; the research lead designed the experimental programme.

**The protocol documents disagree** on several points (exposure time, tube type, centrifugation settings, anticoagulant)<!-- /claim:s-blood-plasma-protocols-disagree -->; the differences are listed on [Open questions](guide/OPEN.md) and none is resolved here. <!-- claim:s-blood-plasma-prereg-design -->The preregistered design (OSF) is a mixed between- and within-donor design with 5-10 donors and 30-60 aliquots, primary outcomes clot-formation time and clot degradation rate, ANOVA with two-sided p below .05 and Tukey-Kramer comparisons.<!-- /claim:s-blood-plasma-prereg-design --> <!-- claim:f-design-protocol-prereg-null-registered-outcomes-not-measured -->The clot-time outcomes were never measured; the photographs stand in for them.<!-- /claim:f-design-protocol-prereg-null-registered-outcomes-not-measured -->

<a href="guide/assets/diagrams/redraw-overview.en.svg"><picture><source media="(max-width: 600px)" srcset="guide/assets/diagrams/redraw-overview-mobile.en.svg"><img src="guide/assets/diagrams/redraw-overview.en.svg" width="100%" alt="Research overview: donors, plasma separation, exposure to channel 19, channel 21 and control, photography, AI/ML and statistics, reports"></picture></a>

<details><summary>Figure description</summary>

Flow chart. Blood donors, 7 patients, then plasma separation, then hyperbolic field exposure, which branches into four: time-lapse photography, channel 19 (time acceleration, claimed only), channel 21 (time deceleration, claimed only) and control (no exposure). Photography continues to AI/ML analysis, statistical analysis and scientific reports.

</details>

Original figure: <a href="original_research/charts/mermaid/root_1.png"><code>original_research/charts/mermaid/root_1.png</code></a>
<!-- /excerpt -->

Full page: [The study](guide/STUDY.md#design-and-protocol)

---

<!-- legacy-anchors --><a name="photo-gallery--галерея-фотографий"></a><a name="time-lapse-photography-system--система-покадровой-съёмки"></a><a name="imaging-specifications--спецификации-визуализации"></a><a name="photo-categories--категории-фотографий"></a><a name="data-structure--структура-данных"></a><a name="data-volume--объём-данных"></a>
## Data and photographs

<!-- excerpt DATA 0 stop=^###.Browse -->
The dataset is <!--n:photos-->101<!--/n--> photographs of plasma tubes from <!--n:donors-->7<!--/n--> donors, <!--n:pdfs-->11<!--/n--> scanned protocol PDFs, and per-donor logs.<!-- /claim:f-design-protocol-prereg-obs-dataset-101-photos-7-donors --> <!-- claim:s-blood-plasma-counts-rederived -->The counts were re-derived from the per-donor `analysis.json` files and the file tree (`tools/facts.py`) and agree with the figures of the research folder README.<!-- /claim:s-blood-plasma-counts-rederived --> The raw material is sensitive (see [Ethics](guide/ETHICS.md)): per-donor logs carry blood group and minute-level times, so this page gives aggregates only.

<div align="center">
<a href="guide/assets/diagrams/units.en.svg"><picture><source media="(max-width: 600px)" srcset="guide/assets/diagrams/units-mobile.en.svg"><img src="guide/assets/diagrams/units.en.svg" width="100%" alt="Four boxes left to right: donors, the independent unit and fewer than ten; photographs, many per donor and not independent; blinded triplets from five donors; blinded runs, repeats of the same triplets by four providers"></picture></a>

<details><summary>Figure description</summary>

Four boxes with arrows. 7 donors. 101 photographs, which are not independent, since one donor yields many. 19 blinded triplets (one photo per condition) drawn from 5 donors. Provider verdicts: Gemini 19, Perplexity 33, GPT-5 55 and Groq 57 over repeated runs of the same triplets, so they are repeats, not new data.

</details>
</div>

### Imaging specifications

| Parameter | Value |
|---|---|
| Camera | High-resolution smartphone camera |
| Resolution | <!-- claim:f-design-protocol-prereg-method-resolution-4032x3024 -->4032×3024 (12 MP)<!-- /claim:f-design-protocol-prereg-method-resolution-4032x3024 --> |
| Format | <!-- claim:s-blood-plasma-heic-98 --><!--n:heic-->98<!--/n--> HEIC originals with JPG conversions<!-- /claim:s-blood-plasma-heic-98 --> |
| Frame rate as documented | <!-- claim:s-blood-plasma-timelapse-documented-params -->1 frame per 5 minutes<!-- /claim:s-blood-plasma-timelapse-documented-params --> |
| Duration as documented | 24-48 hours per sample |
| Total frames as documented | ~500-1000 per sample |
| Samples in the comparison | <!-- claim:s-blood-plasma-triplets-19 -->19 triplets (5 donors)<!-- /claim:s-blood-plasma-triplets-19 --> |

**The time-lapse rows describe a planned system, not the dataset.** What the repository holds is <!--n:photos-->101<!--/n--> still photographs, not a 24-48 hour series<!-- /claim:f-design-protocol-prereg-null-timelapse-not-in-dataset -->; time-lapse is also listed as a future recommendation (see [Open questions](guide/OPEN.md)).

### Photo categories

The previous README listed these categories of the <!--n:photos-->101<!--/n--> photographs:

| Category | Count · Description |
|---|---|
| Labeled single-channel | <!-- claim:f-design-protocol-prereg-obs-photo-categories-40-15-34-12 -->40 photos<br>13 control, 14 channel 19, 13 channel 21<!-- /claim:f-design-protocol-prereg-obs-photo-categories-40-15-34-12 --> |
| EXIF-inferred single-channel | 15 photos<br>One donor, channel inferred from camera timestamps |
| Multi-channel comparison | 34 photos<br>2-6 tubes per photo, 75 tubes total |
| Unclassified | 12 photos<br>No protocol label available |

The categories add up to 101 photographs. <!-- claim:f-design-protocol-prereg-obs-single-channel-67-vs-40 -->The CV report counts the same photographs as 67 single-channel and 34 multi-tube, so the single-channel figure depends on whether EXIF-inferred photos are included.<!-- /claim:f-design-protocol-prereg-obs-single-channel-67-vs-40 -->
<!-- /excerpt -->

Full page: [Data and photographs](guide/DATA.md)

---

<!-- legacy-anchors --><a name="reports--отчёты"></a><a name="all-reports--все-отчёты"></a><a name="analysis-pipeline--конвейер-анализа"></a><a name="aiml-analysis--иимл-анализ"></a><a name="analysis-providers--провайдеры-анализа"></a><a name="coagulation-stage-scale--шкала-стадий-свёртывания"></a><a name="references--ссылки"></a><a name="ml-models-used--использованные-мл-модели"></a>
## Analysis methods and reports

<!-- excerpt METHODS 0 stop=^###.Coagulation -->
Three kinds of reader score the <!--n:photos-->101<!--/n--> photographs. None of them measures coagulation directly; each reads a picture.

1. **Classical computer vision.** SAM-2 segments the plasma region and HSV colour rules count "clots" (report of 2026-02-25). <!-- claim:f-early-reports-and-planned-work-cv-segment-analysis-rejected-95-false-positive -->The repository's own later report rejects this detector: "<!--n:cv_false_pos-->95<!--/n-->%+ false positive rate", glass tube walls detected as plasma (report of 2026-02-26).<!-- /claim:f-early-reports-and-planned-work-cv-segment-analysis-rejected-95-false-positive -->
2. **CV and zero-shot models.** <!-- claim:s-blood-plasma-cv-models-method -->A frozen DINOv2-large with a linear probe (leave-one-set-out over the <!--n:triplets-->19<!--/n--> triplets), SigLIP2, BiomedCLIP and, excluded as out of distribution, MedSigLIP (report of 2026-03-14).<!-- /claim:s-blood-plasma-cv-models-method -->
3. **LLM vision providers.** <!-- claim:s-blood-plasma-llm-providers-method -->Photos or triplets are sent to GPT-5, Groq Llama 4 Scout, Gemini 2.5 flash-lite, Perplexity sonar-pro and Mistral Pixtral, with unblinded prompts (real channel names) and blinded prompts ("Sample A/B/C").<!-- /claim:s-blood-plasma-llm-providers-method --> <!-- claim:s-blood-plasma-claude-unblinded-only -->Claude was used only in the unblinded pass of 2026-02-26.<!-- /claim:s-blood-plasma-claude-unblinded-only -->

### Analysis providers (as listed in the previous README)

| Provider | Model · Analysis type · Status |
|---|---|
| ASRP Science-LLM | SAM-2 + SigLIP2 + DINOv2<br>Computer Vision + ML<br>*Status:* Complete |
| Claude Opus 4.6 | Multimodal<br>LLM Vision<br>*Status:* Complete |
| Gemini 2.5 Flash | Google<br>LLM Vision<br><!-- claim:s-blood-plasma-table-gemini-p0027 -->*Status:* Complete (p=0.027)<!-- /claim:s-blood-plasma-table-gemini-p0027 --> |
| GPT-5 | OpenAI<br>LLM Vision<br>*Status:* Complete |
| Perplexity | Perplexity<br>LLM Vision<br>*Status:* Complete |
| DINOv2 Linear Probe | Meta<br>Computer Vision<br><!-- claim:s-blood-plasma-table-dino-p015 -->*Status:* Complete (p=0.15)<!-- /claim:s-blood-plasma-table-dino-p015 --> |
| BiomedCLIP | Specialized Medical<br>Medical CV<br>*Status:* <!-- claim:s-blood-plasma-table-biomedclip-chance -->Chance level (36.8%)<!-- /claim:s-blood-plasma-table-biomedclip-chance --> |
| MedSigLIP | Specialized Medical<br>Medical CV<br>*Status:* Out-of-distribution |

The previous README counted "8 LLM + CV models" as providers. <!-- claim:f-blinded-llm-and-cv-ml-providers-count-overstated -->The blinded comparison actually used <!--n:blinded_providers-->4<!--/n--> provider families in <!--n:blinded_runs-->10<!--/n--> runs<!-- /claim:f-blinded-llm-and-cv-ml-providers-count-overstated --> (see [Results](guide/RESULTS.md)); the status column records that a run finished, not that its result is a finding.

### Blinding, and what it does not do

Blinded prompts hide the channel names and the experiment context, and the verdict letters are remapped to channels after the run. <!-- claim:f-blinded-llm-and-cv-ml-blind-mapping-fixed -->**The label order is fixed, not randomised:** A is always control, B always channel 19, C always channel 21 (`BLIND_MAP` in `original_research/scripts/llm_analysis/data.py`).<!-- /claim:f-blinded-llm-and-cv-ml-blind-mapping-fixed --> A provider that leans toward the letter B therefore looks as if it recognises channel 19. <!-- claim:f-blinded-llm-and-cv-ml-resize-bug-512px -->Earlier report versions (1.0-3.0) were computed on images wrongly downscaled to 512×512 pixels; Mistral stayed at that size.<!-- /claim:f-blinded-llm-and-cv-ml-resize-bug-512px -->
<!-- /excerpt -->

### Reports

<!-- excerpt METHODS 1 stop=^###.Analysis.pipeline -->
### All reports

| # | Report · Date · Status · Direct link |
|---|---|
| 1 | <!-- claim:s-blood-plasma-report-protocol -->Experiment Protocol<br>2026-02<br>*Status:* Complete<!-- /claim:s-blood-plasma-report-protocol --><br>*Direct link:* [EN](original_research/reports/experiment_protocol_en.md) \| [RU](original_research/reports/experiment_protocol_ru.md) |
| 2 | <!-- claim:s-blood-plasma-report-0225 -->Multi-AI Image Analysis<br>2026-02-25<br>*Status:* Complete<!-- /claim:s-blood-plasma-report-0225 --><br>*Direct link:* [EN](original_research/reports/2026-02-25_ai-analysis/report_en.md) \| [RU](original_research/reports/2026-02-25_ai-analysis/report_ru.md) |
| 3 | <!-- claim:s-blood-plasma-report-0226 -->LLM Vision Clot Analysis<br>2026-02-26<br>*Status:* Complete<!-- /claim:s-blood-plasma-report-0226 --><br>*Direct link:* [EN](original_research/reports/2026-02-26_llm-vision-analysis/report_en.md) \| [RU](original_research/reports/2026-02-26_llm-vision-analysis/report_ru.md) |
| 4 | <!-- claim:s-blood-plasma-report-0312 -->Comparative LLM Analysis<br>2026-03-12<br>*Status:* Complete<!-- /claim:s-blood-plasma-report-0312 --><br>*Direct link:* [EN](original_research/reports/2026-03-12_comparative-llm-analysis/report_en.md) \| [RU](original_research/reports/2026-03-12_comparative-llm-analysis/report_ru.md) |
| 5 | <!-- claim:s-blood-plasma-report-0314 -->CV/ML Analysis<br>2026-03-14<br>*Status:* Complete<!-- /claim:s-blood-plasma-report-0314 --><br>*Direct link:* [EN](original_research/reports/2026-03-14_cv-ml-analysis/report_en.md) \| [RU](original_research/reports/2026-03-14_cv-ml-analysis/report_ru.md) |
| 6 | <!-- claim:s-blood-plasma-report-biochem-in-production -->Biochemical Analysis Integration<br>In Progress<br>*Status:* In Production<!-- /claim:s-blood-plasma-report-biochem-in-production --><br>*Direct link:* [Issue #5](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_BloodPlasma_Study/issues/5) |

Report 6 has no report file: the repository holds no biochemical data<!-- /claim:f-claimed-vs-shown-and-ecosystem-audit-biochem-panel-not-done --> (see [Evidence](guide/EVIDENCE.md)).
<!-- /excerpt -->

Full page: [Analysis methods](guide/METHODS.md)

---

<!-- legacy-anchors --><a name="key-metrics--ключевые-метрики"></a><a name="key-results--ключевые-результаты"></a><a name="hypothesis-validation--валидация-гипотезы"></a><a name="comparative-results--сравнительные-результаты"></a><a name="key-findings--ключевые-выводы"></a><a name="statistical-significance--статистическая-значимость"></a><a name="llm-analysis-results--результаты-анализа-llm"></a>
## Results and how to read them

<!-- excerpt RESULTS 1 -->
<div align="center">
<a href="guide/assets/diagrams/blinded-results.en.svg"><picture><source media="(max-width: 600px)" srcset="guide/assets/diagrams/blinded-results-mobile.en.svg"><img src="guide/assets/diagrams/blinded-results.en.svg" width="100%" alt="Horizontal bars of the share of blinded verdicts naming channel 19: Gemini 57.9 percent in one run, Perplexity 36.4, Groq 33.3, GPT-5 23.6, with a chance line at 33.3 percent"></picture></a>

<details><summary>Figure description</summary>

Horizontal bars, share of blinded verdicts that named channel 19 as the most coagulated sample, with a chance line at 33.3 percent. Gemini 57.9 percent over 19 verdicts, one run (above chance, one run). Perplexity 36.4 percent over 33, Groq 33.3 over 57, GPT-5 23.6 over 55 (at or below chance). Counts are recomputed from the raw results files.

</details>
</div>

The blinded verdicts were recounted from the raw `results.json` files by `tools/facts.py`; <!-- claim:s-blood-plasma-verdicts-recounted -->the totals equal the report's aggregate table.<!-- /claim:s-blood-plasma-verdicts-recounted -->

| Provider | Runs · Verdicts · Channel 19 · Control · Channel 21 · Channel 19 share |
|---|---|
| Gemini 2.5 flash-lite | <!-- claim:f-blinded-llm-and-cv-ml-gemini-comp-blinded-57-9 --><!--n:gemini_runs-->1<!--/n--><br><!--n:gemini_n-->19<!--/n--><br>*Channel 19:* <!--n:gemini_ch19-->11<!--/n--><br>*Control:* <!--n:gemini_ctrl-->5<!--/n--><br>*Channel 21:* <!--n:gemini_ch21-->3<!--/n--><br>*Channel 19 share:* <!--n:gemini_pct-->57.9<!--/n-->%<!-- /claim:f-blinded-llm-and-cv-ml-gemini-comp-blinded-57-9 --> |
| Perplexity sonar-pro | <!--n:perplexity_runs-->3<!--/n--><br><!--n:perplexity_n-->33<!--/n--><br><!-- claim:f-blinded-llm-and-cv-ml-perplexity-comp-blinded-36-4 -->*Channel 19:* <!--n:perplexity_ch19-->12<!--/n--><br>*Control:* <!--n:perplexity_ctrl-->8<!--/n--><br>*Channel 21:* <!--n:perplexity_ch21-->13<!--/n--><br>*Channel 19 share:* <!--n:perplexity_pct-->36.4<!--/n-->%<!-- /claim:f-blinded-llm-and-cv-ml-perplexity-comp-blinded-36-4 --> |
| Groq Llama 4 Scout | <!-- claim:f-blinded-llm-and-cv-ml-groq-comp-blinded-chance --><!--n:groq_runs-->3<!--/n--><br><!--n:groq_n-->57<!--/n--><br>*Channel 19:* <!--n:groq_ch19-->19<!--/n--><br>*Control:* <!--n:groq_ctrl-->26<!--/n--><br>*Channel 21:* <!--n:groq_ch21-->12<!--/n--><br>*Channel 19 share:* <!--n:groq_pct-->33.3<!--/n-->%<!-- /claim:f-blinded-llm-and-cv-ml-groq-comp-blinded-chance --> |
| GPT-5 | <!-- claim:f-blinded-llm-and-cv-ml-gpt5-comp-blinded-ch21-bias --><!--n:openai_runs-->3<!--/n--><br><!--n:openai_n-->55<!--/n--><br>*Channel 19:* <!--n:openai_ch19-->13<!--/n--><br>*Control:* <!--n:openai_ctrl-->13<!--/n--><br>*Channel 21:* <!--n:openai_ch21-->29<!--/n--><br>*Channel 19 share:* <!--n:openai_pct-->23.6<!--/n-->%<!-- /claim:f-blinded-llm-and-cv-ml-gpt5-comp-blinded-ch21-bias --> |

What to take from it:

- **One provider is above chance, and in one run.** Gemini picked channel 19 in <!--n:gemini_ch19-->11<!--/n--> of <!--n:gemini_n-->19<!--/n--> triplets (<!--n:gemini_pct-->57.9<!--/n-->%). <!-- claim:s-blood-plasma-p-exact-0024 -->The exact one-sided binomial probability of <!--n:gemini_ch19-->11<!--/n--> or more of <!--n:gemini_n-->19<!--/n--> at 1/3 is <!--n:gemini_p_exact-->0.024<!--/n--><!-- /claim:s-blood-plasma-p-exact-0024 --> (computed here; the reports and the previous README quote 0.027, and no script in the repository derives it). <!-- claim:s-blood-plasma-uncorrected-multiple-testing -->It is one test among many, uncorrected for multiple testing.<!-- /claim:s-blood-plasma-uncorrected-multiple-testing -->
- **Position is confounded with channel.** <!-- claim:f-blinded-llm-and-cv-ml-position-confounded-with-channel -->Channel 19 is always letter B, so Gemini's <!--n:gemini_ch19-->11<!--/n--> B-picks cannot be told apart from a preference for the second position.<!-- /claim:f-blinded-llm-and-cv-ml-position-confounded-with-channel -->
- **The other providers sit at or below chance** (Perplexity <!--n:perplexity_pct-->36.4<!--/n-->%, Groq <!--n:groq_pct-->33.3<!--/n-->%, GPT-5 <!--n:openai_pct-->23.6<!--/n-->%, against <!--n:chance_pct-->33.3<!--/n-->%). <!-- claim:f-blinded-llm-and-cv-ml-previous-readme-reproducible-signal -->"Reproducible signal across models" holds only if these runs are left out.<!-- /claim:f-blinded-llm-and-cv-ml-previous-readme-reproducible-signal -->
- **No CV model reaches p below 0.05.** <!-- claim:f-blinded-llm-and-cv-ml-dino-probe-not-significant -->The best, the DINOv2 probe, scores <!--n:dino_probe-->47.4<!--/n-->% (9 of <!--n:triplets-->19<!--/n-->, exact p <!--n:dino_probe_p-->0.1462<!--/n--><!-- /claim:f-blinded-llm-and-cv-ml-dino-probe-not-significant -->); the authors call it "suggestive but inconclusive". <!-- claim:f-claimed-vs-shown-and-ecosystem-audit-dino-signal-is-tube-context -->Cropping to the plasma drops it from <!--n:dino_full-->47.8<!--/n-->% (full photo) to <!--n:dino_sam-->34.3<!--/n-->%: the signal sits in the tube context, not in the liquid.<!-- /claim:f-claimed-vs-shown-and-ecosystem-audit-dino-signal-is-tube-context -->
- **The prompt matters.** <!-- claim:f-blinded-llm-and-cv-ml-priming-batch-perplexity-0-vs-53 -->On identical images Perplexity picked channel 19 in <!--n:perplexity_unblinded-->0<!--/n-->% of unblinded and <!--n:perplexity_blinded-->53<!--/n-->% of blinded verdicts.<!-- /claim:f-blinded-llm-and-cv-ml-priming-batch-perplexity-0-vs-53 -->
- **The unit is the donor.** <!-- claim:f-design-protocol-prereg-obs-independent-unit-is-donor --><!--n:triplets-->19<!--/n--> triplets come from <!--n:triplet_donors-->5<!--/n--> donors; repeated runs of the same triplets add no donors.<!-- /claim:f-design-protocol-prereg-obs-independent-unit-is-donor -->
<!-- /excerpt -->

Full page: [Results](guide/RESULTS.md) (the tables of the previous README are kept there)

---

## Claimed versus shown

<!-- excerpt EVIDENCE 0 -->
<div align="center">
<a href="guide/assets/diagrams/claimed-vs-shown.en.svg"><picture><source media="(max-width: 600px)" srcset="guide/assets/diagrams/claimed-vs-shown-mobile.en.svg"><img src="guide/assets/diagrams/claimed-vs-shown.en.svg" width="100%" alt="Six rows: effect (hypothesis supported claimed, suggestive but inconclusive shown, partly), significance (p 0.027 claimed significant, one run with letter B always channel 19 shown, weak), clot counts (minus 37 and 42 percent claimed, detector rejected by the repository's own report), biochemistry (fibrinogen claimed, no data, not in repo), patent (technology protected claimed, application filed, claimed only), paper (planned April-May 2026, no manuscript, planned)"></picture></a>

<details><summary>Figure description</summary>

Six rows, left to right: topic, what the texts say, what the data and code show, and a state word. Effect on clotting: README says hypothesis supported; reports call the best CV result suggestive but inconclusive, p 0.1462 (partly). Significance: README lists p = 0.027 as significant; one run of 19 verdicts, exact one-sided p 0.024, position confounded with channel (weak). Clot counts: -37 and -42 percent in the README; the CV detector behind them has over 95 percent false positives per the repo's own report (rejected). Biochemistry: fibrinogen r = 0.72 reported, no data (not in repo). Patent: README says technology protected; it is an application (claimed only). Publication: planned April-May 2026, no manuscript (planned).

</details>
</div>

The verdict in one paragraph: <!-- claim:f-claimed-vs-shown-and-ecosystem-audit-verdict-pilot-weak-analysis -->this is a **pilot with a real dataset** (<!--n:photos-->101<!--/n--> photographs from <!--n:donors-->7<!--/n--> donors, kept, counted and consistent) and **weak, mostly negative, analysis of it**.<!-- /claim:f-claimed-vs-shown-and-ecosystem-audit-verdict-pilot-weak-analysis --> The strongest single number is one blinded Gemini run (<!--n:gemini_ch19-->11<!--/n--> of <!--n:triplets-->19<!--/n--> triplets) that cannot be separated from a position preference; <!-- claim:s-blood-plasma-cv-at-or-below-chance -->the computer-vision results are at or below chance; and the README and the issue documents state the effect more strongly than the reports under them.<!-- /claim:s-blood-plasma-cv-at-or-below-chance --> <!-- claim:s-blood-plasma-no-evidence-either-way -->Nothing here shows that the field affects coagulation, and nothing shows that it does not: the experiment never measured clotting.<!-- /claim:s-blood-plasma-no-evidence-either-way --> Every row below carries the file (and line) that supports it.
<!-- /excerpt -->

Full page: [Evidence](guide/EVIDENCE.md)

---

<!-- legacy-anchors --><a name="patent-connection--связь-с-патентом"></a><a name="osf-preregistration--предварительная-регистрация"></a>
## Publications, patent and preregistration

<!-- excerpt PUBLICATIONS 0 -->
The study is described as the first biological test of hyperbolic-field emitters covered by a patent **application**: KZ 2025/1095.1, "Fractal Biomedical System" (FBHFS). An application is an IP claim. It is not a granted patent, and it is not validation of the method or of this study's results. The previous README said that the research "uses technology protected by patent"; <!-- claim:s-blood-plasma-patent-filed-status -->the patent repository and the programme table in the same README give the status as "Filed".<!-- /claim:s-blood-plasma-patent-filed-status --> The repository does not name the applicants; an application is not a granted patent.

<div align="center">
<a href="guide/assets/diagrams/redraw-patent.en.svg"><picture><source media="(max-width: 600px)" srcset="guide/assets/diagrams/redraw-patent-mobile.en.svg"><img src="guide/assets/diagrams/redraw-patent.en.svg" width="100%" alt="Patent application KZ 2025/1095.1 (not a granted patent) and the three studies that use the emitters"></picture></a>

<details><summary>Figure description</summary>

Flow chart. KZ 2025/1095.1, Fractal FBHFS patent, 14 March 2025 (an application, not a granted patent), protects (claimed) the hyperbolic field emitters, which are used in three studies: Blood Plasma Study, DAAT Crystal Study and Agricultural Study.

</details>

Original figure: <a href="original_research/charts/mermaid/root_2.png"><code>original_research/charts/mermaid/root_2.png</code></a>
</div>

- **Patent repository:** [Kazpatent_Fractal_Biomedical_System_Patent](https://github.com/denisbanchenko/Kazpatent_Fractal_Biomedical_System_Patent)
- **Patent issue 6 (research connection):** [view connection diagram](https://github.com/denisbanchenko/Kazpatent_Fractal_Biomedical_System_Patent/issues/6)
- **Issue 9 here:** "PATENT APPLICATION: FRACTAL BIOMEDICAL (KZ 2025/1095.1)", <!-- claim:s-blood-plasma-issues-9-critical -->priority Critical, open<!-- /claim:s-blood-plasma-issues-9-critical --> (see [Ecosystem and team](guide/ECOSYSTEM.md)).

The study does not publish any emitter specification, so it cannot serve as evidence in the filing<!-- /claim:f-design-protocol-prereg-patent-no-emitter-spec-in-study -->; the repository mentions the patent as supporting narrative.
<!-- /excerpt -->

### OSF preregistration

<!-- excerpt PUBLICATIONS 1 -->
The README states that the study was preregistered on OSF before data collection<!-- /claim:f-claimed-vs-shown-and-ecosystem-readme-preregistered-before-data --> (the text of the registration is in [`OSF_PREREGISTRATION.md`](OSF_PREREGISTRATION.md)).

*Parameter · Value*

- OSF Project<br>[osf.io/8q42f](https://osf.io/8q42f)<!-- /claim:s-blood-plasma-osf-project-8q42f -->
- DOI<br><!-- claim:f-design-protocol-prereg-prereg-date-2026-01-25 -->[10.17605/OSF.IO/GWA9E](https://doi.org/10.17605/OSF.IO/GWA9E)<!-- /claim:f-design-protocol-prereg-prereg-date-2026-01-25 -->
- Date<br>January 25, 2026<!-- /claim:s-blood-plasma-prereg-date -->
- Type<br>OSF Preregistration
- Title<br>Chrono-Regulatory and Biochronal Therapeutics: A Framework for Temporal Regulation in Human Physiology
- Contributors (README)<br>Ovseannicova, Banchenko, Kapustin, Savelyev, an external plasma specialist, et al.
- Preregistered design<br><!-- claim:s-blood-plasma-prereg-design-outcomes -->Mixed design, 5-10 donors, 30-60 aliquots; primary outcomes clot-formation time and degradation rate; data analysts blinded<!-- /claim:s-blood-plasma-prereg-design-outcomes -->

Two cautions. <!-- claim:s-blood-plasma-prereg-not-before-data -->The registration is dated 25 January 2026, while at least one donor log in the repository predates it, so "before data collection" does not hold for that donor.<!-- /claim:s-blood-plasma-prereg-not-before-data --> And the registered primary outcomes (clot-formation time, degradation rate) were not measured; the photographs stand in for them (see [Evidence](guide/EVIDENCE.md)). <!-- claim:f-design-protocol-prereg-review-prereg-title-general-theme -->The registration title is a general theme, not "plasma"; the repository never cites a published article under that title.<!-- /claim:f-design-protocol-prereg-review-prereg-title-general-theme -->

A companion registration for the yeast study exists (OSF osf.io/vxkum); the two studies share the channels 17, 19 and 21<!-- /claim:f-design-protocol-prereg-obs-yeast-companion-shared-channels --> (see [Ecosystem and team](guide/ECOSYSTEM.md)). <!-- claim:f-design-protocol-prereg-open-osf-contents-not-verified -->The registration is an external record: its contents were not verified here.<!-- /claim:f-design-protocol-prereg-open-osf-contents-not-verified -->
<!-- /excerpt -->

Full page: [Patent, preregistration, publication](guide/PUBLICATIONS.md)

---

<!-- legacy-anchors --><a name="research-team--команда-исследования"></a><a name="leadership--руководство"></a><a name="collaborators--коллабораторы"></a>
## Research team

<!-- excerpt ECOSYSTEM 0 -->
### Leadership

| # | Name · Role · Responsibilities · Email |
|---|---|
| 1 | OVSEANNICOVA VALERIA ALEXANDROVNA<br>CBE (Chief Biomedical Engineer) / Director of Biomedical Research Department; Chief Researcher & Head of Experimental Work; Technology Co-Author<br>*Responsibilities:* Author of the experimental program and methodology; research infrastructure and hardware development; full-cycle research; hyperbolic field physics<br>*Email:* [valeriaovseannicova@asrp.tech](mailto:valeriaovseannicova@asrp.tech) |
| 2 | BANCHENKO DENIS YURIEVICH<br>CEO ASRP / Program Director; Technology Co-Author<br>*Responsibilities:* Hyperbolic field physics; excitation systems; lensing & focusing; control software<br>*Email:* [info@asrp.tech](mailto:info@asrp.tech) |
| 3 | KAPUSTIN MYKHAILO MYKHALOVICH<br>CTO (Chief Technology Officer) / Director of IT & AI Department; Technology Co-Author<br>*Responsibilities:* IT/AI infrastructure; data systems; technical platform; control systems<br>*Email:* [mykhailokapustin@asrp.tech](mailto:mykhailokapustin@asrp.tech) |
| 4 | ZMIENKO KYRYL<br>Chief AI Engineer<br>*Responsibilities:* Neural network analysis; multi-LLM coordination; specialized vision models<br>*Email:* [kyrylzmiienko@asrp.tech](mailto:kyrylzmiienko@asrp.tech) |
| 5 | OVSYANNIKOV ALEXANDR<br>Head Hardware Engineer; Technology Engineer<br>*Responsibilities:* Electrical and power systems; hyperbolic emitter excitation; power components design<br>*Email:* [alexandrovsyannikov@asrp.tech](mailto:alexandrovsyannikov@asrp.tech) |

### Collaborators

| Name | Organization · Role · Email |
|---|---|
| SAVELYEV IVAN | ASRP.science<br>Science Director / Editor-in-Chief<br>*Email:* not reproduced (privacy) |

A second collaborator, an independent blood plasma specialist of an external laboratory, is credited in the previous README for blood collection and centrifugation. Name and personal contact are deliberately not repeated here (see [Ethics and contact](guide/ETHICS.md)); the person is reached via ASRP.

Roles are as stated in the previous README. <!-- claim:s-blood-plasma-git-account-18-of-66 -->The repository also records one GitHub account with 18 of its 66 commits<!-- /claim:s-blood-plasma-git-account-18-of-66 --> that is not named anywhere in the team tables.
<!-- /excerpt -->

---

<!-- legacy-anchors --><a name="active-issues--tasks--текущие-задачи"></a>
## Active issues

<!-- excerpt ECOSYSTEM 1 -->
| Issue # | Title · Status · Priority · Assignees |
|---|---|
| [#9](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_BloodPlasma_Study/issues/9) | <!-- claim:s-blood-plasma-issue9-open -->PATENT APPLICATION: FRACTAL BIOMEDICAL (KZ 2025/1095.1)<br>Open<br>*Priority:* Critical<!-- /claim:s-blood-plasma-issue9-open --><br>*Assignees:* Valeria Ovseannicova, Denis Banchenko, Mykhailo Kapustin |
| [#8](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_BloodPlasma_Study/issues/8) | <!-- claim:s-blood-plasma-issue8-publication-open -->PEER REVIEW PUBLICATION PREPARATION<br>Open<!-- /claim:s-blood-plasma-issue8-publication-open --><br>*Priority:* High<br>*Assignees:* Ivan Savelyev |
| [#7](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_BloodPlasma_Study/issues/7) | <!-- claim:s-blood-plasma-issue7-blind-open -->BLIND ANALYSIS PROTOCOL<br>Open<!-- /claim:s-blood-plasma-issue7-blind-open --><br>*Priority:* Medium<br>*Assignees:* Kyryl Zmiienko |
| [#6](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_BloodPlasma_Study/issues/6) | <!-- claim:s-blood-plasma-issue6-timelapse-open -->TIME-LAPSE PHOTOGRAPHY SYSTEM<br>Open<!-- /claim:s-blood-plasma-issue6-timelapse-open --><br>*Priority:* Medium<br>*Assignees:* Valeria Ovseannicova, Kyryl Zmiienko |
| [#5](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_BloodPlasma_Study/issues/5) | <!-- claim:s-blood-plasma-issue5-biochem-open -->BIOCHEMICAL ANALYSIS INTEGRATION<br>Open<!-- /claim:s-blood-plasma-issue5-biochem-open --><br>*Priority:* Medium<br>*Assignees:* Valeria Ovseannicova |
| [#4](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_BloodPlasma_Study/issues/4) | <!-- claim:s-blood-plasma-issue4-30-donors -->EXPAND DONOR BASE TO 30 PARTICIPANTS<br>Open<!-- /claim:s-blood-plasma-issue4-30-donors --><br>*Priority:* Low<br>*Assignees:* Valeria Ovseannicova |
| [#3](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_BloodPlasma_Study/issues/3) | <!-- claim:s-blood-plasma-issue3-protocol-open -->BLOOD PLASMA PROTOCOL<br>Open<!-- /claim:s-blood-plasma-issue3-protocol-open --><br>*Priority:* Low<br>*Assignees:* Valeria Ovseannicova |
| [#2](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_BloodPlasma_Study/issues/2) | <!-- claim:s-blood-plasma-issue2-hub-open -->ASRP HYPERBOLIC FIELD RESEARCH PROGRAM 2026-2027: MASTER HUB<br>Open<!-- /claim:s-blood-plasma-issue2-hub-open --><br>*Priority:* Low<br>*Assignees:* Denis Banchenko |
| [#1](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_BloodPlasma_Study/issues/1) | <!-- claim:s-blood-plasma-issue1-protocol-open -->HYPERBOLIC FIELD BLOOD PLASMA COAGULATION STUDY PROTOCOL<br>Open<!-- /claim:s-blood-plasma-issue1-protocol-open --><br>*Priority:* Low<br>*Assignees:* Valeria Ovseannicova |

The table lists <!--n:issues_listed-->9<!--/n--> issues. Issue documents exist in the repository for 1, 2, 3, 5, 6 and 8 only<!-- /claim:f-claimed-vs-shown-and-ecosystem-audit-issue-docs-only-6-of-9 --> (<!--n:issue_docs-->6<!--/n--> files under `ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/`); issues 4, 7 and 9 exist only as table rows, so the list cannot be checked against GitHub from here.
<!-- /excerpt -->

---

<!-- legacy-anchors --><a name="asrp-ecosystem--экосистема-asrp"></a><a name="related-research-repositories--связанные-исследовательские-репозитории"></a><a name="patent-repositories--патентные-репозитории"></a>
## ASRP ecosystem

<!-- excerpt ECOSYSTEM 2 -->
### Related research repositories

The previous README states that all repositories below use hyperbolic field emitters covered by the patent application KZ 2025/1095.1<!-- /claim:s-blood-plasma-all-repos-patented-emitters --> (an application, not a granted patent; see [Publications, patent, preregistration](guide/PUBLICATIONS.md)).

| # | Repository · Direct link · Research focus · Status |
|---|---|
| 1 | Blood Plasma Study<br>[View](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_BloodPlasma_Study)<br>*Research focus:* Blood coagulation<br>*Status:* Active |
| 2 | DAAT Crystal Study<br>[View](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_DAAT_Crystal_Study)<br>*Research focus:* Human-crystal interaction<br>*Status:* Active |
| 3 | Agricultural Study<br>[View](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_Agricultural_Study)<br>*Research focus:* Plant & fungi growth<br>*Status:* Growing |
| 4 | Emitter Programs<br>[View](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_Emitter_Programs)<br>*Research focus:* Emitter control software<br>*Status:* Development |
| 5 | Saccharomyces cerevisiae Study<br>[View](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_SaccharomycesCerevisiae_Study)<br>*Research focus:* Yeast cell division dynamics: companion study, shared CH17/19/21<br>*Status:* Active |

The studies are siblings; no code or data from one is imported into another.<!-- /claim:f-claimed-vs-shown-and-ecosystem-eco-siblings-no-shared-code-or-data --> The emitter control software of repository 4 is not part of this repository.

### Patent repositories

| # | Repository · Direct link · Patent · Status |
|---|---|
| 1 | Fractal FBHFS Patent<br>[View](https://github.com/denisbanchenko/Kazpatent_Fractal_Biomedical_System_Patent)<br>*Patent:* KZ 2025/1095.1<br>*Status:* Filed |

The data and code of this study were imported from an earlier working repository<!-- /claim:f-claimed-vs-shown-and-ecosystem-eco-data-imported-from-earlier-repo --> (`HyperbolicField-BloodPlasma-Study`).
<!-- /excerpt -->

Full page: [Team, issues, ecosystem](guide/ECOSYSTEM.md)

---

<!-- legacy-anchors --><a name="navigation-index--индекс-навигации"></a><a name="quick-links--быстрые-ссылки-1"></a>
## Navigation and structure

<!-- excerpt NAVIGATION 0 stop=^###.Quick.links -->
Where to start depends on the question:

*If you want · Read*

- What the study is and how it was run<br>[The study](guide/STUDY.md), then `original_research/reports/experiment_protocol_en.md`
- Whether the claims hold<br>[Evidence](guide/EVIDENCE.md), each row with its source path
- The numbers as reported, and how to read them<br>[Results](guide/RESULTS.md)
- Every chart and diagram, with its folder<br>[Figures gallery](guide/FIGURES.md)
- The photographs and counts<br>[Data and photographs](guide/DATA.md), then `original_research/data/`
- The analysis code and the four dated reports<br>[Analysis methods](guide/METHODS.md), then `original_research/scripts/` and `original_research/reports/`
- Patent, registration, paper<br>[Publications, patent, preregistration](guide/PUBLICATIONS.md)
- What is unresolved<br>[Open questions](guide/OPEN.md)

The repository has three parts. `original_research/` holds everything the experiment produced (data, code, results, reports, charts). `ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/` is a mirror of the programme hub: the programme README and the issue documents. <!-- claim:s-blood-plasma-mirror-diverges -->It is not byte-identical to the root README (a divergent copy, <!--n:mirror_files-->47<!--/n--> files), so the root and the mirror can disagree.<!-- /claim:s-blood-plasma-mirror-diverges --> `OSF_PREREGISTRATION.md` holds the registration text. <!-- claim:s-blood-plasma-restructure-2026-11-19 -->The front page and `guide/` were added on 2026-11-19; no existing file was moved, changed or deleted, and the previous README is kept byte for byte<!-- /claim:s-blood-plasma-restructure-2026-11-19 --> in [`archive/`](archive/README_2026-11-19_pre-showcase.md).

### Folder tree

<!-- tree -->
```
Hyperbolic_Field_BloodPlasma_Study/
├── README.md                               # front page (English)
├── README.ru.md                            # front page (Russian)
├── guide/                                  # detail pages X.md + X.ru.md; assets/ = generated SVG
├── archive/                                # the previous README, kept byte for byte
├── tools/                                  # showcase tooling: facts, visuals, excerpts, no-loss check
├── tests/                                  # regression gate for the showcase
├── OSF_PREREGISTRATION.md                  # the OSF preregistration text (bilingual)
├── original_research/                      # all data, code, results and reports
│   ├── README.md                           # entry to the research folder
│   ├── data/                               # 7 donor folders: photos, protocol PDFs, per-donor logs (sensitive)
│   ├── processed/                          # combined per-donor JSON
│   ├── results/                            # 47 LLM result files in 48 run folders
│   ├── reports/                            # protocol + 4 dated analysis reports (EN and RU)
│   ├── scripts/                            # 22 Python files: llm_analysis/, cv_analysis/
│   ├── notebooks/                          # cv_analysis.ipynb, 42.9 MB
│   ├── charts/                             # 3 summary charts + 11 Mermaid PNG
│   ├── en/                                 # English documentation hub
│   └── ru/                                 # Russian documentation hub
└── ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/  # mirror of the programme hub: README + 6 issue documents (47 files)
```
<!-- /tree -->
<!-- /excerpt -->

Full page: [Navigation and structure](guide/NAVIGATION.md)

---

## Open questions

<!-- excerpt OPEN 0 mode=headings -->
- [Protocol documents disagree](guide/OPEN.md#protocol-documents-disagree)
- [The time axis](guide/OPEN.md#the-time-axis)
- [Counting and statistics](guide/OPEN.md#counting-and-statistics)
- [Inside the reports](guide/OPEN.md#inside-the-reports)
- [Models and providers](guide/OPEN.md#models-and-providers)
- [Outside the files](guide/OPEN.md#outside-the-files)
- [Not verified](guide/OPEN.md#not-verified)
<!-- /excerpt -->

Full page: [Open questions](guide/OPEN.md)

---

<!-- legacy-anchors --><a name="security--безопасность"></a><a name="data-classification--классификация-данных"></a>
## Ethics and security

<!-- excerpt ETHICS 0 stop=^###.Claims -->
The study works with blood plasma from human donors. The repository holds per-donor logs (blood group, minute-level session times), scanned protocol PDFs with embedded photographs, and EXIF metadata. <!-- claim:s-blood-plasma-pages-aggregates-only -->**These pages therefore carry aggregates only:** no donor is described individually<!-- /claim:s-blood-plasma-pages-aggregates-only -->, and donors appear only as numbers. <!-- claim:f-claimed-vs-shown-and-ecosystem-audit-consent-screening-not-in-repo -->Informed consent and donor screening are specified in the protocol issue (issue 3), but **no consent artefact is in the repository** and the protocol summary mentions donors on antibiotics<!-- /claim:f-claimed-vs-shown-and-ecosystem-audit-consent-screening-not-in-repo --> (see [Open questions](guide/OPEN.md)). Work with the raw donor material should follow the classification below.

### Data classification

| Level | Access · Marking · Description |
|---|---|
| PUBLIC | Open<br>GREEN<br>*Description:* General information |
| RESEARCH | Team Only<br>YELLOW<br>*Description:* Research data |
| RESTRICTED | Core Team<br>RED<br>*Description:* Sensitive analysis |
| INTERNAL | Director Only<br>BLACK<br>*Description:* Director-level review only |

The per-donor material (`original_research/data/`) should be treated as RESTRICTED. The repository is public<!-- /claim:s-blood-plasma-donor-data-restricted -->, so what it holds is visible to every reader. <!-- claim:s-blood-plasma-donor-data-review-needed -->A review of the donor logs, the PDFs and the per-photo data is needed, and the git history needs a check as well<!-- /claim:s-blood-plasma-donor-data-review-needed -->; this restructuring did not change or remove any data file.
<!-- /excerpt -->

Full page: [Ethics, support, contact](guide/ETHICS.md)

---

<!-- legacy-anchors --><a name="contact-information--контактная-информация"></a><a name="corporate-contact--корпоративный-контакт"></a><a name="team-contacts--контакты-команды"></a>
## Contact

<!-- excerpt ETHICS 1 -->
### Corporate contact

*Field · Value*

- Organization<br>ТОО "Перспективные Научно-Исследовательские Разработки" / Advanced Scientific Research Projects LLP
- Country<br>Republic of Kazakhstan
- Website<br>[asrp.tech](https://asrp.tech)
- Email<br>info@asrp.tech

### Team contacts

*Name · Email · Role*

- Valeria Ovseannicova<br>[valeriaovseannicova@asrp.tech](mailto:valeriaovseannicova@asrp.tech)<br>CBE / Director of Biomedical Research Department, Chief Researcher & Head of Experimental Work
- Denis Banchenko<br>[info@asrp.tech](mailto:info@asrp.tech)<br>CEO / Program Director
- Mykhailo Kapustin<br>[mykhailokapustin@asrp.tech](mailto:mykhailokapustin@asrp.tech)<br>CTO / IT & AI
- Kyryl Zmiienko<br>[kyrylzmiienko@asrp.tech](mailto:kyrylzmiienko@asrp.tech)<br>Chief AI Engineer
- Ivan Savelyev<br>not reproduced (privacy)<br>Science Director / ASRP.science
- Alexandr Ovsyannikov<br>[alexandrovsyannikov@asrp.tech](mailto:alexandrovsyannikov@asrp.tech)<br>Head Hardware Engineer

All addresses above are company-domain addresses. The external collaborator is reached via ASRP.
<!-- /excerpt -->

---

<!-- legacy-anchors --><a name="license--лицензия"></a>
## Disclaimer and license

**© 2026 Advanced Scientific Research Projects (ASRP). All Rights Reserved.**

This repository is a public research record. The results are preliminary, hypothesis-generating and not clinical; a patent application is an IP claim, not validation. The front page and the pages in `guide/` were restructured on <!--n:as_of-->2026-11-19<!--/n-->; the previous README is kept byte for byte in [`archive/`](archive/README_2026-11-19_pre-showcase.md).

<div align="center">

---

**Last Updated:** 26 March 2026 (content); showcase restructure <!--n:as_of-->2026-11-19<!--/n--><br>
**Status:** Active Research<br>
**Documentation Language:** English \| Русский (Full Bilingual)

---

**ACTIVE RESEARCH**

**DATA-DRIVEN SCIENCE**

**BILINGUAL DOCUMENTATION**

</div>
