# Gemini & Antigravity Mühendislik ve Üretim Anayasası (`CONSTITUTION.md`)

Bu doküman, `gemini-best-practice-skills` reposundaki tüm kuralların, model yönlendirme kararlarının ve 16 uzmanlık yeteneğinin arkasındaki **kuramsal mimariyi** tanımlar. Ajanlar her turda kök dizindeki yalın [`AGENTS.md`](./AGENTS.md) (`< 60` satır) dosyasını okur; mimari gerekçeler ve sistem tasarımı ilkeleri ise bu anayasada kayıtlıdır.

---

## Madde 1 — Koşum Takımı Kuramı (The Harness Theorem)

Bir temel modelin (Gemini 4 Carbon / Neon) ham zekası sabit olsa bile ürettiği sonuç, içinde çalıştığı **koşum takımının (harness)** yetenekleriyle çarpılır:
- **Tarayıcı Sohbet Penceresi:** Şefi boş bir odada tek bir mikrodalga fırınla bırakmaktır. Dosya ağacını göremez, kendi kodunu derleyemez, tarayıcıda mobil taşmayı test edemez ve hatalarını kendi kendine düzeltemez.
- **Tam Donanımlı Antigravity Harness:** Aynı şefe tam teşekküllü bir mutfak, yerel GPU araçları (`FFmpeg`, `ComfyUI`, `Demucs`, `ADB`), canlı tarayıcı denetçisi (`browser`), çoklu ajan orkestrasyonu (`run_workflow`, `/swarm`) ve deterministik güvenlik kancaları (`hooks.json`) vermektir.

**Kural:** Hiçbir üretim görevi soyut metin sohbetinde bırakılmaz; her çıktı kendi doğrulama döngüsüyle (derleme, test, ekran görüntüsü, LUFS ölçümü veya su geçirmez manifold kontrolü) kanıtlanır.

---

## Madde 2 — Bağlam Entropisi ve Aşamalı Açılım (Progressive Disclosure)

Büyük dil modellerinde sistem istemine (system prompt) yığılan her gereksiz kural satırı, dikkat (attention) dağılımında sinyal-gürültü oranını düşürür ve her araç turunda tekrar tekrar faturalandırılır.

1. **Her Zaman Açık Katman (`AGENTS.md` <= 60 Satır):** Yalnızca proje dizin haritası, doğrulama komutları, model yönlendirme tablosu ve 4-5 pazarlıksız güvenlik kuralı burada yaşar.
2. **İhtiyaç Anında Açılan Katman (`skills/<ad>/SKILL.md` <= 150 Satır):** Ajan başlangıçta yalnızca yeteneklerin `name` ve `description` özetlerini görür. Yalnızca görev ilgili disipline girdiğinde tam `SKILL.md` belleğe alınır.
3. **Derin Referans ve Yürütülebilir Betik Katmanı (`references/` & `scripts/`):** Uzun parametre tabloları `references/` altında, karmaşık kabuk/DSP/API zincirleri ise `scripts/` altında sıfır bağlam maliyetiyle tutulur.

---

## Madde 3 — Örtük Önek Önbelleği Fiziği (Implicit Prefix Cache Physics)

Gemini 4 mimarisinde örtük bağlam önbelleği (implicit context caching), ardışık turlarda paylaşılan önek (prefix) üzerinden **%90 ile %95 arasında girdi token indirimi** sağlar. Ancak:

- **`thinking_level` Serileştirme Yasası:** Gemini 4 isteklerinde `thinking_level` parametresi, önek dizisinin en başında serileştirilir. Uzun bir kodlama veya araştırma oturumunun ortasında düşünme eforunu (`High` -> `Low` veya tersi) değiştirmek, önbellek anahtarını baştan bozar ve tüm geçmiş bağlamın tam fiyattan yeniden işlenmesine yol açar.
- **Mimari Çözüm:** Ana oturumun düşünme seviyesini sabit tutun; farklı efor veya model gerektiren alt görevleri `Orchestrator` üzerinden veya `invoke_subagent` / `run_workflow` ile izole alt ajanlara devredin.

---

## Madde 4 — Sistem-1 / Sistem-2 Bilişsel Ayrımı (`gemini-decision-2`)

İnsan bilişindeki hızlı sezgisel yargı (Sistem-1) ile derin analitik üretim (Sistem-2) ayrımı, ajan mimarisinde de birebir uygulanmalıdır:

- **Sistem-1 (`gemini-decision-2`):** Evet/Hayır uygunluk kontrolü (`noul` `[0, 1]`), kategori seçimi (`choice`) ve 1-10 kalite rubriği puanlaması (`score`) görevlerinde tek kelime metin üretmez (**`0` output token**, ~600ms). Büyük veri kümelerinin %80'ini kapıda eler ve üretilen arayüz/görselleri **Visual Hill-Climb Ratchet (`v1 -> v2 -> v3`)** döngüsünde nesnel olarak puanlar.
- **Sistem-2 (`Gemini 4 Carbon` / `Neon`):** Yalnızca Sistem-1 elemesinden geçen yüksek değerli hedeflerde ve derin mimari, algoritma, kod veya senaryo üretiminde devreye girer.

---

## Madde 5 — Bulut Frontier + Yerel Donanım Simbiyozu

En verimli üretim hattı ne "sadece bulut API" ne de "sadece yerel model" yaklaşımıdır; her iş yükünü fiziksel üstünlüğü olan katmana yönlendirmektir:

- **Bulut Frontier Katmanı:** `1M` bağlamlı çoklu dosya muhakemesi (`Carbon`/`Neon`), yüksek tipografi ve sahne anlayışlı görsel/katmanlı SVG/RGBA üretimi (`Nano Banana 3`), kilitli kare tutarlı video (`Omni 1.2 Flash`), gerçek zamanlı etkileşimli dünya simülasyonu (`Genie 4`), çok turlu 48 kHz müzik kompozisyonu (`Lyria 4`) ve doğal nefes/duygu kontrollü konuşma (`Gemini 3.8 TTS`).
- **Yerel Donanım (GPU / CPU / WASM) Katmanı:** Kayıpsız 24-bit WAV stem ayrıştırma (`Demucs`), özel vokal tını dönüşümü (`RVC`), özel LoRA/ControlNet toplu görsel işleme (`ComfyUI`), sıfır maliyetli 4x toplu çözünürlük artırma (`Real-ESRGAN`), EBU R128 `-14 LUFS` ses mastering ve video kurgu (`FFmpeg`), su geçirmez CSG katı modelleme (`manifold-3d` / `build123d`) ve gerçek cihaz doğrulaması (`ADB`).

---

## Madde 6 — Deterministik Kanca Güvencesi (Prompt Değil, Kod Kapısı)

Güvenlik, kodlama standardı ve yayın kuralları yalnızca doğal dil ricalarına emanet edilemez:
- Yıkıcı kabuk komutları ve onaysız canlı sistem müdahaleleri `.agents/hooks.json` (`PreToolUse`) tarafından çalışma anında yakalanır.
- UTF-8 BOM kirliliği, sızan API anahtarları, 60 satırı aşan `AGENTS.md` şişmesi ve bozuk manifestolar `scripts/verify_repo.py` tarafından deterministik olarak reddedilir.
- Dış dünyaya giden toplu e-posta, mesaj veya üretim veritabanı yazımları her zaman **taslak/onay (draft-first / human-in-the-loop)** kapısından geçer.
