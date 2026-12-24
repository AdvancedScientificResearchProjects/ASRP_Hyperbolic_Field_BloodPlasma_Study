**English | [Русский](RESULTS.ru.md)**

[← Blood Plasma Study](../README.md) · [Guide index](README.md)

<div align="center">

# Results as reported, and how to read them

</div>

## Results as reported

This section keeps the results tables of the previous README. They are **what the README said**, not findings the repository confirms: the next section and [Evidence](EVIDENCE.md) say what survives the repository's own reports.

### Key metrics

| Metric | Value · Status in the previous README |
|---|---|
| Donors | 7 patients<br>Complete |
| Total photographs | 101 images<br>Complete |
| Samples | 40+ single-channel<br>Complete |
| Irradiation duration | ~1h 12min per patient<br>Complete |
| Temperature | 17°C constant<br>Monitored |
| AI providers | 8 LLM + CV models<br>Complete |
| Statistical significance | p = 0.027 (Gemini)<br>Significant |

### Hypothesis validation

<div align="center">
<a href="assets/diagrams/redraw-dates.en.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/redraw-dates-mobile.en.svg"><img src="assets/diagrams/redraw-dates.en.svg" width="100%" alt="Seven donor collection dates, 2026-01-24 to 2026-02-07, and four dated reports, 2026-02-25 to 2026-03-14"></picture></a>

<details><summary>Figure description</summary>

Two rows of dated boxes joined by arrows. Donor collections: Patient 01 on 2026-01-24, 02 on 01-28, 03 on 01-29, 04 on 01-30, 05 on 01-31, 06 on 02-01, 07 on 02-07. Then four reports: AI analysis 2026-02-25, LLM vision 2026-02-26, comparative 2026-03-12, CV/ML analysis 2026-03-14.

</details>

Original figure: <a href="../original_research/charts/mermaid/root_3.png"><code>original_research/charts/mermaid/root_3.png</code></a>
</div>

### Comparative results

<a href="../original_research/charts/photos_by_patient.png"><img src="../original_research/charts/photos_by_patient.png" width="60%" alt="Pie chart of 101 photographs by anonymous donor code, Patient 01 to Patient 07: 13, 25, 16, 4, 10, 3 and 30 percent"></a>

Photographs per donor code (101 photographs; anonymous codes and shares only, no names). Shown as in the previous README: the donors are not independent units, and the shares are a sample-size picture, not a result.

<div align="center">
<a href="../original_research/charts/comparative_results.png"><img src="../original_research/charts/comparative_results.png" width="100%" alt="Comparative results chart of the previous README: control, channel 19 and channel 21"></a>
<a href="../original_research/charts/channel_effects.png"><img src="../original_research/charts/channel_effects.png" width="100%" alt="Channel effects chart of the previous README"></a>
</div>

| Parameter | Control · Channel 19 (acceleration) · Channel 21 (deceleration) |
|---|---|
| Photos with clots | <!-- claim:f-claimed-vs-shown-and-ecosystem-readme-photos-with-clots-rate -->62-65%<br>71-78%<br>*Channel 21 (deceleration):* 41-54%<!-- /claim:f-claimed-vs-shown-and-ecosystem-readme-photos-with-clots-rate --> |
| Clot count (mean) | 8.92<br><!-- claim:f-claimed-vs-shown-and-ecosystem-readme-clot-count-minus-37 -->5.64 **(−37%)**<!-- /claim:f-claimed-vs-shown-and-ecosystem-readme-clot-count-minus-37 --><br>*Channel 21 (deceleration):* 8.69 (−3%) |
| Total clot area | 0.90%<br><!-- claim:f-claimed-vs-shown-and-ecosystem-readme-clot-area-minus-42 -->0.52% **(−42%)**<!-- /claim:f-claimed-vs-shown-and-ecosystem-readme-clot-area-minus-42 --><br>*Channel 21 (deceleration):* 0.58% (−35%) |
| Lysis cases | 0<br>**1 (only channel)**<br>*Channel 21 (deceleration):* 0 |
| GLCM contrast | <!-- claim:f-claimed-vs-shown-and-ecosystem-readme-glcm-contrast-plus-28 -->4.12<br>5.26 **(+28%)**<!-- /claim:f-claimed-vs-shown-and-ecosystem-readme-glcm-contrast-plus-28 --><br>*Channel 21 (deceleration):* 4.16 (+1%) |
| Edge density | 0.0016<br>0.0012 (−25%)<br>*Channel 21 (deceleration):* <!-- claim:f-claimed-vs-shown-and-ecosystem-readme-edge-density-ch21-plus-113 -->0.0034 **(+113%)**<!-- /claim:f-claimed-vs-shown-and-ecosystem-readme-edge-density-ch21-plus-113 --> |

