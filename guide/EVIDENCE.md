**English | [Русский](EVIDENCE.ru.md)**

[← Blood Plasma Study](../README.md) · [Guide index](README.md)

<div align="center">

# Evidence: claimed versus shown

</div>

## Claimed versus shown

<div align="center">
<a href="assets/diagrams/claimed-vs-shown.en.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/claimed-vs-shown-mobile.en.svg"><img src="assets/diagrams/claimed-vs-shown.en.svg" width="100%" alt="Six rows: effect (hypothesis supported claimed, suggestive but inconclusive shown, partly), significance (p 0.027 claimed significant, one run with letter B always channel 19 shown, weak), clot counts (minus 37 and 42 percent claimed, detector rejected by the repository's own report), biochemistry (fibrinogen claimed, no data, not in repo), patent (technology protected claimed, application filed, claimed only), paper (planned April-May 2026, no manuscript, planned)"></picture></a>

<details><summary>Figure description</summary>

Six rows, left to right: topic, what the texts say, what the data and code show, and a state word. Effect on clotting: README says hypothesis supported; reports call the best CV result suggestive but inconclusive, p 0.1462 (partly). Significance: README lists p = 0.027 as significant; one run of 19 verdicts, exact one-sided p 0.024, position confounded with channel (weak). Clot counts: -37 and -42 percent in the README; the CV detector behind them has over 95 percent false positives per the repo's own report (rejected). Biochemistry: fibrinogen r = 0.72 reported, no data (not in repo). Patent: README says technology protected; it is an application (claimed only). Publication: planned April-May 2026, no manuscript (planned).

</details>
</div>

The verdict in one paragraph: <!-- claim:f-claimed-vs-shown-and-ecosystem-audit-verdict-pilot-weak-analysis -->this is a **pilot with a real dataset** (<!--n:photos-->101<!--/n--> photographs from <!--n:donors-->7<!--/n--> donors, kept, counted and consistent) and **weak, mostly negative, analysis of it**.<!-- /claim:f-claimed-vs-shown-and-ecosystem-audit-verdict-pilot-weak-analysis --> The strongest single number is one blinded Gemini run (<!--n:gemini_ch19-->11<!--/n--> of <!--n:triplets-->19<!--/n--> triplets) that cannot be separated from a position preference; <!-- claim:s-blood-plasma-cv-at-or-below-chance -->the computer-vision results are at or below chance; and the README and the issue documents state the effect more strongly than the reports under them.<!-- /claim:s-blood-plasma-cv-at-or-below-chance --> <!-- claim:s-blood-plasma-no-evidence-either-way -->Nothing here shows that the field affects coagulation, and nothing shows that it does not: the experiment never measured clotting.<!-- /claim:s-blood-plasma-no-evidence-either-way --> Every row below carries the file (and line) that supports it.

## Documented in the repository

*What the files support · Source*

- The dataset exists as described: <!--n:donors-->7<!--/n--> donors, <!--n:photos-->101<!--/n--> photographs, <!--n:pdfs-->11<!--/n--> protocol PDFs; the <!--n:photos-->101<!--/n--> reconcile with the per-donor logs<br>`original_research/README.md:77`
- One blinded Gemini run picked channel 19 in <!--n:gemini_ch19-->11<!--/n--> of <!--n:gemini_n-->19<!--/n--> triplets (recounted from the raw results: B=<!--n:gemini_ch19-->11<!--/n-->, A=<!--n:gemini_ctrl-->5<!--/n-->, C=<!--n:gemini_ch21-->3<!--/n-->)<br>`original_research/reports/2026-03-12_comparative-llm-analysis/report_en.md:114`
- No CV model reaches p below 0.05 on the <!--n:triplets-->19<!--/n--> triplets; <!-- claim:f-claimed-vs-shown-and-ecosystem-audit-no-cv-model-significant,f-blinded-llm-and-cv-ml-zero-shot-models-at-chance -->zero-shot models sit at or below chance (26-37%)<!-- /claim:f-claimed-vs-shown-and-ecosystem-audit-no-cv-model-significant,f-blinded-llm-and-cv-ml-zero-shot-models-at-chance --><br>`original_research/reports/2026-03-14_cv-ml-analysis/report_en.md:231`
- Cropping to the plasma removes the DINOv2 signal (<!--n:dino_full-->47.8<!--/n-->% on the full photo, <!--n:dino_sam-->34.3<!--/n-->% on the SAM-2 crop): the signal is tube context<br>`original_research/reports/2026-03-14_cv-ml-analysis/report_en.md:277`
- Prompt priming is real: on identical photos Perplexity gave <!--n:perplexity_unblinded-->0<!--/n-->% channel 19 unblinded and <!--n:perplexity_blinded-->53<!--/n-->% blinded<br>`original_research/reports/2026-03-12_comparative-llm-analysis/report_en.md:296`
- The repository rejects its own CV clot detector: over <!--n:cv_false_pos-->95<!--/n-->% false positives, glass artefacts detected<br>`original_research/reports/2026-02-26_llm-vision-analysis/report_en.md:228`
- Exactly one photograph of <!--n:photos-->101<!--/n--> shows lysis (channel 19): an n=1 observation<!-- /claim:f-claimed-vs-shown-and-ecosystem-audit-one-lysis-photo-n1 --><br>`original_research/reports/2026-02-26_llm-vision-analysis/report_en.md:150`
- Report versions 1.0-3.0 used images wrongly downscaled to 512×512 (a preprocessing bug)<br>`original_research/reports/2026-03-12_comparative-llm-analysis/report_en.md:9`
- Blinding labels are in fixed order (A control, B channel 19, C channel 21); there is no shuffle anywhere<br>`original_research/scripts/llm_analysis/data.py:18`
- The authors' own verdict on the best CV result: "suggestive but inconclusive" (p=<!--n:dino_probe_p-->0.1462<!--/n--> on 19 sets)<br>`original_research/reports/2026-03-14_cv-ml-analysis/report_en.md:253`

