# ollama-project

Yerel ağ üzerinden Ollama'ya bağlanan Python tabanlı LLM istemcisi.

## Mimari

```
[Geliştirme Bilgisayarı]          [Server (16GB RAM)]
  VS Code + Python          --->    Ollama (qwen2.5:7b)
  main.py                           192.168.x.x:11434
```

İki bilgisayar aynı ağda olduğu sürece geliştirme makinesi Ollama'ya HTTP üzerinden erişir. Ağır model yükü server'da çalışır.

## Kurulum

### 1. Repoyu klonlayın

```bash
git clone https://github.com/kullanici-adi/ollama-project.git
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

`.env` dosyasını açıp `SERVER_IP` yerine Ollama'nın kurulu olduğu bilgisayarın IP adresini yazın:

```env
OLLAMA_BASE_URL=http://192.168.x.x:11434
OLLAMA_MODEL=qwen2.5:7b
```

### 4. Server bilgisayarında Ollama'yı ağa açın

Windows'ta Sistem Ortam Değişkenleri'ne ekleyin:

```
OLLAMA_HOST = 0.0.0.0:11434
```

Ardından Ollama'yı yeniden başlatın.

### 5. Çalıştırın

```bash
python main.py
```

## Dosya Yapısı

```
ollama-project/
├── main.py          # Ana istemci kodu
├── .env             # Kişisel ayarlar (GitHub'a gönderilmez)
├── .env.example     # Ayar şablonu
├── .gitignore       # Git dışı bırakılan dosyalar
├── requirements.txt # Python bağımlılıkları
└── README.md        # Bu dosya
```

## Gereksinimler

- Python 3.10+
- Ollama kurulu ve ağa açık bir server
- Aynı yerel ağda olmak
