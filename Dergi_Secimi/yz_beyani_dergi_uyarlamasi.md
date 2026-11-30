# Yapay zekâ beyanının dergiye göre uyarlanması

*Makale: SQuAD 2.0'da Sızıntısız Eşik Kalibrasyonu ve Zor Dikkat Dağıtıcılarla Dayanıklılık: Kazançlar ve Sınırlar.* Hazırlanma: 2026-11-24.

Makaledeki mevcut beyan iki dergi için de temel olarak doğru. Ancak iki dergi beyanın **nereye** konacağını ve **ne kadar ayrıntılı** olacağını farklı biçimde istiyor. Aşağıdaki metinler hazır; dergi kesinleşince makaleye işlerim. **Gönderimden önce danışmanınız onaylamalı.**

## Kurallar ne diyor?

| | Computational Linguistics (1. tercih) | Information Processing & Management (yedek) |
|---|---|---|
| Uygulanan politika | ACL Yayın Etiği Politikası. CL, politikanın kapsadığı "ACL venues" listesinde açıkça yer alıyor. | Elsevier "Generative AI policies for journals" (Haziran 2026 sürümü) |
| Yapay zekâ yazar olabilir mi? | Hayır | Hayır |
| Beyan nereye? | **Teşekkür (Acknowledgements)** bölümüne | Kaynakçadan hemen önce ayrı bir bölüme. **Kodda ve analizde kullanım ayrıca Yöntem bölümüne**, model adı ve sürümüyle |
| Ne kadar ayrıntılı? | Yapay zekâyla üretilen metnin **nerede** kullanıldığı belirtilmeli; yazarlar metnin doğruluğunun kontrol edildiğini göstermeli. Fikir önerisi alındıysa o da beyan edilmeli. | Araç adı, amacı ve yazar denetiminin kapsamı. Kod ve analiz için yeniden üretilebilir ayrıntı (model, sürüm, geliştirici). |
| Beyan gerektirmeyen | Yalnız yazım ve dilbilgisi denetimi; klavye tahmini | Yalnız yazım ve dilbilgisi denetimi |
| Ek not | ACL, araştırmada LLM gerekiyorsa açık modelleri teşvik ediyor (zorunlu değil). | Yazarlar istenirse yapay zekâ kullanım kaydını (istemler, çıktılar) sunabilmeli. Uydurma kaynak ret sebebi. |

**Kontrol edilemeyen:** MIT Press'in kendi yazar sayfaları otomatik erişimi engelledi. Gönderimden önce Computational Linguistics "Submission Guidelines" sayfasını tarayıcıdan açıp ek bir kural olup olmadığına bakın.

## Sizin açınızdan önemli fark

İki politika da mevcut beyandan **daha ayrıntılı** bir ifade istiyor:
- **ACL:** Metnin "nerede" yapay zekâ desteğiyle hazırlandığı yazılmalı. Bizim durumumuzda bu, bütün bölümlerin taslakları demek. Aşağıdaki metin bunu açıkça söylüyor.
- **Elsevier:** Kodda kullanılan model sürümleri istenir. Bunları köşeli parantezle bıraktım; Claude Code oturum kayıtlarından birlikte doldururuz.

Daha belirsiz bir ifade seçmek hakem ya da editör sorduğunda sorun çıkarır. Bu yüzden ayrıntılı sürümü öneriyorum.

## A. Computational Linguistics için (Acknowledgements bölümüne)

> **Acknowledgements.** [Teşekkürler, varsa.] The research topic was chosen by the authors; the research questions and the experimental plan were approved by the authors, and all stages were carried out under the authors' direction and supervision. An AI assistant (Claude, Anthropic; accessed through Claude Code) was used to develop and run the experiment code, to refine the experimental design and the pre-registered hypotheses, to analyse the results, and to draft the text of all sections of the manuscript and the supplementary material. Every number reported in the paper is linked to a released result file; the numbers were checked automatically against these files and by the authors, and the cited works were checked against their original sources. The authors reviewed, revised and approved all content and take full responsibility for it. Qwen2.5-7B-Instruct [45] was used only as an experimental baseline.

