# Öğretici Fihrist & Günlük Üretim Başvuru Kılavuzu (`FIHRIST.md`)

Bu doküman, günlük iş akışlarınızda (yazılım geliştirme, refactoring, oyun/VR, 3B/CAD tasarım, müzik/vokal prodüksiyonu, video sinematografisi, görsel sanat/dekupaj ve büyüme otomasyonu) **doğrudan referans gösterebileceğiniz** operasyonel fihristtir.

> **Nasıl Referans Gösterilir?**
> Herhangi bir projede Antigravity veya Gemini ajanınıza şu şekilde talimat verebilirsiniz:
> - *"Bu özelliği `gemini-best-practice-skills` anayasasına ve `engineering-spine-plan-to-ship` yeteneğine göre önce `/grill-me` ile sorgula, sonra dikey Mermaid PRD ve dikey dilim ticket'lara ayır."*
> - *"Bu müzik/vokal işini `music-production-audio-hybrid` ve `voice-synthesis-cloning-live-av` kurallarına göre 48 kHz WAV + yerel Demucs/FFmpeg -14 LUFS zinciriyle planla."*

---

## 1. Hızlı Karar Haritası: Hangi İş İçin Hangi Model + Hangi Yetenek?

```mermaid
flowchart TD
    Q["Bugun Ne Insa Ediyorsun?"] --> D1["Yazilim & Sistem Mimarisi"]
    Q --> D2["UI / UX & Animasyon"]
    Q --> D3["Oyun, VR & 3B / CAD"]
    Q --> D4["Muzik, Vokal & Canli Ses"]
    Q --> D5["Video, Sanat & Dekupaj"]
    Q --> D6["Veri Eleme, RAG & Buyume"]

    D1 --> S1["05-engineering-spine + 06-surgical-refactoring + 07-fullstack-mobile-remote-ops"]
    D2 --> S2["08-ui-craft-motion-generative-ui + 02-decision-engine-triage (Visual Ratchet)"]
    D3 --> S3["09-game-development-and-vr (Genie 4) + 10-3d-design-cad-spatial-web"]
    D4 --> S4["11-music-production-audio-hybrid (Lyria 4) + 12-voice-synthesis-cloning-live-av"]
    D5 --> S5["13-video-production-motion-pipeline (Omni 1.2) + 17-remotion-reels-broadcast-storytelling + 14-visual-art-decoupage"]
    D6 --> S6["02-decision-engine-triage + 15-deep-research-rag + 16-growth-ugc-outreach"]
```

---

## 2. Disiplin Bazlı Uygulama Reçeteleri (Açık Kapı Bırakmayan Rehber)

### A. Yeni Proje Geliştirme & Kod Yazımı (`05` + `07`)
1. **Sorgulama (`/grill-me` — `Carbon High` veya `Neon High`):** Kod yazmadan önce belirsiz kenar durumlarını, veri sahipliğini ve kapsam dışı (`Out of Scope`) maddeleri çoktan seçmeli sorularla kilitle.
2. **Dikey Mimari Spec (`flowchart TD`):** Tüm akış diyagramlarını dikey (`TD`) çiz; veri şemalarını (Zod / TypeScript / Rust struct / SQL) koddan önce tanımla.
3. **Modülerlik & Katman Yasası (`< 300-350` Satır):** Hiçbir kaynak dosya 350 satırı geçemez (`god-file` yasağı). `Domain` katmanı hiçbir UI veya veritabanı paketi import edemez.
4. **Uygulama (`Orchestrator` veya `Neon Medium` / `Helium`):** Her dikey dilimi (`Ticket`) önce başarısız test (`Red`), sonra minimal kod (`Green`), sonra temizlik (`Refactor`) sırasıyla bitir.
5. **Mobil & Uzak Sunucu Doğrulaması:** Flutter/Android işlerinde `dart-mcp-server` ve fiziksel cihazda `adb screencap` + `logcat`; Linux SSH yayınlarında BOM'suz UTF-8 ve Base64/stdin atomik aktarım kullan.

### B. Mevcut Kodu Refactor Etme & PR İnceleme (`06` + `03`)
1. **Önce Davranışı Sabitle:** Eski koda dokunmadan önce mevcut girdi/çıktıyı yakalayan karakterizasyon testleri yaz.
2. **Davranış ve Yapıyı Karıştırma:** Refactor adımında yeni özellik ekleme; her yapısal adımdan sonra tip kontrolü ve testleri tek zincirde koştur.
3. **Performans Köprüleri (Örn. Laravel -> Rust):** Darboğaz olan hesaplama veya ayrıştırma döngülerini Strangler Fig deseniyle özellik bayrağı arkasında Rust servisine/worker'ına taşı ve gölge verilerle çıktıları karşılaştır.
4. **Taze Göz (Fresh-Eyes) PR İncelemesi:** Kodu yazan sohbet oturumuna kendi kodunu onaylatma; temiz bağlamlı bir alt ajan (`Carbon High`) başlatıp `🔴 [blocking]`, `🟡 [important]`, `🟢 [nit]`, `🎉 [praise]` etiketleriyle mentor üslubunda denetlet.

