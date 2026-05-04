# expert_system_cf.py
# Sistem Pakar Diagnosis Gangguan Kecemasan menggunakan Metode Certainty Factor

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
    "0": 0.0,
    "1": 0.2,
    "2": 0.4,
    "3": 0.6,
    "4": 0.8,
    "5": 1.0
}


def combine_cf(cf1, cf2):
    """Menggabungkan dua nilai Certainty Factor berdasarkan formula Shortliffe & Buchanan"""
    if cf1 >= 0 and cf2 >= 0:
        return cf1 + cf2 * (1 - cf1)
    elif cf1 < 0 and cf2 < 0:
        return cf1 + cf2 * (1 + cf1)
    else:
        return (cf1 + cf2) / (1 - min(abs(cf1), abs(cf2)))


def interpret_cf(cf):
    """Mengonversi nilai CF ke interpretasi deskriptif"""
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
    """
    Melakukan diagnosis gangguan kecemasan berdasarkan input gejala user.

    Args:
        user_input: dict dengan key symptom code dan value CF user (0.0 - 1.0)

    Returns:
        List hasil diagnosis sorted berdasarkan CF tertinggi
    """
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
    """Menjalankan versi console/CLI dari sistem pakar"""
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
        print(f"\nDiagnosis utama: {top['name']} ({top['percentage']}%)")
    else:
        print("\nTidak ditemukan indikasi gangguan kecemasan signifikan.")
    print("\nNOTE: Hasil ini bukan pengganti diagnosis profesional.")


if __name__ == "__main__":
    run_console()
