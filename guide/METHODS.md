**English | [Русский](METHODS.ru.md)**

[← Blood Plasma Study](../README.md) · [Guide index](README.md)

<div align="center">

# Analysis methods and reports

</div>

## Analysis methods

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

The previous README counted "8 LLM + CV models" as providers. <!-- claim:f-blinded-llm-and-cv-ml-providers-count-overstated -->The blinded comparison actually used <!--n:blinded_providers-->4<!--/n--> provider families in <!--n:blinded_runs-->10<!--/n--> runs<!-- /claim:f-blinded-llm-and-cv-ml-providers-count-overstated --> (see [Results](RESULTS.md)); the status column records that a run finished, not that its result is a finding.

### Blinding, and what it does not do

Blinded prompts hide the channel names and the experiment context, and the verdict letters are remapped to channels after the run. <!-- claim:f-blinded-llm-and-cv-ml-blind-mapping-fixed -->**The label order is fixed, not randomised:** A is always control, B always channel 19, C always channel 21 (`BLIND_MAP` in `original_research/scripts/llm_analysis/data.py`).<!-- /claim:f-blinded-llm-and-cv-ml-blind-mapping-fixed --> A provider that leans toward the letter B therefore looks as if it recognises channel 19. <!-- claim:f-blinded-llm-and-cv-ml-resize-bug-512px -->Earlier report versions (1.0-3.0) were computed on images wrongly downscaled to 512×512 pixels; Mistral stayed at that size.<!-- /claim:f-blinded-llm-and-cv-ml-resize-bug-512px -->

### Coagulation stage scale

| Stage | Description |
|---|---|
| none | No visible coagulation: clear or homogeneous plasma |
| early_fibrin | Initial fibrin formation: faint strands, films, or hazing |
| partial_clot | Defined clot mass present, not fully consolidated |
| full_coagulation | Large, dense, well-formed clot occupying significant volume |
| lysis | Clot decomposition: cracked, fragmented, or dissolving fibrin network |

### ML models used

| Model | Developer · Type · Purpose |
|---|---|
| SAM-2 | Meta<br>Segmentation<br>*Purpose:* Clot segmentation |
| SigLIP2-base | Google<br>Zero-shot classification<br>*Purpose:* Coagulation stage classification |
| DINOv2-small | <!-- claim:s-blood-plasma-dinov2-small-listed -->Meta<br>Image embeddings<br>*Purpose:* Feature extraction<!-- /claim:s-blood-plasma-dinov2-small-listed --> |
| Claude Opus 4.6 | <!-- claim:s-blood-plasma-claude-opus-direct-vision -->Anthropic<br>Multimodal LLM<br>*Purpose:* Direct vision analysis<!-- /claim:s-blood-plasma-claude-opus-direct-vision --> |

## Reports

### All reports