### C. Arayüz Tasarımı, Animasyon & Görsel Kalite Mandalı (`08` + `02`)
1. **Anti-Slop Tasarım Tabanı:** Rastgele mor-mavi gradyanlar, kalın çerçeveler ve iç içe kart yığınları yasaktır. İnce yarı-saydam sınırlar (`1px solid rgba(...)`), sayısal sütunlarda `tabular-nums` ve tam Açık/Koyu tema eşliği zorunludur.
2. **Doğru Fizik ve Easing:** Ekrana giren her öğe **`ease-out`** (`cubic-bezier(0.16, 1, 0.3, 1)`, `150-240ms`) kullanır; giriş animasyonunda asla `ease-in` kullanılmaz. Sadece `transform` ve `opacity` anime edilir.
3. **Görsel Tırmanma Mandalı (Visual Hill-Climb Ratchet):** Masaüstü (`1440x900`) ve mobil (`390x844`) ekran görüntüsü al -> `gemini-decision-2` (`--ui-ratchet`, `0` output token) ile puanla -> taşma, kontrast veya hiyerarşi kusuru varsa 3 tura kadar iyileştir.

### D. Oyun Geliştirme, VR (Meta Quest 3) & İnteraktif Dünyalar (`09`)
1. **Genie 4 ile 60 Saniyede Canlı Dünya Prototipi:** Motor kodu yazmadan önce `models/genie-4` (`v1beta` WebRTC, `24fps` 720p + `48kHz` stereo Foley ses) üzerinde birinci şahıs yürüyüş perspektifiyle atmosferi, ışıklandırmayı ve mekan hissini klavyeyle (`WASD`) canlı test et. Çıkışta faturalandırmayı durdurmak için mutlaka `session.complete()` çağır.
2. **Oyun Döngüsü & ECS Yasası:** `Update` / `_process` / `requestAnimationFrame` içinde `new` ile nesne üretmek yasaktır; mermi, efekt ve ses kaynakları için **Object Pooling** zorunludur. ECS'te `Component` saf veridir (metot içermez), `System` durumsuz sorgu işleyicidir.
3. **Motor & VR Koruyucuları:** Godot 4'te %100 statik tip ve tipli sinyaller; Unity'de `.meta` GUID koruması ve `ScriptableObject` veri ayrımı; Meta Quest 3 VR'da sabit **72/90/120 FPS** bütçesi, Single-Pass Instanced render, fırınlanmış (baked) ışık ve `1.2m - 2.5m` derinlikte diegetik dünya arayüzü uygula.

### E. 3B Tasarım, Parametrik CAD & WebGPU (`10` + `14`)
1. **Koordinat ve Su Geçirmezlik (Watertight) Yasası:** Üretim/3B baskı CAD işlerinde `Z-Up` (`mm`, tabla `Z = 0`), WebXR/glTF işlerinde `Y-Up` (`m`) standardını tek sınırda dönüştür. Her CSG katı modelinde `status === 0` ve `volume > 0` testini zorunlu tut.
2. **Bellek Sızıntısı Sıfır Tolerans:** `manifold-3d` WASM nesnelerini `withManifoldScope` ile deterministik `.delete()` kapsamına al; ağır geometriyi Web Worker'da `Transferable` (`Float32Array`) ile sıfır kopyayla taşı; Three.js sahne değişimlerinde `.dispose()` çağır.
3. **Nano Banana 3 -> 3B Algı Köprüsü:** Konsept görsellerden `gemini-nano-banana-3` (`v1beta`, `image/png`, `thinking_level="high"`) ile piksel hizalı **derinlik (depth)** ve **yüzey normali (surface normal)** haritaları üretip kabartma, abajur/karkas iskeleti veya PBR materyal hattına besle. Web çıktılarını `gltf-transform` (Draco/Meshopt + KTX2) ile sıkıştır.

### F. Müzik Prodüksiyonu, Vokal Klonlama & Canlı Ses (`11` + `12`)
1. **Bulut Beste & Cerrahi Stem Düzenleme (`lyria-4`, `v1beta`):** Her zaman sıkıştırmasız **48 kHz stereo WAV** (`mime_type="audio/wav"`) iste. BPM, ton (ör. `116 BPM, D minor`), ölçü ve bölüm yapısını açık yaz. Referans ses yüklerken **yalnızca enstrümantal** kayıt ver (vokal yüklemesi reddedilir). Şarkının sadece belirli bir saniyesini veya tek bir enstrümanını değiştirmek için `previous_interaction_id` ile çok turlu inpainting yap. Görselden müzik üretimi için `lyria-3.5` kullan.
2. **Yerel Kayıpsız GPU Stüdyo Zinciri:** Tüm ara dosyaları **24-bit PCM WAV** tut (ara aşamada MP3 yasak). Yerelde `Demucs` (`htdemucs_ft --int24`) ile vokal/davul/bas/diğer kanallarını ayır -> gerekirse vokal kanalını yerel **RVC** modelinden geçir -> `scripts/audio_master_lufs.py` (`FFmpeg` çift geçişli EBU R128) ile **`-14.0 LUFS`** ve **`-1.0 dBTP` True Peak** değerine master et.
3. **Stüdyo TTS & Gerçek Zamanlı Ses (`gemini-3.8-flash-tts` & `gemini-live-1`):** TTS metnine yalnızca okunacak saf metni ve İngilizce açılı parantez nefes/durak etiketlerini (`<short pause>`, `<breath>`, `<sigh>`) koy; karakter kimliğini `-v` / `voices create` içinde, duygu/tonlamayı `--style` içinde tanımla. Gerçek zamanlı sesli/görüntülü uygulamalarda tarayıcıdan doğrudan WebRTC + arka uçta üretilmiş geçici `auth_tokens/...` kullan.

