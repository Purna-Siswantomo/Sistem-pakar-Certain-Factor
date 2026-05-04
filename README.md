Sistem Pakar Diagnosis Gangguan Kecemasan Menggunakan Metode Certainty Factor

BAGIAN 1 — LANDASAN TEORI & REFERENSI
1.1 Sistem Pakar
Sistem pakar (Expert System) adalah cabang dari kecerdasan buatan (AI) yang meniru kemampuan pengambilan keputusan seorang pakar manusia dalam domain tertentu. Komponen utamanya terdiri dari:

Knowledge Base — basis pengetahuan berisi fakta dan aturan
Inference Engine — mesin inferensi yang memproses aturan
User Interface — antarmuka pengguna
Working Memory — memori kerja yang menyimpan fakta sementara

1.2 Certainty Factor (CF)
CF diperkenalkan oleh Shortliffe & Buchanan (1975) dalam sistem MYCIN untuk menangani ketidakpastian dalam diagnosis medis.
Formula dasar CF:
CF(H, E) = MB(H, E) - MD(H, E)
SimbolKeteranganCF(H,E)Certainty Factor hipotesis H berdasarkan evidence EMB(H,E)Measure of Belief (tingkat kepercayaan)MD(H,E)Measure of Disbelief (tingkat ketidakpercayaan)
Nilai CF pakar ditetapkan berdasarkan tingkat keyakinan pakar terhadap relasi gejala-penyakit:
KeteranganNilai CFTidak yakin0.0Sedikit yakin0.2Cukup yakin0.4Yakin0.6Sangat yakin0.8Pasti1.0
CF kombinasi (dua gejala atau lebih):
Jika CF1 dan CF2 keduanya positif:
CF_combine = CF1 + CF2 × (1 - CF1)
Jika CF1 positif, CF2 negatif:
CF_combine = (CF1 + CF2) / (1 - min(|CF1|, |CF2|))
Jika keduanya negatif:
CF_combine = CF1 + CF2 × (1 + CF1)
CF user — nilai keyakinan pengguna terhadap gejala yang dialami:
Pilihan PenggunaNilai CF UserTidak0.0Tidak tahu0.2Sedikit yakin0.4Cukup yakin0.6Yakin0.8Sangat yakin1.0
CF akhir per rule:
CF_hasil = CF_pakar × CF_user
1.3 Gangguan Kecemasan (Anxiety Disorder)
Berdasarkan DSM-5 (Diagnostic and Statistical Manual of Mental Disorders, 5th Edition), gangguan kecemasan yang dipilih untuk sistem ini:
KodeNama GangguanGADGeneralized Anxiety Disorder (Gangguan Kecemasan Umum)PDPanic Disorder (Gangguan Panik)SADSocial Anxiety Disorder (Gangguan Kecemasan Sosial)SPSpecific Phobia (Fobia Spesifik)
1.4 Referensi

Shortliffe, E.H., & Buchanan, B.G. (1975). A model of inexact reasoning in medicine. Mathematical Biosciences, 23(3-4), 351–379.
American Psychiatric Association. (2013). Diagnostic and Statistical Manual of Mental Disorders (DSM-5). Arlington, VA.
Kusrini. (2006). Sistem Pakar: Teori dan Aplikasi. Yogyakarta: Andi Offset.
Turban, E., Aronson, J.E., & Liang, T.P. (2005). Decision Support Systems and Intelligent Systems. Pearson Prentice Hall.
Hartati, S., & Iswanti, S. (2008). Sistem Pakar dan Pengembangannya. Yogyakarta: Graha Ilmu.


