# Makale Kimlik, Dergi Grubu ve Tür Notu

- **Makale (TR):** *SQuAD 2.0'da Sızıntısız Eşik Kalibrasyonu ve Zor Dikkat Dağıtıcılarla Dayanıklılık: Kazançlar ve Sınırlar*
- **Makale (EN):** *Leakage-Free Threshold Calibration and Hard-Distractor Robustness on SQuAD 2.0: Gains and Limits*
- **Yazarlar:** Şengül Çöl Demir (ORCID: `0009-0002-3426-2829`), Ufuk Asil (ORCID: `0000-0001-6769-2097`)
- **Kurum:** Ostim Teknik Üniversitesi, Yazılım Mühendisliği Bölümü, Ankara, Türkiye

---

## 1. Hedef Dergi ve Grup Bilgisi

| Boyut | Bilgi |
| :--- | :--- |
| **Hedef Dergi** | *Computational Linguistics* (MIT Press / Association for Computational Linguistics — ACL) |
| **Çeyreklik (Quartile)** | **Q1** (*Linguistics* alanında 1. sıra; *Computer Science, Artificial Intelligence* alanında Q1) |
| **İndeks Grubu** | **Web of Science (SCIE, SSCI, AHCI)** ve **Scopus** |
| **Etki Metrikleri** | JIF ≈ **13,4** · CiteScore ≈ **28,8** |
| **Yayın Modeli / Ücret** | **Ücretsiz** (Diamond Open Access — APC yok) |
| **Başvuru Makale Türü** | **Regular Article / Long Paper** (Özgün Araştırma Makalesi; *Survey*, *Squib* veya *Position Paper* değil) |
| **Konu / Alan Grubu** | Doğal Dil İşleme (NLP) & Hesaplamalı Dilbilim — Bilgisayar Bilimleri / Yapay Zekâ *(Soru Yanıtlama, Kalibrasyon, Adversaryal Dayanıklılık, Değerlendirme Metodolojisi)* |

---

## 2. Makale Odağı: Ölçüm mü, Yöntem mi?

Bu çalışma ağırlıklı olarak **Ölçüm / Değerlendirme (Evaluation & Measurement / Empirical Analysis)** makalesidir; **yöntem** boyutu ikincildir.

### Neden "Ölçüm / Değerlendirme"?
1. **Ana katkı yeni bir mimari değil, doğru ölçüm protokolüdür:** Resmî geliştirme (`dev`) kümesinde eşik seçiminin yarattığı iyimser veri sızıntısını ve yalnızca cevaplanabilir sorularda yapılan dayanıklılık testlerinin gizlediği aşırı cevaplama yanlılığını ortaya koyar.
2. **Ölçüm araçları ve deneysel denetim protokolü sunar:** Makale-ayrık holdout, eşik belirsizliğini yansıtan iç içe bootstrap, altın cümlesi silinmiş cevaplanamaz adversaryal kontroller (`T3b`, `T4b`, `T5b`, `T7b`, `NQ-T3b`) ve üç turlu ön kayıtlı (*pre-registered*) sınama kurgusu oluşturur.
3. **Olumsuz ve sınır bulgularını şeffaf biçimde raporlar:** Doğrulayıcıların, kolay artırmanın, NQ eşik aktarımının ve %50 ikiz dengesinin hangi koşullarda kırıldığını gösterir (12 ön kayıtlı hipotez desteklenmez).

### Yöntem Boyutu Nerede?
- Etiketsiz Saerens-EM + Platt kalibrasyonu (`platt+ls`) ve **cevaplanamaz ikizlerle eğitim (`C7` / `R50`)** birer pratik yöntem müdahalesidir; ancak bunlar yeni bir SOTA modeli iddiasıyla değil, **ölçüm ve takas analizi** çerçevesinde değerlendirilir.

> **Kısa özet (form / hakem / sunum seçimi için):** Tek seçenek isteniyorsa **"Ölçüm / Değerlendirme (Evaluation & Measurement)"** işaretlenmelidir.