### G. Video Prodüksiyonu, Görsel Sanat & Dekupaj (`13` + `14` + `17`)
1. **Kilitli Başlangıç Karesi (Locked Keyframe) Sinema Hattı:** Doğrudan metinden videoya atlamak yerine önce `Nano Banana 3` ile kusursuz başlangıç (ve gerekiyorsa bitiş) karelerini üret; ardından `gemini-omni-1.2-flash` içine doğal dille bağla (*"Use this image as the starting frame..."*). Önce `360p/720p` taslakta hareketi doğrula, onaylanan sahneyi `1080p/4K` render al ve `previous_interaction_id` ile `30` saniyeye kadar uzat. Video düzenlerken promptun sonuna **`"Keep everything else the same."`** ekle; sesi sıfırdan üretmek istiyorsan yüklemeden önce `ffmpeg -an` ile ses kanalını sil.
2. **Bulut + Yerel Görsel Hibrit Hattı:**
   - **Nano Banana 3 (`v1beta`):** Doğal şeffaf RGBA dekupaj (`background="transparent"`), tek çağrıda 3-6 katmanlı sahne ayrıştırma (parallax/motion için), piksel hassasiyetli `base_image + mask` düzenleme, düzenlenebilir katmanlı vektör **`svg_layering`** ve `2K -> 8K` yükseltme.
   - **Yerel GPU (`ComfyUI` + `Real-ESRGAN`):** Özel LoRA/ControlNet setleri, binlerce ürünlük toplu arka plan silme (`BiRefNet`) ve sıfır maliyetli 4x doku/görsel büyütme.
3. **Programatik 9:16 Remotion Yayın Kurgusu (`17`, `v1.1.0`):** Dashboard/slayt yasağı, `1.3s` in-media-res hook, her `2-3s`'de `CameraRig` ritim kırılımı, açık döngü 4 perde hikâye, 4 pozlu **2D maskot + 30fps RMS lip-sync/bounce** ve çoklu kare `remotion still` QA.

### H. Büyük Veri Eleme, Multimodal RAG & Otonom Büyüme (`02` + `15` + `16`)
1. **Sıfır Çıktı Tokenlı Veri Süzgeci (`gemini-decision-2`):** 10.000 öğrenci sınav kaydını, müşteri adayını veya 50 viral UGC kancasını değerlendirirken üretken modele metin yazdırma; `client.decisions.create` ile saniyenin altında olasılık puanlarıyla ele, yalnızca en iyi %10-20'lik dilimi `Neon`/`Carbon` üretim hattına sok.
2. **Doğru RAG Seçimi:** `<600K` token sabit dokümanlarda vektör DB kurma, **1M Bağlam + Örtük Önbellek** kullan. Sıfır altyapılı atıflı arama için **Managed File Search**, çok modlu (metin+görsel+ses+video+PDF) özel arama için **`gemini-embedding-2`** (her öğeyi ayrı çağrıda `task: ... | query: ...` formatıyla vektörleştir) kullan.
3. **Güvenli Büyüme Otomasyonu:** Harita/Web keşfi (`Helium` + `Firecrawl Local`) -> Canlı mobil/masaüstü site denetimi (`browser`) -> `gemini-decision-2` eleme -> `/swarm` paralel özel demo ve video üretimi -> `hooks.json` ile kilitlenmiş **yalnızca taslak (draft-only)** dışa aktarım.

---

## 3. Token Tasarrufu Altın Kontrol Listesi

- [ ] Kök `AGENTS.md` ve global `~/.gemini/GEMINI.md` dosyam **60 satırın altında** mı?
- [ ] Uzun bir oturumun ortasında `thinking_level` değiştirmek yerine **alt ajan (`invoke_subagent`)** veya **`Orchestrator`** mı kullandım?
- [ ] Birbirinden bağımsız dosya okuma, arama ve düzenleme çağrılarını **tek turda paralel** mi gönderdim?
- [ ] Evet/Hayır eleme, sınıflandırma ve 1-10 puanlama işlerini `Neon`/`Carbon` yerine **`gemini-decision-2` (`0` output token)** modeline mi yönlendirdim?
- [ ] Format dönüştürme, ses normalizasyonu (`-14 LUFS`), stem ayırma (`Demucs`), toplu 4x büyütme (`Real-ESRGAN`) ve statik doğrulama (`verify_repo.py`) işlerini **sıfır token maliyetli yerel araçlarla** mı çözdüm?
