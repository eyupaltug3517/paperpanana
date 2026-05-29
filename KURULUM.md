# PaperBanana — Kurulum ve Çalıştırma Rehberi (TR)

Bu doküman, projeyi **başka bir bilgisayara taşıyıp sıfırdan kurmak** ve çalıştırmak isteyenler için adım adım Türkçe rehberdir. Windows ağırlıklı anlatılmıştır, ayrıca macOS/Linux notları da vardır.

> **PaperBanana nedir?** Metinle verdiğin bir "yöntem (methodology)" açıklamasından veya bir veri dosyasından, yayın kalitesinde **akademik şema/diyagram** ve **istatistiksel grafik** üreten, çok-ajanlı (multi-agent) bir araçtır. Arka planda Google Gemini kullanır.

İçindekiler:
- [1. Gereksinimler](#1-gereksinimler)
- [2. Projeyi başka bilgisayara taşıma](#2-projeyi-başka-bilgisayara-taşıma)
- [3. Python kurulumu](#3-python-kurulumu)
- [4. Sanal ortam (venv) oluşturma](#4-sanal-ortam-venv-oluşturma)
- [5. Bağımlılıkları kurma](#5-bağımlılıkları-kurma)
- [6. API anahtarını ayarlama](#6-api-anahtarını-ayarlama)
- [7. İlk çalıştırma — diyagram üretmek](#7-i̇lk-çalıştırma--diyagram-üretmek)
- [8. Diğer komutlar (plot, evaluate)](#8-diğer-komutlar-plot-evaluate)
- [9. Yapılandırma (config)](#9-yapılandırma-config)
- [10. Çıktılar nerede?](#10-çıktılar-nerede)
- [11. MCP sunucusu / Claude Code skill'leri](#11-mcp-sunucusu--claude-code-skilleri)
- [12. Sık karşılaşılan sorunlar](#12-sık-karşılaşılan-sorunlar)
- [13. Hızlı özet (kopyala-yapıştır)](#13-hızlı-özet-kopyala-yapıştır)

---

## 1. Gereksinimler

| Gereksinim | Açıklama |
|------------|----------|
| **Python 3.10+** | 3.10, 3.11 veya 3.12 önerilir |
| **pip** | Python ile birlikte gelir |
| **Google Gemini API anahtarı** | Ücretsiz, kredi kartı gerekmez → [Google AI Studio](https://aistudio.google.com/app/apikey) |
| **İnternet bağlantısı** | Gemini API'sine erişim için zorunlu |
| (Opsiyonel) **Git** | Depoyu klonlamak için |

> Not: Görsel üretimi tamamen Google Gemini bulut servisinde çalışır. GPU veya yerel model **gerekmez**.

---

## 2. Projeyi başka bilgisayara taşıma

İki yöntemden birini seç:

### Yöntem A — Klasörü kopyalayarak (en kolay)
1. Şu an üzerinde çalıştığın `paperbanana` klasörünün tamamını bir USB belleğe / buluta kopyala.
2. **Önemli:** Aşağıdaki klasörleri **kopyalamana gerek yok** (yeni bilgisayarda yeniden oluşturulur, boşuna yer kaplar):
   - `.venv/` veya `venv/` (sanal ortam — yeni makinede tekrar kurulur)
   - `__pycache__/` (Python önbelleği)
   - `outputs/` (eski çıktılar — istersen taşıyabilirsin)
   - `.env` (API anahtarın — **güvenlik için kopyalama**, yeni makinede tekrar oluştur)
3. Klasörü yeni bilgisayara yapıştır ve [3. adımdan](#3-python-kurulumu) devam et.

### Yöntem B — GitHub'dan klonlayarak
```powershell
git clone https://github.com/llmsresearch/paperbanana.git
cd paperbanana
```

> Bu rehberin geri kalanı, **proje klasörünün içinde** (yani `pyproject.toml`'un olduğu dizinde) olduğunu varsayar.

---

## 3. Python kurulumu

### Windows
1. [python.org/downloads](https://www.python.org/downloads/) adresinden Python 3.11 veya 3.12'yi indir.
2. Kurulum sırasında **"Add Python to PATH"** kutusunu mutlaka işaretle.
3. Kurulumdan sonra PowerShell aç ve kontrol et:
```powershell
python --version
```
`Python 3.11.x` gibi bir çıktı görmelisin.

### macOS / Linux
```bash
python3 --version    # 3.10+ olmalı
# Yoksa: macOS → brew install python  |  Ubuntu → sudo apt install python3 python3-venv python3-pip
```

---

## 4. Sanal ortam (venv) oluşturma

Sanal ortam, projenin paketlerini sistem Python'undan izole eder. **Şiddetle önerilir.**

### Windows (PowerShell)
```powershell
# Proje klasörünün içinde:
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

> **PowerShell hatası alırsan** (`...betik çalıştırma devre dışı...`), bir kereliğine şunu çalıştır:
> ```powershell
> Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
> ```
> Sonra tekrar `Activate.ps1` çalıştır.

Aktif olunca komut satırının başında `(.venv)` görünür.

### macOS / Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
```

> Çıkmak için her platformda: `deactivate`

---

## 5. Bağımlılıkları kurma

Sanal ortam **aktifken** (`(.venv)` görünüyor), proje klasörünün içinde:

```powershell
# pip'i güncelle (önerilir)
python -m pip install --upgrade pip

# Projeyi ve Google Gemini desteğini kur
pip install -e ".[google]"
```

Geliştirme yapacaksan (test/lint dahil):
```powershell
pip install -e ".[dev,google]"
```

Opsiyonel ek özellikler:
```powershell
pip install -e ".[mcp]"   # MCP sunucusu (Claude Code/Cursor entegrasyonu)
pip install -e ".[pdf]"   # PDF'ten metin çıkarma desteği (pymupdf)
```

Kurulumun başarılı olduğunu doğrula:
```powershell
paperbanana --help
```
Komutların listesini (`generate`, `plot`, `evaluate`, `setup`) görmelisin.

> `paperbanana` komutu bulunamazsa: sanal ortamın aktif olduğundan emin ol. Alternatif olarak `python -m paperbanana.cli --help` da çalışır.

---

## 6. API anahtarını ayarlama

PaperBanana, Google Gemini kullanır. Anahtar **ücretsizdir** ve kredi kartı istemez.

### Yöntem A — Sihirbazla (en kolay)
```powershell
paperbanana setup
```
Bu komut tarayıcıda [Google AI Studio](https://aistudio.google.com/app/apikey) sayfasını açar, anahtarını yapıştırmanı ister ve `.env` dosyasına kaydeder.

### Yöntem B — Elle
1. Google AI Studio'dan bir API anahtarı al (`AIza...` ile başlar).
2. Proje klasöründe `.env.example` dosyasını `.env` olarak kopyala:
```powershell
Copy-Item .env.example .env     # Windows
# cp .env.example .env          # macOS/Linux
```
3. `.env` dosyasını bir metin editörüyle aç ve anahtarını yapıştır:
```env
GOOGLE_API_KEY=AIza...senin_anahtarın...
SKIP_SSL_VERIFICATION=false
```

> **Güvenlik:** `.env` dosyası `.gitignore`'da olduğu için commit edilmez. Anahtarını kimseyle paylaşma.
>
> **Kurumsal proxy / SSL hatası** alırsan `SKIP_SSL_VERIFICATION=true` yapabilirsin (yalnızca gerekiyorsa).

---

## 7. İlk çalıştırma — diyagram üretmek

Projede hazır örnek girdiler var (`examples/sample_inputs/`). Hemen deneyelim:

```powershell
paperbanana generate `
  --input examples/sample_inputs/transformer_method.txt `
  --caption "Encoder-decoder mimarimizin genel görünümü"
```

> PowerShell'de satır devamı için backtick (`` ` ``) kullanılır. Tek satırda da yazabilirsin.
> macOS/Linux'ta satır devamı için ters bölü (`\`) kullan.

Kendi metnini kullanmak istersen, bir `.txt` dosyasına yöntemini yaz ve `--input` ile ver:
```powershell
paperbanana generate -i my_method.txt -c "Önerdiğimiz yöntemin genel akışı"
```

İşlem birkaç dakika sürebilir (3 iterasyonluk iyileştirme döngüsü). Bittiğinde çıktının yolu ekrana yazılır.

### `generate` komutu bayrakları
| Bayrak | Kısa | Açıklama |
|--------|------|----------|
| `--input` | `-i` | Yöntem metni dosyası (zorunlu) |
| `--caption` | `-c` | Şekil başlığı / iletmek istediğin mesaj (zorunlu) |
| `--output` | `-o` | Çıktı görsel yolu (varsayılan: `outputs/` altında otomatik) |
| `--iterations` | `-n` | İyileştirme tur sayısı (varsayılan 3) |
| `--vlm-provider` | | VLM sağlayıcı (`gemini`, `openrouter`) |
| `--vlm-model` | | VLM model adı (varsayılan `gemini-2.0-flash`) |
| `--image-provider` | | Görsel sağlayıcı (`google_imagen`, `openrouter_imagen`) |
| `--image-model` | | Görsel model adı (varsayılan `gemini-3-pro-image-preview`) |
| `--config` | | YAML yapılandırma dosyası yolu |

---

## 8. Diğer komutlar (plot, evaluate)

### İstatistiksel grafik üretmek
CSV veya JSON veriden grafik üretir:
```powershell
paperbanana plot `
  --data results.csv `
  --intent "Modellerin doğruluk oranlarını karşılaştıran bar grafiği"
```

### Üretilen diyagramı değerlendirmek
Üretilen bir görseli, insan eliyle yapılmış bir referansla karşılaştırır (VLM-as-Judge):
```powershell
paperbanana evaluate `
  --generated diagram.png `
  --reference human_diagram.png `
  --context method.txt `
  --caption "Yöntemin genel görünümü"
```
Faithfulness, Readability, Conciseness ve Aesthetics boyutlarında sonuç verir.

### Python API ile kullanım
```python
import asyncio
from paperbanana import PaperBananaPipeline, GenerationInput, DiagramType
from paperbanana.core.config import Settings

settings = Settings(vlm_provider="gemini", image_provider="google_imagen", refinement_iterations=3)
pipeline = PaperBananaPipeline(settings=settings)

result = asyncio.run(pipeline.generate(GenerationInput(
    source_context="Yöntemimiz şu bileşenlerden oluşur...",
    communicative_intent="Önerilen yöntemin genel görünümü.",
    diagram_type=DiagramType.METHODOLOGY,
)))
print(result.image_path)
```
Tam örnekler: `examples/generate_diagram.py` ve `examples/generate_plot.py`.

---

## 9. Yapılandırma (config)

Varsayılan ayarlar `configs/config.yaml` içinde. CLI bayraklarıyla veya kendi YAML dosyanla geçersiz kılabilirsin:

```powershell
paperbanana generate -i method.txt -c "Genel bakış" --config my_config.yaml
```

Öne çıkan ayarlar:
```yaml
vlm:
  provider: gemini
  model: gemini-2.0-flash
image:
  provider: google_imagen
  model: gemini-3-pro-image-preview
pipeline:
  num_retrieval_examples: 10
  refinement_iterations: 3
  output_resolution: "2k"   # 1k, 2k, 4k
output:
  dir: outputs
  save_iterations: true
  save_metadata: true
```

> **Alternatif sağlayıcı — OpenRouter:** Gemini yerine OpenRouter kullanmak istersen `.env`'e `OPENROUTER_API_KEY=...` ekle ve `--vlm-provider openrouter --image-provider openrouter_imagen` bayraklarını kullan.

---

## 10. Çıktılar nerede?

Her çalıştırma `outputs/run_<zaman_damgası>/` altına kaydedilir:
- `final_output.png` → **nihai görsel**
- Ara iterasyon görselleri (save_iterations açıksa)
- `metadata` / prompt kayıtları (hangi ajanın ne ürettiği)

`--output diagram.png` verirsen, çıktı belirttiğin klasöre yazılır.

---

## 11. MCP sunucusu / Claude Code skill'leri

Projeyi Claude Code veya Cursor içinden araç olarak kullanmak istersen:

```powershell
pip install -e ".[mcp]"
```

MCP istemci yapılandırmasına ekle (yerel klona gerek olmadan `uvx` ile de çalışır):
```json
{
  "mcpServers": {
    "paperbanana": {
      "command": "uvx",
      "args": ["--from", "paperbanana[mcp]", "paperbanana-mcp"],
      "env": { "GOOGLE_API_KEY": "google-api-anahtarın" }
    }
  }
}
```
Sunduğu araçlar: `generate_diagram`, `generate_plot`, `evaluate_diagram`.

Ayrıca repoda 3 Claude Code skill'i hazır gelir:
- `/generate-diagram <dosya> [başlık]`
- `/generate-plot <veri-dosyası> [niyet]`
- `/evaluate-diagram <üretilen> <referans>`

Detay: [`mcp_server/README.md`](mcp_server/README.md).

---

## 12. Sık karşılaşılan sorunlar

| Sorun | Çözüm |
|-------|-------|
| `paperbanana: command not found` / tanınmıyor | Sanal ortam aktif mi? (`(.venv)` görünüyor mu) Değilse aktive et. Ya da `python -m paperbanana.cli ...` kullan. |
| `Activate.ps1 ... çalıştırılamıyor` (PowerShell) | `Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned` çalıştır. |
| `GOOGLE_API_KEY` hatası / boş anahtar | `.env` dosyasını doğru klasöre koydun mu, anahtarı yapıştırdın mı? `paperbanana setup` ile tekrar dene. |
| SSL / sertifika hatası (kurumsal ağ) | `.env` içinde `SKIP_SSL_VERIFICATION=true` yap. |
| `429` / kota hatası | Gemini ücretsiz katman limitine takıldın; birkaç dakika bekle veya `--iterations` sayısını düşür. |
| `ModuleNotFoundError` | Bağımlılıklar kurulmamış: `pip install -e ".[google]"` tekrar çalıştır. |
| Çok yavaş / takılıyor gibi | Görsel üretimi + 3 iterasyon doğal olarak birkaç dakika sürer; internet bağlantını kontrol et. |
| Python sürümü eski | `python --version` 3.10+ olmalı; değilse 3.11/3.12 kur. |

Hâlâ çalışmıyorsa, paketlerin kurulu olduğunu doğrula:
```powershell
pip list | findstr /i "google-genai pydantic typer matplotlib"   # Windows
# pip list | grep -iE "google-genai|pydantic|typer|matplotlib"    # macOS/Linux
```

---

## 13. Hızlı özet (kopyala-yapıştır)

**Windows (PowerShell) — sıfırdan:**
```powershell
# 1) Proje klasörüne gir
cd C:\yol\paperbanana

# 2) Sanal ortam
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3) Kurulum
python -m pip install --upgrade pip
pip install -e ".[google]"

# 4) API anahtarı
paperbanana setup

# 5) Test çalıştırması
paperbanana generate -i examples/sample_inputs/transformer_method.txt -c "Mimarimizin genel görünümü"
```

**macOS / Linux — sıfırdan:**
```bash
cd /yol/paperbanana
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -e ".[google]"
paperbanana setup
paperbanana generate -i examples/sample_inputs/transformer_method.txt -c "Mimarimizin genel görünümü"
```

---

Daha fazla teknik ayrıntı ve İngilizce dokümantasyon için kök dizindeki [`README.md`](README.md) dosyasına bak.