## Claimed, not proven

*Claim in the files · What the repository shows · Source*

- Issue 1 declares "Hypothesis Supported"<br><!-- claim:f-claimed-vs-shown-and-ecosystem-audit-issue1-hypothesis-supported-no-test -->The analysis behind it is unblinded CV and LLM description with no inferential test<!-- /claim:f-claimed-vs-shown-and-ecosystem-audit-issue1-hypothesis-supported-no-test --><br>`ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/ISSUE_1_UPDATED.md:482`
- README: p = 0.027 (Gemini) is "Significant"<br>One run of 19 verdicts, one-sided, uncorrected; the exact binomial is <!--n:gemini_p_exact-->0.024<!--/n-->, and letter position is confounded with channel<br>`README.md:84` (kept in `archive/README_2026-11-19_pre-showcase.md`)
- Issue 8: "statistically significant findings ready for publication"<br><!-- claim:f-claimed-vs-shown-and-ecosystem-audit-issue8-significant-no-test -->No test stands behind the -37% and -42% clot figures<!-- /claim:f-claimed-vs-shown-and-ecosystem-audit-issue8-significant-no-test --><br>`ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/ISSUE_8_UPDATED.md:317`
- Peer-reviewed paper, April-May 2026<br>A plan: no manuscript and no submission record in the repository<br>`ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/ISSUE_8_UPDATED.md:50`
- Preregistered before data collection<br>Dated 25 January 2026, while the donor logs include a session dated earlier<br>`OSF_PREREGISTRATION.md:3`
- Biochemistry: fibrinogen r = 0.72, D-dimer only on channel 19<br>Reported as preliminary with no data, n or method<!-- /claim:f-claimed-vs-shown-and-ecosystem-audit-fibrinogen-r072-no-data -->; the data folders are marked planned and are absent<br>`ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/ISSUE_5_UPDATED.md:179`
- Time-lapse imaging, 1 frame per 5 minutes for 24-48 h<br>The dataset is <!--n:photos-->101<!--/n--> stills; time-lapse is also listed as a future recommendation<br>`README.md:159` (archived)
- Channel 19 is "time acceleration", channel 21 "time deceleration"<br>These are channel labels; no frequency, power or geometry is given anywhere<br>`original_research/reports/experiment_protocol_en.md:15`
- "Reproducible signal across different models"<br>Most blinded runs are at or below chance (GPT-5 <!--n:openai_pct-->23.6<!--/n-->%, Groq <!--n:groq_pct-->33.3<!--/n-->%)<br>`README.md:448` (archived)
- Channel 19 "consistently identified as most coagulated" (03-12 report)<!-- /claim:s-blood-plasma-consistently-most-coagulated --><br>Its own aggregate table shows GPT-5 <!--n:openai_pct-->23.6<!--/n-->% and Groq <!--n:groq_pct-->33.3<!--/n-->%<br>`original_research/reports/2026-03-12_comparative-llm-analysis/report_en.md:379`
- Informed consent and donor screening are specified in the protocol issue<br>No consent artefact is in the repository, and the protocol summary says some donors were on antibiotics<br>`ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/ISSUE_3_UPDATED.md:33`
- "This research uses technology protected by patent"<br>KZ 2025/1095.1 is an application, not a granted patent (the repository does not name the applicants); the repository itself says only "Filed"<br>`README.md:90` (archived)
- Expansion to 30 donors (issue 4)<br>A plan, priority Low<br>`README.md:311` (archived)

## Not yet done

*Item · State · Source*

- Clotting-time measurement (the preregistered primary outcomes)<br>Not in the repository<br>`OSF_PREREGISTRATION.md` (design), no data file
- Biochemical panel (fibrinogen, D-dimer, PT, APTT)<br>"In progress" / "In production"; no data<br>`README.md:273` (archived)
- Randomised blinding labels<br>Fixed order A/B/C; issue 7 "blind analysis protocol" is open<br>`original_research/scripts/llm_analysis/data.py:18`
- Specification of the channel 19 and 21 emitters<br>Not published here<br>`original_research/reports/experiment_protocol_en.md:15`
- Manuscript<br>Planned only<br>`ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/ISSUE_8_UPDATED.md:50`
- More donors (30)<br>Planned, priority Low<br>`README.md:311` (archived)

Chronology of the dated files: see the picture below. The "Complete" statuses of the previous README record that a document exists, not that a result is established.

<div align="center">
<a href="assets/diagrams/timeline.en.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/timeline-mobile.en.svg"><img src="assets/diagrams/timeline.en.svg" width="100%" alt="Seven dated rows: OSF preregistration dated 2026-01-25, four reports from 2026-02-25 to 2026-03-14, the README's last content update 2026-03-26, and a planned peer-reviewed paper for April-May 2026 with no manuscript in the repository"></picture></a>

<details><summary>Figure description</summary>

Seven dated rows: OSF preregistration 2026-01-25; four reports on 2026-02-25, 2026-02-26, 2026-03-12 and 2026-03-14; the README's last content update 2026-03-26; and, as a plan only, a peer-reviewed paper expected April-May 2026, for which the repository holds no manuscript.

</details>
</div>