BAGIAN 2 — RULE BASE & TABEL GEJALA
2.1 Daftar Gejala (Knowledge Base)
KodeGejalaG01Merasa khawatir berlebihan hampir setiap hariG02Sulit mengendalikan rasa khawatirG03Mudah lelah tanpa sebab fisikG04Sulit berkonsentrasi / pikiran kosongG05Mudah marah / irritabilitasG06Ketegangan ototG07Gangguan tidur (sulit tidur / tidur tidak nyenyak)G08Detak jantung tiba-tiba sangat cepat (palpitasi)G09Berkeringat berlebihan secara tiba-tibaG10Gemetar atau gemetaranG11Sesak napas tiba-tibaG12Rasa tercekik atau tersedakG13Nyeri atau ketidaknyamanan dadaG14Mual atau gangguan perutG15Pusing, goyah, atau pingsanG16Takut kehilangan kendali atau menjadi gilaG17Takut matiG18Ketakutan intens terhadap situasi sosialG19Takut dipermalukan atau dihakimi orang lainG20Menghindari situasi sosial atau pertemuan umumG21Gemetar/memerah saat berhadapan dengan orangG22Ketakutan intens terhadap objek/situasi spesifikG23Respons ketakutan langsung saat berhadapan dengan stimulusG24Menghindari objek/situasi yang ditakuti secara aktifG25Ketakutan tidak proporsional dengan bahaya nyata

2.2 Tabel Rule Base + Nilai CF Pakar
🔷 GAD — Generalized Anxiety Disorder
RuleGejalaCF PakarR01G01 — Khawatir berlebihan hampir setiap hari0.8R02G02 — Sulit mengendalikan khawatir0.8R03G03 — Mudah lelah tanpa sebab fisik0.6R04G04 — Sulit berkonsentrasi0.6R05G05 — Mudah marah0.4R06G06 — Ketegangan otot0.6R07G07 — Gangguan tidur0.6
🔷 PD — Panic Disorder
RuleGejalaCF PakarR08G08 — Detak jantung tiba-tiba sangat cepat0.8R09G09 — Berkeringat berlebihan tiba-tiba0.6R10G10 — Gemetar tiba-tiba0.6R11G11 — Sesak napas tiba-tiba0.8R12G12 — Rasa tercekik0.6R13G13 — Nyeri dada0.6R14G14 — Mual atau gangguan perut0.4R15G15 — Pusing atau pingsan0.6R16G16 — Takut kehilangan kendali0.8R17G17 — Takut mati0.8
🔷 SAD — Social Anxiety Disorder
RuleGejalaCF PakarR18G18 — Ketakutan intens situasi sosial0.8R19G19 — Takut dipermalukan/dihakimi0.8R20G20 — Menghindari situasi sosial0.8R21G21 — Gemetar/memerah saat berhadapan orang0.6R22G07 — Gangguan tidur (sebelum acara sosial)0.4
🔷 SP — Specific Phobia
RuleGejalaCF PakarR23G22 — Ketakutan intens objek/situasi spesifik0.8R24G23 — Respons ketakutan langsung0.8R25G24 — Menghindari stimulus secara aktif0.8R26G25 — Ketakutan tidak proporsional0.6

2.3 Tabel Relasi Gejala–Penyakit (Ringkasan)
Kode GejalaGADPDSADSPG01✅ 0.8G02✅ 0.8G03✅ 0.6G04✅ 0.6G05✅ 0.4G06✅ 0.6G07✅ 0.6✅ 0.4G08✅ 0.8G09✅ 0.6G10✅ 0.6G11✅ 0.8G12✅ 0.6G13✅ 0.6G14✅ 0.4G15✅ 0.6G16✅ 0.8G17✅ 0.8G18✅ 0.8G19✅ 0.8G20✅ 0.8G21✅ 0.6G22✅ 0.8G23✅ 0.8G24✅ 0.8G25✅ 0.6

BAGIAN 3 — PERHITUNGAN CF MANUAL (CONTOH KASUS)
Skenario Kasus

Pasien A mengalami gejala berikut dengan tingkat keyakinan masing-masing:

GejalaCF UserG01 — Khawatir berlebihan0.8G02 — Sulit kendalikan khawatir0.6G04 — Sulit konsentrasi0.8G06 — Ketegangan otot0.6G07 — Gangguan tidur0.4

Langkah 1 — Hitung CF per Rule
CF_rule = CF_pakar × CF_user
RuleCF PakarCF UserCF RuleR01 (G01→GAD)0.80.80.64R02 (G02→GAD)0.80.60.48R04 (G04→GAD)0.60.80.48R06 (G06→GAD)0.60.60.36R07 (G07→GAD)0.60.40.24

