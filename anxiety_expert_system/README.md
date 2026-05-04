# Sistem Pakar Diagnosis Gangguan Kecemasan

Sistem pakar untuk mendiagnosis gangguan kecemasan (Anxiety Disorder) menggunakan metode Certainty Factor (CF).

## Struktur Folder

```
anxiety_expert_system/
├── app.py                  # Flask web server
├── expert_system_cf.py     # Core logic Certainty Factor
├── templates/
│   └── index.html          # UI web
├── static/
│   └── style.css           # Custom CSS (opsional)
├── requirements.txt        # Dependencies
└── README.md               # Dokumentasi project
```

## Cara Menjalankan

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Jalankan Web App

```bash
python app.py
```

Kemudian buka browser di `http://127.0.0.1:5000`

### 3. Jalankan Versi Console (CLI)

```bash
python expert_system_cf.py
```

## Gangguan Kecemasan yang Dideteksi

| Kode | Nama Gangguan | Deskripsi |
|------|---------------|-----------|
| GAD | Generalized Anxiety Disorder | Gangguan Kecemasan Umum |
| PD | Panic Disorder | Gangguan Panik |
| SAD | Social Anxiety Disorder | Gangguan Kecemasan Sosial |
| SP | Specific Phobia | Fobia Spesifik |

## Metode Certainty Factor

Sistem ini menggunakan metode Certainty Factor dari sistem MYCIN:
- CF pakar: Ditentukan berdasarkan tingkat keyakinan pakar terhadap gejala-penyakit
- CF user: Input dari pengguna (0-5, mewakili tingkat keyakinan)
- CF hasil: CF_pakar × CF_user
- Kombinasi: Menggunakan formula Shortliffe & Buchanan

## Disclaimer

Hasil diagnosis ini **bukan pengganti** evaluasi dari profesional kesehatan mental. Jika Anda mengalami gejala gangguan kecemasan yang mengganggu aktivitas sehari-hari, segera konsultasikan ke dokter atau psikolog.
