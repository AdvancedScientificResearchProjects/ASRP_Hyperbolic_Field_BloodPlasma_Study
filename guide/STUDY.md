**English | [Русский](STUDY.ru.md)**

[← Blood Plasma Study](../README.md) · [Guide index](README.md)

<div align="center">

# The study: what it is, design and protocol

</div>

## What this study is

This repository documents a **small, exploratory pilot** of the effect of hyperbolic-field emitters on blood plasma. <!-- claim:s-blood-plasma-study-definition-channels -->Plasma from <!--n:donors-->7<!--/n--> donors is split into an untreated control and two samples placed on emitters set to "channel 19" and "channel 21".<!-- /claim:s-blood-plasma-study-definition-channels --> <!-- claim:f-design-protocol-prereg-null-no-emitter-specification -->The channel names are labels only: the repository calls channel 19 "time acceleration" and channel 21 "time deceleration" and gives no frequency, power or geometry of the emitters.<!-- /claim:f-design-protocol-prereg-null-no-emitter-specification --> <!-- claim:s-blood-plasma-method-phone-led-photos -->After exposure the tubes are photographed with a phone on an LED panel, and the <!--n:photos-->101<!--/n--> photographs are scored by computer vision, vision models and LLM vision providers.<!-- /claim:s-blood-plasma-method-phone-led-photos -->

The hypothesis of the protocol issue is that hyperbolic-field exposure affects plasma coagulation dynamics through temporal modulation: a fast clot followed by lysis on channel 19, a delayed but dense clot on channel 21.<!-- /claim:f-design-protocol-prereg-hypothesis-temporal-modulation,f-issues-protocol-and-publication-primary-hypothesis-temporal-modulation --> <!-- claim:f-design-protocol-prereg-patent-first-biological-test -->The study is the first biological test of the emitters described in the patent application and the plasma branch of the 2026-2027 hyperbolic-field programme<!-- /claim:f-design-protocol-prereg-patent-first-biological-test --> (see [Publications, patent, preregistration](PUBLICATIONS.md)).

**What it is not.** There is no clotting-time, fibrinogen, D-dimer, PT or APTT measurement anywhere in the repository. Everything below the photographs is computed from pictures. The authors' own computer-vision report calls its best result "suggestive but inconclusive". <!-- claim:f-design-protocol-prereg-def-exploratory-pilot -->Read the study as hypothesis-generating, not as evidence that the field affects coagulation<!-- /claim:f-design-protocol-prereg-def-exploratory-pilot --> (see [Evidence](EVIDENCE.md)).

*Repository · Status*

- `Hyperbolic_Field_BloodPlasma_Study`<br>Active Research (self-declared; content last updated 26 March 2026)

**Organization:** Advanced Scientific Research Projects (ASRP), part of the ASRP ecosystem. The repository is public.

## Design and protocol

<div align="center">
<a href="assets/diagrams/study-design.en.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/study-design-mobile.en.svg"><img src="assets/diagrams/study-design.en.svg" width="100%" alt="Flow from left to right: donors, three conditions (control, channel 19, channel 21), photographs, three kinds of reader (classical CV rejected by the repository, CV and zero-shot models weak, LLM vision providers partly); a box lists what is not in the repository: clotting time, biochemistry, emitter specification"></picture></a>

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

**The protocol documents disagree** on several points (exposure time, tube type, centrifugation settings, anticoagulant)<!-- /claim:s-blood-plasma-protocols-disagree -->; the differences are listed on [Open questions](OPEN.md) and none is resolved here. <!-- claim:s-blood-plasma-prereg-design -->The preregistered design (OSF) is a mixed between- and within-donor design with 5-10 donors and 30-60 aliquots, primary outcomes clot-formation time and clot degradation rate, ANOVA with two-sided p below .05 and Tukey-Kramer comparisons.<!-- /claim:s-blood-plasma-prereg-design --> <!-- claim:f-design-protocol-prereg-null-registered-outcomes-not-measured -->The clot-time outcomes were never measured; the photographs stand in for them.<!-- /claim:f-design-protocol-prereg-null-registered-outcomes-not-measured -->

<a href="assets/diagrams/redraw-overview.en.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/redraw-overview-mobile.en.svg"><img src="assets/diagrams/redraw-overview.en.svg" width="100%" alt="Research overview: donors, plasma separation, exposure to channel 19, channel 21 and control, photography, AI/ML and statistics, reports"></picture></a>

<details><summary>Figure description</summary>

Flow chart. Blood donors, 7 patients, then plasma separation, then hyperbolic field exposure, which branches into four: time-lapse photography, channel 19 (time acceleration, claimed only), channel 21 (time deceleration, claimed only) and control (no exposure). Photography continues to AI/ML analysis, statistical analysis and scientific reports.

</details>

Original figure: <a href="../original_research/charts/mermaid/root_1.png"><code>original_research/charts/mermaid/root_1.png</code></a>

## Sample identification

Sample ID format: `{channel}.{patient}.{number}`.

| Component | Value | Meaning |
|---|---|---|
| Channel | 0 | Control, no irradiation |
| | 19 | Channel 19, label "time acceleration" |
| | 21 | Channel 21, label "time deceleration" |
| Patient | 1–7 | Donor number (the repository folders are called `patient-01` to `patient-07`) |
| Number | 1, 2 | Sequential sample number |

Examples: `0.2.1` is control sample 1 of donor 02, `19.2.1` is channel 19 sample 1 of donor 02, `21.7.2` is channel 21 sample 2 of donor 07. Donors appear only as numbers; no donor-level detail is reproduced on these pages.