Langkah 2 — Kombinasi CF Secara Bertahap
Kombinasi CF1 (R01) dan CF2 (R02):
CF_combine(1,2) = 0.64 + 0.48 × (1 - 0.64)
               = 0.64 + 0.48 × 0.36
               = 0.64 + 0.1728
               = 0.8128
Kombinasi hasil sebelumnya dengan CF3 (R04):
CF_combine(1,2,3) = 0.8128 + 0.48 × (1 - 0.8128)
                  = 0.8128 + 0.48 × 0.1872
                  = 0.8128 + 0.0899
                  = 0.9027
Kombinasi dengan CF4 (R06):
CF_combine(1..4) = 0.9027 + 0.36 × (1 - 0.9027)
                = 0.9027 + 0.36 × 0.0973
                = 0.9027 + 0.0350
                = 0.9377
Kombinasi dengan CF5 (R07):
CF_combine(1..5) = 0.9377 + 0.24 × (1 - 0.9377)
                = 0.9377 + 0.24 × 0.0623
                = 0.9377 + 0.0150
                = 0.9527

Langkah 3 — Konversi ke Persentase & Interpretasi
CF_final = 0.9527 → 95.27%
Range CFInterpretasi0.00 – 0.19Tidak terindikasi0.20 – 0.39Kemungkinan kecil0.40 – 0.59Kemungkinan sedang0.60 – 0.79Kemungkinan besar0.80 – 1.00Sangat terindikasi

✅ Kesimpulan: Pasien A sangat terindikasi mengalami Generalized Anxiety Disorder (GAD) dengan tingkat keyakinan 95.27%


BAGIAN 4 — IMPLEMENTASI KODE (PYTHON + WEB)
4.1 Core Logic Python
python# expert_system_cf.py

knowledge_base = {
    "GAD": {
        "name": "Generalized Anxiety Disorder",
        "symptoms": {
            "G01": 0.8, "G02": 0.8, "G03": 0.6,
            "G04": 0.6, "G05": 0.4, "G06": 0.6, "G07": 0.6
        }
    },
    "PD": {
        "name": "Panic Disorder",
        "symptoms": {
            "G08": 0.8, "G09": 0.6, "G10": 0.6,
            "G11": 0.8, "G12": 0.6, "G13": 0.6,
            "G14": 0.4, "G15": 0.6, "G16": 0.8, "G17": 0.8
        }
    },
    "SAD": {
        "name": "Social Anxiety Disorder",
        "symptoms": {
            "G18": 0.8, "G19": 0.8, "G20": 0.8,
            "G21": 0.6, "G07": 0.4
        }
    },
    "SP": {
        "name": "Specific Phobia",
        "symptoms": {
            "G22": 0.8, "G23": 0.8,
            "G24": 0.8, "G25": 0.6
        }
    }
}

symptoms_list = {
    "G01": "Merasa khawatir berlebihan hampir setiap hari",
    "G02": "Sulit mengendalikan rasa khawatir",
    "G03": "Mudah lelah tanpa sebab fisik",
    "G04": "Sulit berkonsentrasi / pikiran kosong",
    "G05": "Mudah marah / irritabilitas",
    "G06": "Ketegangan otot",
    "G07": "Gangguan tidur",
    "G08": "Detak jantung tiba-tiba sangat cepat",
    "G09": "Berkeringat berlebihan secara tiba-tiba",
    "G10": "Gemetar atau gemetaran",
    "G11": "Sesak napas tiba-tiba",
    "G12": "Rasa tercekik atau tersedak",
    "G13": "Nyeri atau ketidaknyamanan dada",
    "G14": "Mual atau gangguan perut",
    "G15": "Pusing, goyah, atau pingsan",
    "G16": "Takut kehilangan kendali atau menjadi gila",
    "G17": "Takut mati",
    "G18": "Ketakutan intens terhadap situasi sosial",
    "G19": "Takut dipermalukan atau dihakimi orang lain",
    "G20": "Menghindari situasi sosial atau pertemuan umum",
    "G21": "Gemetar/memerah saat berhadapan dengan orang",
    "G22": "Ketakutan intens terhadap objek/situasi spesifik",
    "G23": "Respons ketakutan langsung saat berhadapan stimulus",
    "G24": "Menghindari objek/situasi yang ditakuti secara aktif",
    "G25": "Ketakutan tidak proporsional dengan bahaya nyata"
}