These numbers come from the first (CV and ML) report. Its clot detector is the one the repository itself later rejects (<!--n:cv_false_pos-->95<!--/n-->%+ false positives, glass walls counted as plasma). The single lysis case is one photograph of <!--n:photos-->101<!--/n-->.

### Key findings (previous README)

| Channel | Effect · Interpretation |
|---|---|
| Channel 19 | <!-- claim:f-claimed-vs-shown-and-ecosystem-readme-ch19-older-accelerated -->37% fewer clots, 42% smaller area, ONLY channel with lysis<br>Samples appear "OLDER": accelerated coagulation lifecycle<!-- /claim:f-claimed-vs-shown-and-ecosystem-readme-ch19-older-accelerated --> |
| Channel 21 | <!-- claim:f-claimed-vs-shown-and-ecosystem-readme-ch21-younger-delayed -->41% clot rate vs 65% control, dense formation<br>Samples appear "YOUNGER": delayed coagulation onset<!-- /claim:f-claimed-vs-shown-and-ecosystem-readme-ch21-younger-delayed --> |
| Control | Baseline coagulation progression<br>Normal coagulation without exposure |

### Statistical significance (previous README)

| Model | Accuracy · P-value · Status |
|---|---|
| Gemini 2.5 Flash | 57.9%<br>p = 0.027<br>*Status:* Statistically significant |
| DINOv2 Linear Probe | 47.4%<br>p = 0.15<br>*Status:* Suggestive |
| GPT-5 Batch | <!-- claim:f-claimed-vs-shown-and-ecosystem-readme-gpt5-perplexity-batch -->46.7%<br>-<br>*Status:* Consistent<!-- /claim:f-claimed-vs-shown-and-ecosystem-readme-gpt5-perplexity-batch --> |
| Perplexity Batch | 53.3%<br>-<br>*Status:* Consistent |

The previous README concluded: if no effect existed, all models would show about 33% (chance level); instead, multiple architectures show 46-58% accuracy; "this is not proof of effect, but reproducible signal across different models". The next section checks that sentence against the raw result files.

## Reading the numbers

<div align="center">
<a href="assets/diagrams/blinded-results.en.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/blinded-results-mobile.en.svg"><img src="assets/diagrams/blinded-results.en.svg" width="100%" alt="Horizontal bars of the share of blinded verdicts naming channel 19: Gemini 57.9 percent in one run, Perplexity 36.4, Groq 33.3, GPT-5 23.6, with a chance line at 33.3 percent"></picture></a>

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

## More figures redrawn from the previous README and the programme issues

Each figure below was a Mermaid PNG; it is redrawn with the same content and the original stays in the repository.

<div align="center">
<a href="assets/diagrams/redraw-data-metrics.en.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/redraw-data-metrics-mobile.en.svg"><img src="assets/diagrams/redraw-data-metrics.en.svg" width="100%" alt="Control, channel 19 and channel 21 columns with the previous README's quoted values, claimed only"></picture></a>

<details><summary>Figure description</summary>

Three columns. Control, baseline: clot count 8.92, area 0.90%, texture 4.12, edge 0.0016, LLM 65%. Channel 19, time acceleration: count 5.64 (-37%), area 0.52% (-42%), texture 5.26 (+28%), edge 0.0012 (-25%), LLM 78% (+13%), one lysis case. Channel 21, time deceleration: count 8.69 (-3%), area 0.58% (-35%), texture 4.16 (+1%), edge 0.0034 (+113%), LLM 41% (-24%). Values as quoted by the previous README; claimed only.

</details>

Original figure: <a href="../original_research/charts/mermaid/data_2.png"><code>original_research/charts/mermaid/data_2.png</code></a>
</div>

<div align="center">
<a href="assets/diagrams/redraw-data-flow.en.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/redraw-data-flow-mobile.en.svg"><img src="assets/diagrams/redraw-data-flow.en.svg" width="100%" alt="Plasma samples to three conditions to the quoted clot counts and areas, claimed only"></picture></a>

<details><summary>Figure description</summary>

Plasma samples split into control (normal time: 8.92 clots, 0.90% area), channel 19 (faster time: 5.64 clots, 0.52% area, +28% texture) and channel 21 (slower time: 8.69 clots, 0.58% area, +113% edge). Values claimed only.

</details>

Original figure: <a href="../original_research/charts/mermaid/data_3.png"><code>original_research/charts/mermaid/data_3.png</code></a>
</div>
