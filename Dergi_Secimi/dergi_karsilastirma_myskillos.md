# Dergi önerilerinin karşılaştırması

*Makale: SQuAD 2.0'da Sızıntısız Eşik Kalibrasyonu ve Zor Dikkat Dağıtıcılarla Dayanıklılık: Kazançlar ve Sınırlar (30 sayfa, Türkçe ve İngilizce)*

Bu belgede iki kaynak karşılaştırılıyor:
- paper.myskillos.com sitesinin makaleye önerdiği 10 dergi (25 Kasım 2026)
- kendi dergi araştırmamız (14 Ekim 2026, Dergi_Secimi.pdf)

Çeyreklik (Q) ve etki faktörleri gönderimden önce JCR'den kontrol edilmeli.

## Özet

- Sitenin listesi bizim listemizle büyük ölçüde örtüşüyor.
- Sıralamalar farklı. Site skoru büyük ölçüde değerlendirme hızına ve EKUAL ücretsizliğine göre veriyor. Yalnız kapsam uyumuna bakılırsa sıra şöyle: TACL (9,2), Computational Linguistics (7,8), TMLR (7,3), JMLR (7,2).
- Bizim listemizde olmayan yeni ve güçlü aday **TMLR (Transactions on Machine Learning Research)**.

## Önerilen sıra

| Sıra | Dergi | Düzey | Ücret | Neden |
|---|---|---|---|---|
| 1 | **Computational Linguistics** (MIT Press) | Q1 | Ücretsiz, açık erişim | Tam NLP dergisi; 30–40 sayfa kabul ediyor, makale kısaltılmadan sığıyor |
| 2 | **Information Processing & Management** (Elsevier) | Q1 | Abonelik modeliyle ücretsiz | Saygın ve kapsama yakın; seçici olduğu için ret riski var |
| 3a | **Machine Learning** (Springer) | Q1 (site) / Q2 (bizim araştırmamız) | Abonelik modeliyle ücretsiz | WoS SCIE; ilk dönüş 5 gün. Dergi yeni yöntem öneren makaleler yayımladığı için kapsam riski var |
| 3b | **TMLR** | Q2 (site) | Ücretsiz, açık erişim | Hakemler yeniliğe değil iddiaların kanıtla desteklenmesine bakıyor; olumsuz bulguları da raporlayan makaleye uygun. WoS çekirdeğinde olmayabilir, kontrol edilmeli |

3a ile 3b arasındaki seçim, WoS indeksinin bizim için ne kadar önemli olduğuna bağlı.

## Sitenin önerdiği 10 derginin değerlendirmesi

| Site sırası | Dergi | Site: Q / kapsam / ücret | Değerlendirmemiz |
|---|---|---|---|
| 1 | Machine Learning | Q1 · 6,6 · EKUAL ile ücretsiz | Yedek seçenek. Kapsam riski var; JCR'de Q2 olabilir |
| 2 | Applied Intelligence | Q2 · 5,6 · EKUAL ile ücretsiz | Uygulama odaklı; ilk dönüş yaklaşık 45 gün. Alt sıralar için güvenli yedek |
| 3 | TACL | Q1 · 9,2 · ücretsiz | Kapsamı en uygun dergi, ama sayfa sınırı 10; makalenin üçte birine inmesi gerekir |
| 4 | JMLR | Q1 · 7,2 · – | Ücretsiz ama çok seçici; teori ve yeni yöntem ağırlıklı. Uygun değil |
| 5 | Computational Linguistics | Q1 · 7,8 · ücretsiz | **İlk tercih** |
| 6 | Language Resources and Evaluation | Q1 · 7,0 · 3.490 USD (isteğe bağlı) | Değerlendirme yöntemlerine odaklı, protokolümüze uygun. Etki faktörü 2,0; JCR çeyreği daha düşük olabilir |
| 7 | IEEE/ACM TASLP | Q1 · 6,2 · 2.495 USD (isteğe bağlı) | Uygun değil: 13 sayfa sınırı, aşılırsa sayfa başına ücret |
| 8 | TMLR | Q2 · 7,3 · ücretsiz | **Yeni güçlü aday** (yukarıya bakın) |
| 9 | IEEE Access | Q1 · 5,5 · 2.075 USD | Ücretli; JCR'de muhtemelen Q2. Gerek yok |
| 10 | Information Processing & Management | Q1 · 5,0 · abonelik modeliyle ücretsiz | **İkinci tercih** |

## Sitenin verilerinde dikkat edilmesi gerekenler

- **WoS sütunu:** Yalnız Springer dergilerinde dolu. Computational Linguistics ve Information Processing & Management da WoS'ta, ama sitede boş görünüyor.
- **Çeyreklikler:** Çoğu muhtemelen Scopus çeyreği; JCR çeyreği farklı olabilir. Örneğin Machine Learning'in etki faktörü 4,9 ve bizim araştırmamızda JCR Yapay Zekâ kategorisinde Q2 görünüyordu.
- **EKUAL:** Springer'in 2026 açık erişim kotası Haziran'da doldu. Ama abonelik modelinde (kapalı erişim) yayın zaten ücretsiz olduğu için bu bir sorun değil. Computational Linguistics, TACL ve TMLR'de "EKUAL: HAYIR" görünmesi de dezavantaj değil, çünkü bu dergiler tamamen ücretsiz.
- **Skorlar:** Uygunluk skorları sitenin kendi yapay zekâ modeliyle üretiliyor. "Yönteminize kısaltma verin" gibi öneriler yeni yöntem önermeyen makalemize uymuyor.

## Ortak kural

Aynı çalışma yalnız bir dergiye ve tek dilde gönderilebilir. Türkçe ve İngilizce sürümleri iki ayrı dergiye göndermek mükerrer yayın sayılır.