cf_user_map = {
    "0": 0.0,  # Tidak
    "1": 0.2,  # Tidak tahu
    "2": 0.4,  # Sedikit yakin
    "3": 0.6,  # Cukup yakin
    "4": 0.8,  # Yakin
    "5": 1.0   # Sangat yakin
}

def combine_cf(cf1, cf2):
    if cf1 >= 0 and cf2 >= 0:
        return cf1 + cf2 * (1 - cf1)
    elif cf1 < 0 and cf2 < 0:
        return cf1 + cf2 * (1 + cf1)
    else:
        return (cf1 + cf2) / (1 - min(abs(cf1), abs(cf2)))

def interpret_cf(cf):
    if cf < 0.2:
        return "Tidak terindikasi"
    elif cf < 0.4:
        return "Kemungkinan kecil"
    elif cf < 0.6:
        return "Kemungkinan sedang"
    elif cf < 0.8:
        return "Kemungkinan besar"
    else:
        return "Sangat terindikasi"

def diagnose(user_input: dict) -> list:
    results = []
    for disorder_code, disorder_data in knowledge_base.items():
        cf_combined = None
        for symptom_code, cf_pakar in disorder_data["symptoms"].items():
            cf_user = user_input.get(symptom_code, 0.0)
            if cf_user == 0.0:
                continue
            cf_rule = cf_pakar * cf_user
            if cf_combined is None:
                cf_combined = cf_rule
            else:
                cf_combined = combine_cf(cf_combined, cf_rule)

        if cf_combined is None:
            cf_combined = 0.0

        results.append({
            "code": disorder_code,
            "name": disorder_data["name"],
            "cf": round(cf_combined, 4),
            "percentage": round(cf_combined * 100, 2),
            "interpretation": interpret_cf(cf_combined)
        })

    results.sort(key=lambda x: x["cf"], reverse=True)
    return results

def run_console():
    print("=" * 60)
    print("  SISTEM PAKAR DIAGNOSIS GANGGUAN KECEMASAN")
    print("  Metode: Certainty Factor")
    print("=" * 60)
    print("\nSkala keyakinan gejala:")
    print("0=Tidak  1=Tidak tahu  2=Sedikit yakin")
    print("3=Cukup yakin  4=Yakin  5=Sangat yakin\n")

    user_input = {}
    for code, description in symptoms_list.items():
        while True:
            val = input(f"[{code}] {description} (0-5): ").strip()
            if val in cf_user_map:
                user_input[code] = cf_user_map[val]
                break
            print("Input tidak valid, masukkan angka 0-5.")

    print("\n" + "=" * 60)
    print("  HASIL DIAGNOSIS")
    print("=" * 60)
    results = diagnose(user_input)
    for r in results:
        print(f"\n{r['code']} - {r['name']}")
        print(f"  CF     : {r['cf']} ({r['percentage']}%)")
        print(f"  Status : {r['interpretation']}")

    top = results[0]
    if top['cf'] >= 0.4:
        print(f"\n⚠️  Diagnosis utama: {top['name']} ({top['percentage']}%)")
    else:
        print("\n✅ Tidak ditemukan indikasi gangguan kecemasan signifikan.")
    print("\nNOTE: Hasil ini bukan pengganti diagnosis profesional.")

if __name__ == "__main__":
    run_console()

4.2 Web App (Flask)
python# app.py
from flask import Flask, render_template, request, jsonify
from expert_system_cf import diagnose, symptoms_list, cf_user_map

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html', symptoms=symptoms_list)

@app.route('/diagnose', methods=['POST'])
def diagnose_route():
    data = request.json
    user_input = {}
    for code in symptoms_list:
        raw = str(data.get(code, "0"))
        user_input[code] = cf_user_map.get(raw, 0.0)
    results = diagnose(user_input)
    return jsonify(results)

