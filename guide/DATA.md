**English | [Русский](DATA.ru.md)**

[← Blood Plasma Study](../README.md) · [Guide index](README.md)

<div align="center">

# Data and photographs

</div>

## Data and photographs

The dataset is <!--n:photos-->101<!--/n--> photographs of plasma tubes from <!--n:donors-->7<!--/n--> donors, <!--n:pdfs-->11<!--/n--> scanned protocol PDFs, and per-donor logs.<!-- /claim:f-design-protocol-prereg-obs-dataset-101-photos-7-donors --> <!-- claim:s-blood-plasma-counts-rederived -->The counts were re-derived from the per-donor `analysis.json` files and the file tree (`tools/facts.py`) and agree with the figures of the research folder README.<!-- /claim:s-blood-plasma-counts-rederived --> The raw material is sensitive (see [Ethics](ETHICS.md)): per-donor logs carry blood group and minute-level times, so this page gives aggregates only.

<div align="center">
<a href="assets/diagrams/units.en.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/units-mobile.en.svg"><img src="assets/diagrams/units.en.svg" width="100%" alt="Four boxes left to right: donors, the independent unit and fewer than ten; photographs, many per donor and not independent; blinded triplets from five donors; blinded runs, repeats of the same triplets by four providers"></picture></a>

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

**The time-lapse rows describe a planned system, not the dataset.** What the repository holds is <!--n:photos-->101<!--/n--> still photographs, not a 24-48 hour series<!-- /claim:f-design-protocol-prereg-null-timelapse-not-in-dataset -->; time-lapse is also listed as a future recommendation (see [Open questions](OPEN.md)).

### Photo categories

The previous README listed these categories of the <!--n:photos-->101<!--/n--> photographs:

| Category | Count · Description |
|---|---|
| Labeled single-channel | <!-- claim:f-design-protocol-prereg-obs-photo-categories-40-15-34-12 -->40 photos<br>13 control, 14 channel 19, 13 channel 21<!-- /claim:f-design-protocol-prereg-obs-photo-categories-40-15-34-12 --> |
| EXIF-inferred single-channel | 15 photos<br>One donor, channel inferred from camera timestamps |
| Multi-channel comparison | 34 photos<br>2-6 tubes per photo, 75 tubes total |
| Unclassified | 12 photos<br>No protocol label available |

The categories add up to 101 photographs. <!-- claim:f-design-protocol-prereg-obs-single-channel-67-vs-40 -->The CV report counts the same photographs as 67 single-channel and 34 multi-tube, so the single-channel figure depends on whether EXIF-inferred photos are included.<!-- /claim:f-design-protocol-prereg-obs-single-channel-67-vs-40 -->

### Browse the photographs

Photographs are kept per donor in `original_research/data/patient-XX/photos/` (`original/` holds the HEIC files, `jpg/` the converted copies). Open [`original_research/data/`](../original_research/data/) to browse; each donor folder also holds the protocol PDFs, `metadata.json` (EXIF) and `en/` and `ru/` logs.

Browse all photographs (anonymous donor codes and counts):

- [original_research/data/patient-01/photos/](../original_research/data/patient-01/photos/) — <!-- claim:s-blood-plasma-photos-per-donor -->Patient 01 (13 photos)<!-- /claim:s-blood-plasma-photos-per-donor -->
- [original_research/data/patient-02/photos/](../original_research/data/patient-02/photos/) — Patient 02 (25 photos)
- [original_research/data/patient-03/photos/](../original_research/data/patient-03/photos/) — Patient 03 (16 photos)
- [original_research/data/patient-04/photos/](../original_research/data/patient-04/photos/) — Patient 04 (4 photos)
- [original_research/data/patient-05/photos/](../original_research/data/patient-05/photos/) — Patient 05 (10 photos)
- [original_research/data/patient-06/photos/](../original_research/data/patient-06/photos/) — Patient 06 (3 photos)
- [original_research/data/patient-07/photos/](../original_research/data/patient-07/photos/) — Patient 07 (30 photos)

### Data volume

*Data type · Volume · Location*

- Total photos<br><!--n:photos-->101<!--/n--> images<br>`original_research/data/patient-XX/photos/`
- PDF protocols<br>~637 MB per the previous README (<!--n:pdfs-->11<!--/n--> files; <!-- claim:s-blood-plasma-pdf-volume --><!--n:pdf_mb-->667<!--/n--> MB in decimal units, about 636 MiB<!-- /claim:s-blood-plasma-pdf-volume -->)<br>`original_research/data/patient-XX/`
- Jupyter notebooks<br><!--n:notebook_mb-->42.9<!--/n--> MB<br>`original_research/notebooks/`
- JSON analysis files<br>~1.2 MB<br>`original_research/data/patient-XX/en/`, `original_research/processed/`
- LLM result files<br><!--n:result_files-->47<!--/n--> files in <!--n:result_folders-->48<!--/n--> folders<br>`original_research/results/`
- Per-photo ML outputs<br><!--n:ml_result_files-->102<!--/n--> files<br>`original_research/scripts/cv_analysis/ml_results/`
- Reports<br><!--n:reports_dated-->4<!--/n--> dated reports plus the protocol<br>`original_research/reports/`

The protocol PDFs (19.7 to 93.5 MB each) <!-- claim:s-blood-plasma-git-blobs-tree-size -->are ordinary Git blobs, not Git LFS; the working tree is about 1.8 GB<!-- /claim:s-blood-plasma-git-blobs-tree-size -->. Folder layout: see [Navigation and structure](NAVIGATION.md).

## More figures redrawn from the previous README and the programme issues

Each figure below was a Mermaid PNG; it is redrawn with the same content and the original stays in the repository.

<div align="center">
<a href="assets/diagrams/redraw-data-photos.en.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/redraw-data-photos-mobile.en.svg"><img src="assets/diagrams/redraw-data-photos.en.svg" width="100%" alt="Pie chart of 101 photographs by anonymous donor code, Patient 01 to 07"></picture></a>

<details><summary>Figure description</summary>

Pie chart of 101 photographs by anonymous donor code: Patient 01 13, 02 25, 03 16, 04 4, 05 10, 06 3, 07 30 photographs.

</details>

Original figure: <a href="../original_research/charts/mermaid/data_1.png"><code>original_research/charts/mermaid/data_1.png</code></a> · <a href="../ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/charts/mermaid/advdataretry_1.png"><code>ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/charts/mermaid/advdataretry_1.png</code></a>
</div>

<div align="center">
<a href="assets/diagrams/redraw-data-dates.en.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/redraw-data-dates-mobile.en.svg"><img src="assets/diagrams/redraw-data-dates.en.svg" width="100%" alt="Seven collection dates with photograph counts per donor code"></picture></a>

<details><summary>Figure description</summary>

Seven boxes joined by arrows: Jan 24 P01 13 photographs, Jan 28 P02 25, Jan 29 P03 16, Jan 30 P04 4, Jan 31 P05 10, Feb 01 P06 3, Feb 07 P07 30.

</details>

Original figure: <a href="../original_research/charts/mermaid/data_4.png"><code>original_research/charts/mermaid/data_4.png</code></a> · <a href="../ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/charts/mermaid/advdata_2.png"><code>ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/charts/mermaid/advdata_2.png</code></a>
</div>
