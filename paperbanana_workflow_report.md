# PaperBanana: Automated Academic Diagram Generation Workflow

This document outlines the systematic workflow executed by the PaperBanana framework when converting a text prompt (methodology description) into a publication-quality academic diagram.

## 1. Input Processing
Sürecin ilk adımı, kullanıcının bir metodoloji metnini (`--input`) ve bu görselden beklentisini özetleyen kısa bir açıklamayı/niyeti (`--caption`) sisteme vermesidir.

**CLI Komut Örneği:**
```bash
paperbanana generate \
  --input method_description.txt \
  --caption "1D CNN Architecture for Protein Classification" \
  --iterations 1
```

---

## 2. Phase 1: Planning & Styling (Planlama ve Estetik Tasarım)
PaperBanana, arka planda farklı "Agent" (Ajan) rollerini üstlenen Gemini (VLM - Vision Language Model) modelleri kullanarak metni görsele hazırlamak için taslak oluşturur.

### Adım 2.1: Retriever (Geri Çağırma)
Sistem, girdi metnine en çok benzeyen ve önceden doğrulanmış yüksek kaliteli akademik şablonları (reference examples) tarar. Bu referanslar, algoritmanın nasıl bir şablon kullanması gerektiğine karar vermesine yardımcı olur.
- **Input:** Metin ve niyet açıklaması.
- **Output:** İlgili akademik figür stillerinin seçilmesi (örn. 10 adet referans şablon).

### Adım 2.2: Planner (Planlayıcı)
Retriever'dan gelen örneklere dayanarak, model girdi metnini yapılandırılmış bir görsel planına (prompt) çevirir. Kutu yerleşimleri, akış yönleri (soldan sağa, yukarıdan aşağıya) ve metinsel etiketlerin (örn. `s1-s15`, `PB5`) nasıl konumlanacağı belirlenir.
- **Output:** Kapsamlı bir "görsel betimleme" dosyası (`planning.json` içerisindeki detaylı taslak).

### Adım 2.3: Stylist (Stilist/Estetisyen)
Planner'ın oluşturduğu yapısal taslak, Stylist ajanı tarafından NeurIPS, IEEE veya Elsevier gibi kurumların katı yayın kurallarına (Q1 Journal Standards) uyması için optimize edilir.
- Minimalist renk paleti ayarı.
- LaTeX stili pürüzsüz tipografi.
- Gereksiz 3D veya süslü detayların çıkarılması.

---

## 3. Phase 2: Iterative Refinement (Üretim ve İteratif İyileştirme)
Estetik açıdan mükemmelleştirilen metin tabanlı açıklama, görsel üretimi (Image Generation) için Image motoruna gönderilir.

### Adım 3.1: Visualizer (Görselleştirici)
Geliştirilmiş prompt, görsel üretme modeline (örn. `gemini-3-pro-image-preview`) gönderilerek ilk diyagram render edilir.
- **İşlem:** Metinden resim üretimi (Text-to-Image).
- **Çıktı:** `diagram_iter_1.png`

### Adım 3.2: Critic (Eleştirmen) ve Döngü (İsteğe Bağlı)
Eğer iterasyon sayısı (iterations) 1'den fazla verilmişse, Critic ajanı üretilen resmi kaynak metinle kıyaslar ve hataları (örn. eksik bir ok, okunmayan bir yazı) tespit edip Visualizer'a "düzeltilmesi gerekenler" listesi yollar. Bu süreç belirlenen tekrar sayısınca döner.

---

## 4. Final Output (Çıktılar)
Süreç tamamlandığında `outputs/run_<timestamp>/` isminde bir klasör oluşturulur. Bu klasör içerisine şunlar kaydedilir:

1. **`final_output.png`**: Makaleye koyulmaya hazır, son karar verilmiş yayın kalitesindeki diyagram. (Eğer 1 iterasyon seçildiyse bu dosya `diagram_iter_1.png` ile aynıdır).
2. **`diagram_iter_X.png`**: İyileştirme aşamasındaki her bir iterasyonun görseli.
3. **`planning.json`**: Modelin düşünce süreci, hangi aşamalardan geçtiğini ve resmi çizerken nasıl bir metinsel prompt kullandığının JSON logu.
4. **`metadata.json`**: Çalıştırılan komutlar, zaman damgaları, kullanılan modeller ve süreler gibi arka plan verileri.

## Özet Şema

```text
[User Text & Caption] -> 1. Retriever (Find Context) 
                      -> 2. Planner (Draft Structure) 
                      -> 3. Stylist (Apply Academic Style)
                      -> 4. Visualizer (Render Image) <---| 
                      -> [Critic if iter > 1] ------------|
                      -> [FINAL Q1 QUALITY DIAGRAM]
```