if __name__ == '__main__':
    app.run(debug=True)
html<!-- templates/index.html -->
<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8">
  <title>Sistem Pakar Gangguan Kecemasan</title>
  <style>
    body { font-family: Arial, sans-serif; max-width: 800px; margin: auto; padding: 20px; }
    .symptom-item { margin: 10px 0; padding: 10px; background: #f5f5f5; border-radius: 5px; }
    select { padding: 5px; margin-left: 10px; }
    button { background: #4a90e2; color: white; padding: 12px 30px;
             border: none; border-radius: 5px; cursor: pointer; font-size: 16px; }
    .result-card { padding: 15px; margin: 10px 0; border-radius: 8px; border-left: 5px solid; }
    .high { border-color: #e74c3c; background: #fdecea; }
    .medium { border-color: #f39c12; background: #fef9e7; }
    .low { border-color: #2ecc71; background: #eafaf1; }
    .progress-bar { background: #ddd; border-radius: 10px; height: 20px; margin-top: 8px; }
    .progress-fill { height: 100%; border-radius: 10px; background: #4a90e2; transition: width 0.5s; }
  </style>
</head>
<body>
  <h1>🧠 Sistem Pakar Diagnosis Gangguan Kecemasan</h1>
  <p>Pilih tingkat keyakinan Anda terhadap setiap gejala yang dialami:</p>

  <div id="symptoms-form">
    {% for code, desc in symptoms.items() %}
    <div class="symptom-item">
      <label><strong>[{{code}}]</strong> {{desc}}</label>
      <select id="{{code}}">
        <option value="0">Tidak (0.0)</option>
        <option value="1">Tidak tahu (0.2)</option>
        <option value="2">Sedikit yakin (0.4)</option>
        <option value="3">Cukup yakin (0.6)</option>
        <option value="4">Yakin (0.8)</option>
        <option value="5">Sangat yakin (1.0)</option>
      </select>
    </div>
    {% endfor %}
  </div>

  <br>
  <button onclick="submitDiagnosis()">🔍 Diagnosa Sekarang</button>

  <div id="results" style="margin-top:30px;"></div>

  <script>
    async function submitDiagnosis() {
      const data = {};
      document.querySelectorAll('select').forEach(sel => {
        data[sel.id] = sel.value;
      });

      const res = await fetch('/diagnose', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(data)
      });

      const results = await res.json();
      let html = '<h2>📊 Hasil Diagnosis</h2>';

      results.forEach((r, i) => {
        const cls = r.cf >= 0.8 ? 'high' : r.cf >= 0.4 ? 'medium' : 'low';
        html += `
          <div class="result-card ${cls}">
            <strong>#${i+1} ${r.code} — ${r.name}</strong><br>
            CF: ${r.cf} (${r.percentage}%) — <em>${r.interpretation}</em>
            <div class="progress-bar">
              <div class="progress-fill" style="width:${r.percentage}%"></div>
            </div>
          </div>`;
      });

      html += '<p><small>⚠️ Hasil ini bukan pengganti diagnosis profesional.</small></p>';
      document.getElementById('results').innerHTML = html;
    }
  </script>
</body>
</html>

4.3 Struktur Folder Project
anxiety_expert_system/
│
├── app.py                  # Flask web server
├── expert_system_cf.py     # Core logic CF
├── templates/
│   └── index.html          # UI web
├── static/                 # (opsional: CSS/JS tambahan)
└── requirements.txt        # flask

4.4 Cara Menjalankan
bash# Install dependency
pip install flask

# Jalankan web app
python app.py

# Atau jalankan versi console saja
python expert_system_cf.py

✅ RINGKASAN SISTEM
AspekDetailMetodeCertainty Factor (Shortliffe & Buchanan)GangguanGAD, PD, SAD, SPTotal Gejala25 gejalaTotal Rule26 ruleInputCF User (0.0 – 1.0)OutputCF diagnosis + interpretasiPlatformConsole Python / Web Flask