# BookTech.uz Telegram Bot - Railway Deployment

## Railway'ga deploy qilish

### 1. GitHub'ga yuklash
```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
git push -u origin main
```

### 2. Railway'da yangi loyiha yaratish
1. https://railway.app ga kiring
2. "New Project" → "Deploy from GitHub repo"
3. Repositoryni tanlang

### 3. Environment Variables sozlash
Railway dashboard'da quyidagi o'zgaruvchilarni qo'shing:

| Variable | Value |
|----------|-------|
| `TELEGRAM_TOKEN` | 8401554883:AAFQ04gdnq-wSvGsUIzyFjIuf8ADR2ZMuq8 |
| `OPENAI_API_KEY` | sizning_openai_api_kalitingiz |
| `DATABASE_URL` | (Railway PostgreSQL qo'shsangiz avtomatik qo'shiladi) |

### 4. PostgreSQL qo'shish (ixtiyoriy)
1. Railway loyihangizda "New" → "Database" → "PostgreSQL"
2. `DATABASE_URL` avtomatik qo'shiladi

### 5. Deploy
- Railway avtomatik deploy qiladi
- Logs bo'limidan botni kuzating

## Fayllar
- `Chatbot.py` - Asosiy bot kodi
- `scraper.py` - BookTech.uz scraper
- `requirements.txt` - Python kutubxonalari
- `Procfile` - Railway start command
- `nixpacks.toml` - Python versiya sozlamalari
- `railway.json` - Railway konfiguratsiyasi

## Muhim eslatma
⚠️ API kalitlarini hech qachon kodga yozmang! Faqat Environment Variables orqali ishlating.
