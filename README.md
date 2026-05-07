# 🤖 Ollama Local AI Project

Yerel ağ üzerinden Ollama'ya bağlanan, RAG, embedding ve agent mimarisi hedefleyen Python tabanlı yapay zekâ projesi.

---

## 📌 Proje Hakkında

Bu proje, iki bilgisayar arasında client-server mimarisi kurarak yerel bir LLM (Large Language Model) altyapısı oluşturmayı hedeflemektedir. Amaç; bulut tabanlı API'lere bağımlı kalmadan, tamamen yerel ağda çalışan, RAG (Retrieval-Augmented Generation), vektör embedding, agent zinciri ve özel ML/DL servis entegrasyonu içeren modüler bir yapay zekâ uygulama çatısı kurmaktır.

---

## 🖥️ Mimari

```
[Geliştirme Bilgisayarı]               [Server Bilgisayarı]
  Windows + VS Code                       Windows 10/11
  Python, main.py              --->       Ollama (qwen2.5:7b)
  8GB RAM                    HTTP         16GB RAM
  Kod yazma, test etme      11434         Model çalıştırma
```

İki bilgisayar aynı yerel ağda (Wi-Fi veya kablo) bulunmaktadır. Geliştirme makinesi sadece hafif Python kodu çalıştırır; ağır model yükü server bilgisayarında döner.

### Neden bu mimari?

- Geliştirme makinesi 8GB RAM ile büyük modelleri çalıştıramaz
- Server bilgisayarında (16GB RAM) Ollama kurulu ve ağa açık
- `OLLAMA_HOST=0.0.0.0:11434` ayarı ile server yerel ağdaki tüm cihazlara hizmet verir
- Geliştirici sadece IP adresini `.env` dosyasına yazarak bağlanır

---

## 📁 Dosya Yapısı

```
ollama-project/
├── main.py            # Ana istemci kodu
├── .env               # Kişisel ayarlar (GitHub'a gönderilmez)
├── .env.example       # Ayar şablonu
├── .gitignore         # Git dışı bırakılan dosyalar
├── requirements.txt   # Python bağımlılıkları
└── README.md          # Bu dosya
```

---

## ⚙️ Kurulum

### Gereksinimler

- Python 3.10+
- Ollama kurulu ve ağa açık bir server bilgisayarı
- Her iki bilgisayarın aynı yerel ağda olması

### 1. Repoyu klonlayın

```bash
git clone https://github.com/Edanurmm/ollama-project.git
cd ollama-project
```

### 2. Bağımlılıkları yükleyin

```bash
pip install -r requirements.txt
```

### 3. Ortam değişkenlerini ayarlayın

```bash
cp .env.example .env
```

`.env` dosyasını açıp server bilgisayarının IP adresini girin:

```env
OLLAMA_BASE_URL=http://SERVER_IP:11434
OLLAMA_MODEL=qwen2.5:7b
```

### 4. Server bilgisayarında Ollama'yı ağa açın

Windows'ta **Sistem Ortam Değişkenleri**'ne şunu ekleyin:

```
OLLAMA_HOST = 0.0.0.0:11434
```

PowerShell ile firewall portu açın (yönetici olarak):

```powershell
netsh advfirewall firewall add rule name="Ollama" dir=in action=allow protocol=TCP localport=11434
```

Ollama'yı yeniden başlatın.

### 5. Bağlantıyı test edin

```bash
curl http://SERVER_IP:11434/api/tags
```

Modeller listeleniyorsa bağlantı çalışıyor demektir.

### 6. Çalıştırın

```bash
python main.py
```

---

## 🧪 Mevcut Durum

- [x] Client-server mimari kuruldu
- [x] Ollama yerel ağa açıldı
- [x] Python ile uzak Ollama'ya bağlantı sağlandı
- [x] `.env` ile yapılandırma yönetimi
- [ ] RAG (Retrieval-Augmented Generation) katmanı
- [ ] Vektör embedding ve veritabanı entegrasyonu
- [ ] Agent ve workflow katmanı
- [ ] Özel ML/DL servis entegrasyonu
- [ ] Çıktı üretim modülü (rapor, grafik, JSON)

---

## 🗺️ Yol Haritası

### Aşama 1 — Temel bağlantı ✅
Ollama'yı yerel ağa açmak, Python ile uzaktan bağlanmak.

### Aşama 2 — RAG Katmanı 🔜
Doküman yükleme, chunking, embedding üretimi, vektör veritabanı (ChromaDB veya pgvector), semantic search ile bağlamsal cevap üretimi.

### Aşama 3 — Orkestrasyon
Request router: gelen isteği sınıflandır → doğrudan LLM mi, RAG mı, tool mu, agent mı?

### Aşama 4 — Agent ve Workflow
Ollama tool calling ile kontrollü agent yapısı. Tekrarlayan işler için deterministic workflow, belirsiz görevler için agent zinciri.

### Aşama 5 — ML/DL Servis Entegrasyonu
LLM'nin yanına özel eğitilmiş modeller (regresyon, sınıflandırma, zaman serisi). LLM orkestratör olarak davranır, hesaplama özel modele devredilir.

### Aşama 6 — Çıktı ve Gözlemlenebilirlik
Rapor, tablo, grafik, JSON çıktı modülleri. Her adımın loglanması: hangi model, hangi kaynak, kaç token, ne kadar süre.

---

## 🛠️ Kullanılan Teknolojiler

| Teknoloji | Amaç |
|---|---|
| [Ollama](https://ollama.com) | Yerel LLM çalıştırma |
| qwen2.5:7b | Dil modeli |
| Python | Orkestrasyon ve geliştirme |
| python-dotenv | Ortam değişkeni yönetimi |
| Docker | Servis izolasyonu (ilerleyen aşamalarda) |
| ChromaDB (planlı) | Vektör veritabanı |
| FastAPI (planlı) | Backend API katmanı |

---

## 📝 Notlar

- `.env` dosyası `.gitignore` ile GitHub'a gönderilmemektedir. IP adresi ve model adı gibi kişisel ayarlar bu dosyada tutulur.
- İki bilgisayar farklı ağlardaysa VPN veya ngrok ile tünel kurulması gerekir.
- Ollama varsayılan olarak yalnızca `localhost`'a hizmet verir. Ağa açmak için `OLLAMA_HOST=0.0.0.0:11434` ayarı zorunludur.
