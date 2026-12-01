---
name: readme-ve-gorsel-parlatma
description: >-
  Use this skill to polish all manuscript tables, figures, and the project
  README to publication-grade standards. Generates an eye-catching Hero Chart
  that summarizes core findings at a glance, ensures language-matched figures,
  aligns every LaTeX and Markdown table obsessively, and builds a compelling
  README that motivates readers to inspect the Conclusion and full paper.
---

# README, Hero Chart ve Tablo/Grafik Parlatma

Bu skill, makale sonrası vitrini (README, Hero Chart, LaTeX tabloları ve şekilleri) okuyucuda hemen *"bir de sonucu okuyayım"* heyecanı uyandıracak düzeyde düzenli ve görsel açıdan kusursuz hâle getirir.

## Adımlar

1. **Obsesif Tablo Denetimi (LaTeX ve Markdown)**
   - Tüm LaTeX tablolarında `booktabs` (`\toprule`, `\midrule`, `\bottomrule`) yapısını, sayısal sütunlarda sağa hizalamayı (`r`), metin sütunlarında sola hizalamayı (`l`/`X`) ve başlık hizalamalarını kontrol et.
   - Metin içi tablo/şekil göndermelerinde elle yazılmış numaralar (`Table 1`, `Figure 2`) yerine `\ref{tab:1}`, `\ref{fig:2}` kullan.
   - Ondalık ayırıcıları dile göre tekilleştir (İngilizce `.`, Türkçe `,`), eksi işaretlerinde matematiksel `$-$`, aralık tirelerinde en-dash (`--`) kullan.
   - Markdown tablolarında sütun genişliklerini ve birim/yüzde biçimlerini tutarlı kıl.

2. **Dil Eşleşmeli Şekiller**
   - İngilizce `.tex` dosyasındaki tüm şekiller İngilizce etiketli, Türkçe `.tex` dosyasındaki tüm şekiller Türkçe etiketli olmalıdır.
   - Her şekil en az 300 DPI çözünürlükte, renk körü dostu paletle, üst üste binmeyen (non-overlapping) etiketlerle ve doğrudan kaynak sonuç verileriyle üretilmelidir.

3. **Hero Chart Üretimi**
   - Makalenin ana gerilimini/bulgusunu tek bakışta anlatan, çok panelli bir **Hero Chart** üret (`figures/hero_chart_en.png` ve `figures/hero_chart_tr.png`).
   - Kullanılan her sayı makaledeki doğrulanmış sonuç tablolarıyla birebir eşleşmelidir; hiçbir veri uydurulmaz.
   - Üretilen grafikleri görsel olarak açıp taşma, kırpılma veya okunabilirlik sorunu olmadığını kontrol et.

4. **README.md Kurgusu**
   - En üstte başlık, hedef dergi/durum rozetleri ve doğrudan **Hero Chart** yer almalıdır.
   - Hero Chart'ın hemen altında, okuyucuyu Sonuç bölümüne çeken 3–4 maddelik çarpıcı **Temel Bulgular (Key Takeaways)** özeti bulunmalıdır.
   - Ana sonuç tabloları, klasör haritası, makale sonrası Antigravity skill'leri ve BibTeX alıntı bloğu temiz biçimde sunulmalıdır.

## Doğrulama

- Üretilen tüm PNG dosyaları açılarak görsel olarak doğrulanmalıdır.
- README içindeki tüm dosya bağlantıları ve görsel yolları gerçek dosya yollarıyla eşleşmelidir.
