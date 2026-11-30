---
name: dergi-atif-ekleyici
description: >-
  Use this skill when preparing a manuscript for a specific target journal to
  discover, verify, and integrate real peer-reviewed articles published in that
  exact journal. Enforces strict anti-hallucination verification (DOI, URL,
  volume, issue, pages, and authors checked against authoritative indexes such
  as ACL Anthology, Crossref, or publisher pages) before updating .bib and .tex.
---

# Dergi İçi Atıf Ekleyici (Target-Journal Citation Integrator)

Gönderilecek dergide yayımlanmış ilgili makalelere atıf yapılmaması, akademik dergilerde sık karşılaşılan bir ret veya majör revizyon sebebidir. Bu skill, hedef dergiden **gerçek, doğrulanmış ve bilimsel olarak anlamlı** atıflar eklemek için izlenecek adımları tanımlar.

## Adımlar

1. **Mevcut Kaynakçayı Tara**
   - `.bib` dosyasındaki `journal = {...}` alanlarını kontrol et.
   - Hedef dergiden hâlihazırda kaç makaleye atıf yapıldığını say.

2. **Hedef Dergide İlgili Makaleleri Ara**
   - Yalnızca hedef derginin resmî arşivi veya güvenilir indeksler üzerinden arama yap:
     - *Computational Linguistics*: `aclanthology.org/volumes/*.cl-*` veya DOI öneki `10.1162/coli_a_`
     - *Elsevier / Springer / IEEE*: Resmî yayıncı sayfası veya Crossref/DBLP kayıtları
   - Makalenin ana temalarıyla (ör. soru yanıtlama, kalibrasyon, adversaryal dayanıklılık, yeniden üretilebilirlik, veri kalitesi) doğrudan örtüşen **3–6 makale** seç.

3. **Sıfır Uydurma Doğrulaması (Strict Verification)**
   - Her aday makalenin birincil sayfasını okuyarak şu alanları birebir doğrula:
     - Yazar adları ve sırası
     - Tam başlık
     - Dergi adı, cilt (`volume`), sayı (`number`), sayfa aralığı (`pages`), yıl (`year`)
     - `doi` ve `url`
   - Birincil kaynaktan doğrulanamayan hiçbir referansı `.bib` dosyasına ekleme.

4. **Doğal ve Bilimsel Entegrasyon**
   - Kayıtları hem `refs_en.bib` hem `refs.bib` dosyalarına tutarlı anahtarlarla ekle.
   - Atıfları yalnızca listelemek yerine **İlgili Çalışmalar (Related Work)**, **Tartışma (Discussion)** veya **Sınırlılıklar (Limitations)** bölümlerinde makalenin kendi bulgularıyla kıyaslayarak konumlandır.
   - `.bib` dosyasına eklenen her yeni anahtarın `.tex` içinde en az bir kez `\citep{...}` veya `\citet{...}` ile çağrıldığını doğrula.

## Doğrulama

- Tüm yeni eklenen BibTeX kayıtlarında `journal` alanı hedef dergiyle birebir eşleşmelidir.
- `.tex` içinde tanımlanmamış veya `.bib` içinde kullanılmamış yeni atıf anahtarı kalmamalıdır.
