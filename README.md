<div align="center">

# 🏫 SMA Nusantara Bangsa — AI Chatbot

**Asisten pintar untuk informasi sekolah, powered by Google Gemini AI**

[![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.32+-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io)
[![Gemini](https://img.shields.io/badge/Google_Gemini-API-4285F4?style=for-the-badge&logo=google&logoColor=white)](https://aistudio.google.com)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

</div>

---

## 👋 Tentang Proyek Ini

Pernah capek bolak-balik nanya ke TU cuma buat tau nama siswa kelas X-A absen 7? Atau lupa siapa wali kelas XI-IPA?

Proyek ini adalah chatbot AI berbasis web yang bisa menjawab semua pertanyaan seputar informasi sekolah — mulai dari data siswa, guru, koleksi buku perpustakaan, jadwal ekskul, sampai profil lengkap sekolah. Cukup ketik pertanyaanmu, dan AI akan menjawab dalam hitungan detik.

Dibangun dengan **Streamlit** + **Google Gemini AI**, ringan, cepat, dan gratis dipakai.

---

## ✨ Fitur

| Halaman | Deskripsi |
|---|---|
| 🤖 **AI Chatbot** | Tanya jawab natural dengan AI seputar semua data sekolah |
| 👨‍🎓 **Data Siswa** | Cari siswa by nama, kelas, atau nomor absen |
| 👩‍🏫 **Data Guru** | Direktori guru lengkap dengan peran & mata pelajaran |
| 📚 **Perpustakaan** | Katalog buku dengan filter kategori & status stok |
| 🎯 **Ekstrakurikuler** | Info ekskul, jadwal, dan pembina |
| 📅 **Jadwal Pelajaran** | Jadwal per kelas, per hari |
| 🏫 **Profil Sekolah** | Visi, misi, dan statistik sekolah |

---

## 🚀 Cara Pakai

### 1. Clone repo ini
```bash
git clone https://github.com/username/sma-nusantara-chatbot.git
cd sma-nusantara-chatbot
```

### 2. Buat virtual environment
```bash
# Mac/Linux
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Setup API Key Gemini

> **API Key Gemini itu GRATIS!** Daftar di [Google AI Studio](https://aistudio.google.com/apikey) dan buat key baru.

Buat file `.streamlit/secrets.toml` di dalam folder project:
```toml
GEMINI_API_KEY = "AIza..."
```

Atau pakai environment variable:
```bash
# Mac/Linux
export GEMINI_API_KEY="AIza..."

# Windows
set GEMINI_API_KEY=AIza...
```

### 5. Jalankan!
```bash
streamlit run app.py
```

Buka browser dan akses `http://localhost:8501` 🎉

---

## 📁 Struktur Proyek

```
sma-nusantara-chatbot/
│
├── app.py                  # Main app — semua halaman & UI Streamlit
├── data.py                 # Database sekolah (siswa, guru, buku, dll.)
├── requirements.txt        # Python dependencies
├── README.md
│
└── .streamlit/
    └── secrets.toml        # API key (jangan di-commit ke GitHub!)
```

---

## 💬 Contoh Pertanyaan ke Chatbot

```
"Siapa siswa nomor absen 5 di kelas XI-IPS?"
"Guru mata pelajaran Fisika siapa?"
"Buku kimia apa yang masih tersedia di perpustakaan?"
"Kapan jadwal ekskul basket?"
"Siapa wali kelas XII-IPA?"
```

---

## ⚠️ Jangan Lupa

Tambahkan `.streamlit/secrets.toml` ke file `.gitignore` supaya API key-mu tidak ikut ke-push ke GitHub:

```gitignore
.streamlit/secrets.toml
venv/
__pycache__/
*.pyc
```

---

## 🛠️ Tech Stack

- **[Streamlit](https://streamlit.io)** — Framework web app Python
- **[Google Gemini 1.5 Flash](https://deepmind.google/technologies/gemini/)** — Model AI untuk chatbot
- **[google-generativeai](https://pypi.org/project/google-generativeai/)** — Python SDK untuk Gemini

---

## 📄 License

MIT License — bebas dipakai, dimodifikasi, dan didistribusikan.

---

<div align="center">
Dibuat dengan ☕ dan semangat belajar &nbsp;|&nbsp; SMA Nusantara Bangsa 2026
</div>
