---
name: makale-sonrasi-denetim
description: >-
  Use this skill after drafting an academic manuscript to run a strict
  post-paper compliance audit on single-file LaTeX (.tex) manuscripts: verifies
  page limits (<=35 single-column), unified affiliations, author ORCIDs,
  standardized AI and Author Contribution declarations, <=3 contributions,
  Conclusion length exceeding Limitations with standalone readability, target
  journal citations, figure-language consistency, and table formatting quality.
---

# Makale Sonrası Denetim (Post-Paper Compliance Audit)

Bu skill, tamamlanmış bir akademik makaleyi dergi gönderimi öncesinde sistematik olarak denetlemek ve standartlaştırmak için kullanılır.

## Denetim Kontrol Listesi

1. **Dosya ve Format Bütünlüğü**
   - Makale tek bir `.tex` dosyasından oluşmalıdır (`\input` veya `\include` ile bölümlere ayrılmamalıdır).
   - Tek sütun düzende toplam sayfa sayısı **35 sayfayı** geçmemelidir; taşan tablolar/ayrıntılar Ek Materyal (Supplementary Material) dosyasına ayrılmalıdır.
   - Hedef dergi adı `\journal{...}` alanında tanımlı olmalıdır.

2. **Yazar Bilgileri ve Beyanlar**
   - Tüm yazarların **ORCID** numarası yer almalıdır.
   - Aynı kurumdaki yazarların **okul/kurum adresi** birebir aynı (`\affiliation[...]`) olmalıdır.
   - Standart **Yazar Katkıları (Author Contributions)** metni eklenmiş olmalıdır.
   - Standart **Yapay Zekâ Beyanı (Declaration of Generative AI Use)** metni eklenmiş olmalıdır.

3. **Abstract, Katkılar, Sınırlılıklar ve Sonuç**
   - **Katkılar (Contributions):** En fazla **3 madde** olmalıdır; benzer maddeler birleştirilmelidir.
   - **Sınırlılıklar (Limitations):** Geçerlilik tehditleri açık ve dürüst biçimde ele alınmalıdır.
   - **Sonuç (Conclusion):**
     - *"Bu çalışma ... amaçlamıştır"* / *"This study aimed to..."* akışıyla makaleyi baştan sona özetlemelidir.
     - Yalnızca Sonuç bölümünü okuyan bir okuyucu makalenin problemini, yöntemini, temel bulgularını ve çıkarımlarını tam olarak anlayabilmelidir.
     - Kelime/uzunluk bakımından **Sınırlılıklar bölümünden daha uzun** olmalıdır.
   - **Abstract / Özet:** Sonuç bölümüyle tam tutarlı, sayısal olarak doğrulanmış ve akıcı olmalıdır.

4. **Dergi İçi Atıflar**
   - Gönderilecek dergide yayımlanmış, konuyla doğrudan ilgili ve doğrulanmış (DOI/URL kontrollü) makalelere atıf yapılmış olmalıdır.

5. **Tablo, Şekil ve Çapraz Referans Tutarlılığı**
   - Tüm şekil ve tablolar `\ref{fig:...}` ve `\ref{tab:...}` ile referanslanmalıdır.
   - İngilizce makalede İngilizce görseller, Türkçe makalede Türkçe görseller kullanılmalıdır.
   - Sayısal biçimlendirme dil ile tutarlı olmalıdır (İngilizce `.`, Türkçe `,`).

## Otomatik Denetim Betiğini Çalıştırma

Proje kökünde aşağıdaki betiği çalıştırarak tüm kuralları otomatik kontrol edin:

```bash
python .agents/skills/makale-sonrasi-denetim/scripts/audit_paper.py LaTeX_Guncel/main_en.tex LaTeX_Guncel/refs_en.bib "Computational Linguistics"
python .agents/skills/makale-sonrasi-denetim/scripts/audit_paper.py LaTeX_Guncel/main_tr.tex LaTeX_Guncel/refs.bib "Computational Linguistics"
```

## Doğrulama

Betiğin çıktısında her madde için `[PASS]` veya beklenen tek eksik olan yazar ORCID yer tutucusu dışında `[FAIL]` kalmadığını doğrulayın.