Türkçesi (kontrol için): Konu yazarlarca seçildi; araştırma soruları ve deney planı yazarlarca onaylandı, tüm aşamalar yazarların yönlendirmesi ve denetiminde yürütüldü. Deney kodunun geliştirilmesi ve çalıştırılması, deney tasarımının ve ön kayıtlı hipotezlerin ayrıntılandırılması, sonuçların analizi ve makale ile ek materyalin bütün bölümlerinin taslak metni için bir yapay zekâ asistanı (Claude, Anthropic; Claude Code üzerinden) kullanıldı. Makaledeki her sayı yayımlanan bir sonuç dosyasına bağlıdır; sayılar bu dosyalarla otomatik olarak ve yazarlarca, atıf yapılan eserler özgün kaynaklarıyla karşılaştırıldı. Yazarlar tüm içeriği gözden geçirdi, düzeltti ve onayladı; tüm sorumluluk yazarlardadır. Qwen2.5-7B-Instruct yalnız deneysel taban çizgisi olarak kullanıldı.

**İmzalamadan önce:** "checked ... by the authors" ve "revised" ifadeleri ancak `Dogrulama\Makale_Sayi_Dogrulama.pdf` kontrolünü ve okuma planını bitirdiyseniz doğrudur. Bitmediyse bu ifadeler çıkarılmalı.

## B. Information Processing & Management için

**1. Yöntem bölümüne (Bölüm 4.1 sonuna) eklenecek paragraf:**

> *Use of AI tools in the research process.* The experiment code (training, calibration, adversarial data generation and evaluation scripts) and the analysis scripts were developed and run with the assistance of an AI assistant (Claude [model sürümleri, ör. Claude Opus …], Anthropic, accessed through Claude Code, [ay–ay 2026]) under the authors' direction. The same model assisted in refining the experimental design and the pre-registered hypotheses, which were approved by the authors before the corresponding experiments were run. All code, configuration files, logs and result files will be released (see Data and code availability) so that every reported number can be reproduced independently of the AI tool.

**2. Kaynakçadan hemen önce ayrı bölüm (Elsevier şablonuna göre):**

> **Declaration of generative AI and AI-assisted technologies in the manuscript preparation process**
> During the preparation of this work, the authors used Claude (Anthropic) in order to draft and revise the text of the manuscript and the supplementary material from the authors' instructions and the result files. After using this tool, the authors reviewed and edited the content as needed and take full responsibility for the content of the published article. The use of AI tools in the research process is described in Section 4.1.

**Şekiller:**
- **Şekil 2 ve 3 (veri grafikleri):** Elsevier, veri grafiklerinde yapay zekâ kullanımına yalnız grafik doğrudan veriden türetiliyorsa izin veriyor ve aracın Yöntem bölümünde belirtilmesini istiyor. Bu iki şekil betiklerle doğrudan sonuç dosyalarından çiziliyor; koşul sağlanıyor ve yukarıdaki Yöntem paragrafı bunu kapsıyor.
- **Şekil 1 (deney akış şeması):** Açıklayıcı bir çizim. Elsevier, yapay zekâ desteğiyle hazırlanan açıklayıcı çizimlerin şekil altyazısında belirtilmesini istiyor. Altyazının sonuna şu cümle eklenmeli: "Diagram code drafted with Claude (Anthropic); the final figure was checked by the authors."
- **Grafik özet:** İstenirse genel amaçlı bir görsel üretim aracıyla yapılmamalı.

## Dergi seçilince yapılacaklar

1. Seçilen derginin metnini (A ya da B) makalenin İngilizce sürümüne işlerim. Türkçe sürüm ve Ek S1 de aynı biçimde güncellenir.
2. Mevcut "Declaration of generative AI use" bölümü kaldırılır ya da derginin istediği yere taşınır.
3. Kapak mektubuna bir cümle eklenir: "The use of AI assistance is disclosed in [Acknowledgements / Section 4.1 and the AI declaration]."
4. Elsevier seçilirse model sürümleri ve tarih aralığı oturum kayıtlarından doldurulur.
5. Gönderim formunda yapay zekâ sorusu varsa aynı içerikle cevaplanır.

## Kaynaklar

- ACL Publication Ethics Policy, §3.2.1 "Guidelines for Generative Assistance in Authorship": https://aclweb.org/adminwiki/images/f/fe/ACL_Publication_Ethics_Policy.pdf
- ACL 2023 Policy on AI Writing Assistance: https://2023.aclweb.org/blog/ACL-2023-policy/
- Elsevier, Generative AI policies for journals (Haziran 2026): https://www.elsevier.com/about/policies-and-standards/generative-ai-policies-for-journals
- Computational Linguistics, Submission Guidelines (erişilemedi, elle kontrol edilmeli): https://direct.mit.edu/coli/pages/submission-guidelines