| # | Report · Date · Status · Direct link |
|---|---|
| 1 | <!-- claim:s-blood-plasma-report-protocol -->Experiment Protocol<br>2026-02<br>*Status:* Complete<!-- /claim:s-blood-plasma-report-protocol --><br>*Direct link:* [EN](../original_research/reports/experiment_protocol_en.md) \| [RU](../original_research/reports/experiment_protocol_ru.md) |
| 2 | <!-- claim:s-blood-plasma-report-0225 -->Multi-AI Image Analysis<br>2026-02-25<br>*Status:* Complete<!-- /claim:s-blood-plasma-report-0225 --><br>*Direct link:* [EN](../original_research/reports/2026-02-25_ai-analysis/report_en.md) \| [RU](../original_research/reports/2026-02-25_ai-analysis/report_ru.md) |
| 3 | <!-- claim:s-blood-plasma-report-0226 -->LLM Vision Clot Analysis<br>2026-02-26<br>*Status:* Complete<!-- /claim:s-blood-plasma-report-0226 --><br>*Direct link:* [EN](../original_research/reports/2026-02-26_llm-vision-analysis/report_en.md) \| [RU](../original_research/reports/2026-02-26_llm-vision-analysis/report_ru.md) |
| 4 | <!-- claim:s-blood-plasma-report-0312 -->Comparative LLM Analysis<br>2026-03-12<br>*Status:* Complete<!-- /claim:s-blood-plasma-report-0312 --><br>*Direct link:* [EN](../original_research/reports/2026-03-12_comparative-llm-analysis/report_en.md) \| [RU](../original_research/reports/2026-03-12_comparative-llm-analysis/report_ru.md) |
| 5 | <!-- claim:s-blood-plasma-report-0314 -->CV/ML Analysis<br>2026-03-14<br>*Status:* Complete<!-- /claim:s-blood-plasma-report-0314 --><br>*Direct link:* [EN](../original_research/reports/2026-03-14_cv-ml-analysis/report_en.md) \| [RU](../original_research/reports/2026-03-14_cv-ml-analysis/report_ru.md) |
| 6 | <!-- claim:s-blood-plasma-report-biochem-in-production -->Biochemical Analysis Integration<br>In Progress<br>*Status:* In Production<!-- /claim:s-blood-plasma-report-biochem-in-production --><br>*Direct link:* [Issue #5](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_BloodPlasma_Study/issues/5) |

Report 6 has no report file: the repository holds no biochemical data<!-- /claim:f-claimed-vs-shown-and-ecosystem-audit-biochem-panel-not-done --> (see [Evidence](EVIDENCE.md)).

### Analysis pipeline

<div align="center">
<a href="assets/diagrams/redraw-pipeline.en.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/redraw-pipeline-mobile.en.svg"><img src="assets/diagrams/redraw-pipeline.en.svg" width="100%" alt="Analysis pipeline: raw images, preprocessing, CV and LLM stages, comparison, statistics, final reports"></picture></a>

<details><summary>Figure description</summary>

Flow chart. Raw images, then preprocessing, which splits into stage 1 CV analysis (SAM-2, SigLIP2, DINOv2) and stage 2 LLM vision (Claude Opus 4.6). Both feed stage 3 comparative cross-validation, then stage 4 statistical (ANOVA, t-tests, p-values), then final reports.

</details>

Original figure: <a href="../original_research/charts/mermaid/root_5.png"><code>original_research/charts/mermaid/root_5.png</code></a>
</div>

### Experimental protocol and time-lapse diagrams

The previous README illustrated the protocol and the imaging system with two Mermaid diagrams. They are redrawn here in the house style with the same boxes and labels; the original PNGs stay in the repository.

<div align="center">
<a href="assets/diagrams/redraw-protocol.en.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/redraw-protocol-mobile.en.svg"><img src="assets/diagrams/redraw-protocol.en.svg" width="100%" alt="Experimental protocol: blood collection, centrifugation, plasma separation, irradiation, photography, analysis, reports"></picture></a>

<details><summary>Figure description</summary>

Flow chart. Blood collection, 4 tubes per donor; centrifugation, 2000 RPM for 5 minutes; plasma separation, redistribute to samples; irradiation, about 1 hour 12 minutes, which branches into photography (before, during, after), channel 19 acceleration, channel 21 deceleration and control with no exposure. Photography continues to AI/ML analysis (multi-provider), statistics (ANOVA, t-tests) and reports (scientific papers). The protocol documents of the repository disagree on exposure time, tube type and centrifugation settings.

</details>

Original figure: <a href="../original_research/charts/mermaid/root_6.png"><code>original_research/charts/mermaid/root_6.png</code></a>
<a href="assets/diagrams/redraw-timelapse.en.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/redraw-timelapse-mobile.en.svg"><img src="assets/diagrams/redraw-timelapse.en.svg" width="100%" alt="Planned time-lapse system: plasma samples, camera, one frame per five minutes, preprocessing, LLM and CV analysis, comparison"></picture></a>

<details><summary>Figure description</summary>

Flow chart left to right. Plasma samples, then time-lapse camera, then image capture at 1 frame per 5 minutes, then preprocessing, which branches to LLM analysis and CV analysis, both ending in a comparison. This describes a planned system; the dataset is still photographs.

</details>

Original figure: <a href="../original_research/charts/mermaid/root_4.png"><code>original_research/charts/mermaid/root_4.png</code></a>
</div>

### References

Code lives in `original_research/scripts/` (<!--n:scripts_py-->22<!--/n--> Python files, <!-- claim:s-blood-plasma-code-volume -->about <!--n:scripts_lines-->7290<!--/n--> lines): `llm_analysis/`<!-- /claim:s-blood-plasma-code-volume --> (providers, prompts, imaging, data, parsing, run_batch, run_comparative, run_multi_tube, run_single) and `cv_analysis/` (segment, ml_models, run scripts, per-photo outputs). <!-- claim:s-blood-plasma-no-script-for-p-values -->No script computes the p-values quoted in the reports; they appear only in report text.<!-- /claim:s-blood-plasma-no-script-for-p-values -->

## More figures redrawn from the previous README and the programme issues

Each figure below was a Mermaid PNG; it is redrawn with the same content and the original stays in the repository.

<div align="center">
<a href="assets/diagrams/redraw-donor-flow.en.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/redraw-donor-flow-mobile.en.svg"><img src="assets/diagrams/redraw-donor-flow.en.svg" width="100%" alt="Eleven-step blood plasma protocol flow"></picture></a>

<details><summary>Figure description</summary>

Eleven steps in order: donor recruitment, blood collection, plasma separation, triplet preparation, hyperbolic-field exposure, time-lapse (planned), coagulation analysis, biochemical markers (not in repo), LLM/CV analysis, statistics, final report.

</details>

Original figure: <a href="../ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/charts/mermaid/issue_3_1.png"><code>ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/charts/mermaid/issue_3_1.png</code></a>
</div>

<div align="center">
<a href="assets/diagrams/redraw-biochem.en.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/redraw-biochem-mobile.en.svg"><img src="assets/diagrams/redraw-biochem.en.svg" width="100%" alt="Biochemical integration flow, biochemical branch not in the repository"></picture></a>

<details><summary>Figure description</summary>

Plasma leads to coagulation and to biochemical (not in repo); both lead to image analysis, then LLM/CV correlation, then statistics, then a report.

</details>

Original figure: <a href="../ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/charts/mermaid/issue_5_1.png"><code>ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/charts/mermaid/issue_5_1.png</code></a>
</div>

<div align="center">
<a href="assets/diagrams/redraw-issue6-imaging.en.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/redraw-issue6-imaging-mobile.en.svg"><img src="assets/diagrams/redraw-issue6-imaging.en.svg" width="100%" alt="Planned time-lapse imaging flow of programme issue 6"></picture></a>

<details><summary>Figure description</summary>

Flow chart left to right. Plasma samples, then time-lapse camera, then image capture, then preprocessing, which branches to LLM analysis and CV analysis, both ending in a comparison. This describes a planned system; the dataset is still photographs.

</details>

Original figure: <a href="../ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/charts/mermaid/issue_6_1.png"><code>ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/charts/mermaid/issue_6_1.png</code></a>
</div>
