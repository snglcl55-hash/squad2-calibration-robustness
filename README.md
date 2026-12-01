# Leakage-Free Threshold Calibration and Hard-Distractor Robustness on SQuAD 2.0: Gains and Limits

[![Target Journal](https://img.shields.io/badge/Target%20Journal-Computational%20Linguistics%20(MIT%20Press)-1D4ED8?style=flat-square)](https://direct.mit.edu/coli)
[![Datasets](https://img.shields.io/badge/Datasets-SQuAD%202.0%20%7C%20AddSent%20%7C%20AdversarialQA%20%7C%20NQ-059669?style=flat-square)](#key-results)
[![Pre-Registered](https://img.shields.io/badge/Pre--Registration-3%20Rounds%20(SHA--256)-7C3AED?style=flat-square)](#protocol--pre-registration)
[![Antigravity Skills](https://img.shields.io/badge/Post--Paper%20Skills-Google%20Antigravity-EA580C?style=flat-square)](#google-antigravity-post-paper-skills)

**Authors:** Şengül Çöl Demir\* ([ORCID: 0009-0002-3426-2829](https://orcid.org/0009-0002-3426-2829)) · Ufuk Asil ([ORCID: 0000-0001-6769-2097](https://orcid.org/0000-0001-6769-2097))  
**Affiliation:** Department of Software Engineering, Ostim Technical University, Ankara, Türkiye

---

<p align="center">
  <img src="LaTeX_Guncel/figures/hero_chart_en.png" alt="Hero Chart: Hard Distractors Boost Adversarial F1 by +23 pts at the Cost of a Hidden Answering Bias" width="100%">
</p>

> **Why read the Conclusion?**  
> Hard-distractor training pushes SQuAD 2.0 adversarial F1 from **57.98 → 82.43 (+24.5 pts)**—a result that looks like a decisive triumph on standard answerable benchmarks. Yet the moment we delete the gold sentence and keep the distractor, that same model **stops abstaining** (**−22.6 pts** on SQuAD, **−72.8 pts** on Natural Questions). Pairing hard distractors with unanswerable twins restores abstention, while a strictly leakage-free holdout protocol reveals how much "progress" on dev disappears once threshold leakage and seed variance are removed.

---

## Key Takeaways at a Glance

1. **Leakage-free calibration works—but only modestly on F1, dramatically on ECE:** Fitting all decision rules on a 22-article holdout (never on `dev`) shows that Platt calibration with unlabeled Saerens-EM prior adaptation (`platt+ls`) beats the default rule in **8/14** runs (4/14 under nested bootstrap) with **zero significant losses**, roughly **halves ECE** (e.g., `4.33 → 2.02` on DeBERTaV3-base), and closes **67.8–90.0%** of the unanswerable-rate gap without labels. Under NQ domain shift, however, the prior transfers while the decision threshold fails non-inferiority in **4/6** runs.
2. **Verifiers add nothing over threshold tuning alone:** Neither a lightweight joint verifier head (`C3`) nor a separate external verifier (`C5`) beats threshold tuning on the null–span score difference `d` in the seed mean—and `C5` significantly degrades AddSent F1 in **3/3** seeds.
3. **Adversarial robustness hides a massive answering bias:** Exploratory hard distractors (`C6`) cut false abstentions on AddSent variants from **34.45% → 7.59%** and generalize to four AddSent-derived attacks (`T1, T4–T7`), yet fail non-inferiority on human-written AdversarialQA (`T2`) and collapse abstention by **11.61–33.97 pts** on deleted-gold unanswerable controls (`T3b, T4b, T7b`).
4. **Unanswerable twins fix the bias—with a dataset-dependent trade-off:** Full twins (`C7`, `r = 1.0`) eliminate answering bias across controls at a seed-sensitive AddSent cost (`0.40–4.09 F1`). A 50% twin ratio (`R50`) hits the best trade-off on SQuAD 2.0 (`80.94` AddSent F1, `91.56%` T3b abstention), but does not transfer to Natural Questions (`H14e` fails 0/3).
5. **Scale, Natural Questions, and LLMs confirm the pattern:** Both the adversarial gain and the answering-bias collapse replicate on **DeBERTaV3-large** and under from-scratch **Natural Questions** retraining, while zero-shot 4-bit **Qwen2.5-7B-Instruct** trails the encoders across all three pre-registered comparisons (`H13a–c`).

---

## Visual Overview

### 1. Leakage-Free Experimental Pipeline
<p align="center">
  <img src="LaTeX_Guncel/figures/sekil1_deney_hatti_en.png" alt="Leakage-Free Experimental Pipeline" width="92%">
</p>

### 2. Why Distractors Break Encoders: False Abstention Surge (2–8×)
<p align="center">
  <img src="LaTeX_Guncel/figures/sekil2_cekimserlik_en.png" alt="Abstention Rates on AddSent Original vs Variant Questions" width="92%">
</p>

### 3. Türkçe Özet Grafik (Hero Chart — TR)
<details>
<summary>Türkçe Hero Chart'ı görmek için tıklayın</summary>
<p align="center">
  <img src="LaTeX_Guncel/figures/hero_chart_tr.png" alt="Türkçe Hero Chart: Zor Dikkat Dağıtıcılar ve Dayanıklılık-Yanlılık Takası" width="100%">
</p>
</details>

---

## Key Results

### Table 1 · Clean SQuAD 2.0 Dev F1 & Unlabeled Calibration (`platt+ls`)
*3-seed mean ± SD (`C0`, `L1` single seed; `E*` 3-seed logit ensembles). True dev unanswerable rate: **50.07%** (holdout: **37.51%**).*

| Configuration | Default F1 | Tuned F1 | `platt+ls` F1 | Oracle F1 (upper bound) | Est. Prior $\hat{\pi}_t$ (%) | ECE: Platt → `platt+ls` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `C0` BERT-base | 73.57 | 73.35 | 73.92 | 74.56 | 46.03 | 8.68 → **4.12** |
| `C1` RoBERTa-base | 82.89 ± 0.12 | 83.15 ± 0.21 | 82.95 ± 0.06 | 83.51 ± 0.08 | 47.06 | 6.36 → **3.07** |
| `C2` DeBERTaV3-base | 88.45 ± 0.32 | 88.44 ± 0.19 | 88.57 ± 0.27 | 88.87 ± 0.10 | 48.22 | 4.33 → **2.02** |
| `C3` + Joint verifier | 88.41 ± 0.21 | 88.57 ± 0.27 | 88.57 ± 0.16 | 88.92 ± 0.17 | 48.26 | 4.27 → **2.00** |
| `C4` + Easy augmentation | 88.22 ± 0.11 | 88.56 ± 0.26 | 88.43 ± 0.07 | 88.75 ± 0.10 | 48.46 | 4.12 → **1.85** |
| `C5` C2 + External verifier | 88.45 ± 0.32 | 88.44 ± 0.19 | 88.57 ± 0.27 | 88.87 ± 0.10 | — | — |
| `C6` + Hard distractors | 88.52 ± 0.07 | 88.64 ± 0.19 | 88.64 ± 0.19 | 88.88 ± 0.06 | — | — |
| `L1` DeBERTaV3-large | 91.22 | 91.22 | 91.21 | 91.65 | 48.81 | 3.21 → **1.35** |
| `E2` Ensemble (C2) | 88.78 | 89.18 | 88.96 | 89.31 | — | — |
| `E3` Ensemble (C3) | 88.98 | 88.76 | 89.12 | 89.39 | — | — |
| `E6` Ensemble (C6) | 89.04 | 89.12 | 89.09 | 89.21 | — | — |

---

### Table 2 · Mechanism Ablations & Twin-Ratio Trade-off (SQuAD 2.0, Retrained 3-Seed Mean ± SD)
*Higher is better across every metric. `R50` achieves the best SQuAD balance (`H9d` passed 3/3).*

| Arm | Training Examples | Clean Dev F1 | AddSent F1 | T1 (Start Pos.) F1 | T3b Unanswerable Abstention (%) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `C3` Baseline | 123,241 | 88.63 ± 0.34 | 59.49 ± 2.22 | 55.00 ± 3.57 | 89.34 ± 0.36 |
| `C3+dup` (Volume control) | 137,770 | 88.50 ± 0.11 | 60.74 ± 2.14 | 53.78 ± 3.11 | 88.63 ± 1.69 |
| `C6` Hard distractors | 137,770 | 88.45 ± 0.47 | **82.30 ± 0.36** | **81.55 ± 0.49** | **66.70 ± 5.47** *(−22.6 pts)* |
| `C6-end` (Fixed end pos.) | 137,770 | 88.66 ± 0.16 | 83.71 ± 1.49 | 60.22 ± 5.20 *(collapses)* | 68.51 ± 6.09 |
| `C6-type` (Opposite type) | 137,943 | 88.56 ± 0.29 | 80.18 ± 0.72 | 76.80 ± 1.33 | 76.25 ± 1.93 |
| `R00` (`r = 0.00`) | 150,499 | 88.56 ± 0.17 | 81.04 ± 2.22 | 80.87 ± 2.12 | 74.08 ± 6.43 |
| `R25` (`r = 0.25`) | 150,499 | 88.38 ± 0.43 | 81.60 ± 1.46 | 80.82 ± 1.43 | 89.54 ± 1.14 |
| **`R50` (`r = 0.50` ★)** | 150,499 | 88.53 ± 0.11 | **80.94 ± 0.69** | **79.76 ± 1.38** | **91.56 ± 0.68** |
| `C7` (`r = 1.00`, Full twins) | 150,499 | 88.64 ± 0.02 | 78.98 ± 1.10 | 77.77 ± 2.04 | **93.28 ± 0.65** |

---

### Table 3 · Out-of-Family Attacks & Gold-Deleted Controls (3-Seed Mean; LLM-Z Single Run)
*`T4–T7`: adversarial F1. `T4b, T5b, T7b`: abstention (%) on gold-deleted, distractor-kept unanswerable controls.*

| Arm | T4 Antonym | T5 AddAny-like | T6 Paraphrase | T7 Two Distractors | T4b Abst. (%) | T5b Abst. (%) | T7b Abst. (%) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `C2` Baseline | 31.35 | 81.77 | 45.59 | 50.09 | 87.40 | 65.47 | 93.98 |
| `C3` + Verifier | 30.35 | 82.13 | 45.39 | 51.21 | 86.92 | 60.36 | 93.12 |
| `C6` Hard distractors | **84.94** | **89.66** | **66.30** | **77.51** | **55.18** | **35.53** | **78.82** |
| `C7` Full twins | 78.69 | 85.81 | 61.14 | 73.12 | **96.49** | **94.37** | **92.69** |
| `R50` 50% twins | 80.50 | 87.15 | 63.10 | 73.42 | 93.46 | 91.38 | 91.72 |
| `LLM-Z` Qwen2.5-7B (4-bit) | — | — | — | — | 74.64 | 72.93 | 77.74 |

---

## Protocol & Pre-Registration

| Round | Date | Scope | Key Outcome |
| :---: | :---: | :--- | :--- |
| **Round 1** | 2026-10-10 | Start-position (`T1`), human AdversarialQA (`T2`), deleted-gold control (`T3b`), full twins (`C7`) | `H1, H4a, H4c` passed; `H2, H3, H4b, H4d` failed |
| **Round 2** | 2026-10-18 | Controlled prior shift (`H5`), 4 new attacks (`H6–H7`), mechanism (`H8`), twin ratios (`H9`), 5-seed replication (`H10`), DeBERTaV3-large (`H11`), NQ transfer (`H12`) | `H5b, H6a–e, H7a–c, H8a/b/d, H9a/d, H10a/b, H11a/b, H12b` passed; `H5a, H8c, H9b, H10c, H11c, H12a` failed |
| **Round 3** | 2026-10-27 | Zero-shot LLM comparison (`H13`), from-scratch Natural Questions training (`H14`) | `H13a–c, H14a–c` passed; `H14d, H14e` failed |

---

## Repository Structure

```text
Kalibrasyon_Dayaniklilik_SQuAD2/
├── README.md                                        # Project showcase (Hero Chart + polished tables)
├── .agents/
│   └── skills/                                      # Google Antigravity Post-Paper Skills
│       ├── makale-sonrasi-denetim/                  # Automated compliance audit skill + audit_paper.py
│       ├── dergi-atif-ekleyici/                     # Target-journal verified citation integration skill
│       └── readme-ve-gorsel-parlatma/               # Hero Chart, figure & table polishing skill + generate_figures.py
├── LaTeX_Guncel/                                    # Updated, submission-ready single-file LaTeX package
│   ├── main_en.tex                                  # English manuscript (single .tex, <=35 pp., CL-ready)
│   ├── main_tr.tex                                  # Turkish manuscript (single .tex, <=35 pp.)
│   ├── refs_en.bib & refs.bib                       # Verified bibliographies (+3 Computational Linguistics articles)
│   ├── supplementary_s1_en.tex & _tr.tex            # Extended Supplementary Material S1
│   ├── highlights_en.txt & highlights_tr.txt        # Manuscript highlights
│   └── figures/                                     # 300-DPI language-matched EN & TR figures + Hero Charts
└── Dergi_Secimi/                                    # Journal comparison, AI policy notes & original LaTeX archive
```

---

## Google Antigravity Post-Paper Skills

All post-paper workflows are packaged as reusable **Google Antigravity Skills** under `.agents/skills/`:

| Skill | Purpose | Verification Command |
| :--- | :--- | :--- |
| `makale-sonrasi-denetim` | Audits single-file `.tex` structure, ORCID & unified affiliation, standardized AI & Author Contributions declarations, `≤ 3` contributions, `Conclusion > Limitations`, target-journal citations, and dynamic references | `python .agents/skills/makale-sonrasi-denetim/scripts/audit_paper.py LaTeX_Guncel/main_en.tex LaTeX_Guncel/refs_en.bib "Computational Linguistics"` |
| `dergi-atif-ekleyici` | Discovers and strictly verifies (DOI/URL/ACL Anthology) peer-reviewed articles from the target journal before citing | Verified against ACL Anthology & MIT Press DOIs (`10.1162/coli_a_*`) |
| `readme-ve-gorsel-parlatma` | Regenerates 300-DPI EN/TR Hero Charts & language-matched figures and keeps all tables aligned | `python .agents/skills/readme-ve-gorsel-parlatma/scripts/generate_figures.py` |

---

## Citation

```bibtex
@article{coldemir2026calibration,
  title   = {Leakage-Free Threshold Calibration and Hard-Distractor Robustness on {SQuAD} 2.0: Gains and Limits},
  author  = {{\c{C}}{\"o}l Demir, {\c{S}}eng{\"u}l and Asil, Ufuk},
  journal = {Manuscript prepared for Computational Linguistics},
  year    = {2026}
}
```
