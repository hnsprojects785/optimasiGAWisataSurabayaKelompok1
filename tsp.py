import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
import random
import io

# ─────────────────────────────────────────────
# DATA BAWAAN
# ─────────────────────────────────────────────
DEFAULT_WISATA = [
    {"no": 1,  "var": "x1",  "nama": "Universitas Airlangga Kampus C",  "kategori": "Titik Awal",                 "waktu": 0.0},
    {"no": 2,  "var": "x2",  "nama": "Kenjeran Park",                    "kategori": "Wisata Pantai",              "waktu": 2.0},
    {"no": 3,  "var": "x3",  "nama": "Pantai Kenjeran Lama",             "kategori": "Wisata Pantai",              "waktu": 2.0},
    {"no": 4,  "var": "x4",  "nama": "Monumen Kapal Selam",              "kategori": "Wisata Sejarah",             "waktu": 2.0},
    {"no": 5,  "var": "x5",  "nama": "Museum De Javasche Bank",          "kategori": "Wisata Edukasi",             "waktu": 2.0},
    {"no": 6,  "var": "x6",  "nama": "Kebun Binatang Surabaya",          "kategori": "Wisata Edukasi",             "waktu": 2.0},
    {"no": 7,  "var": "x7",  "nama": "Monumen Tugu Pahlawan",            "kategori": "Wisata Sejarah",             "waktu": 2.0},
    {"no": 8,  "var": "x8",  "nama": "Taman Apsari",                     "kategori": "Wisata Bermain",             "waktu": 2.0},
    {"no": 9,  "var": "x9",  "nama": "Taman Prestasi Surabaya",          "kategori": "Wisata Bermain",             "waktu": 2.0},
    {"no": 10, "var": "x10", "nama": "Kebun Raya Mangrove",              "kategori": "Wisata Edukasi",             "waktu": 2.0},
    {"no": 11, "var": "x11", "nama": "Taman Harmoni",                    "kategori": "Wisata Bermain",             "waktu": 2.0},
    {"no": 12, "var": "x12", "nama": "Taman Bhineka",                    "kategori": "Wisata Edukasi",             "waktu": 2.0},
    {"no": 13, "var": "x13", "nama": "Wisata Prahu Kalimas",             "kategori": "Wisata Bermain",             "waktu": 2.0},
    {"no": 14, "var": "x14", "nama": "Museum Pendidikan Surabaya",       "kategori": "Wisata Edukasi",             "waktu": 2.0},
    {"no": 15, "var": "x15", "nama": "Museum W.R.Supratman",             "kategori": "Wisata Edukasi",             "waktu": 2.0},
    {"no": 16, "var": "x16", "nama": "Taman Bungkul",                    "kategori": "Wisata Bermain",             "waktu": 2.0},
    {"no": 17, "var": "x17", "nama": "Surabaya North Quay",              "kategori": "Wisata Edukasi",             "waktu": 2.0},
    {"no": 18, "var": "x18", "nama": "Museum TNI AL Jalesveva Jayamahe", "kategori": "Wisata Edukasi",             "waktu": 2.0},
    {"no": 19, "var": "x19", "nama": "Masjid Muhamad Cheng Hoo",         "kategori": "Wisata Religi",              "waktu": 2.0},
    {"no": 20, "var": "x20", "nama": "Taman Air Mancur Pelangi",         "kategori": "Wisata Bermain",             "waktu": 2.0},
    {"no": 21, "var": "x21", "nama": "Kota Lama Surabaya",               "kategori": "Wisata Bermain",             "waktu": 2.0},
    {"no": 22, "var": "x22", "nama": "Jalan Tunjungan",                  "kategori": "Wisata Kuliner",             "waktu": 2.0},
    {"no": 23, "var": "x23", "nama": "Museum H.O.S. Tjokroaminoto",      "kategori": "Wisata Edukasi",             "waktu": 2.0},
    {"no": 24, "var": "x24", "nama": "Taman Mozaik",                     "kategori": "Wisata Bermain",             "waktu": 2.0},
    {"no": 25, "var": "x25", "nama": "Alun-alun Surabaya",               "kategori": "Wisata Edukasi dan Sejarah", "waktu": 2.0},
]

DEFAULT_RAW_MATRIX = [
    [0, 10, 13, 14, 29, 24, 26, 18, 16, 29, 15, 17, 16, 18, 20, 22, 42, 27, 18, 14, 28, 20, 21, 41, 16],
    [8, 0, 4, 21, 26, 31, 23, 22, 22, 37, 15, 17, 22, 22, 17, 28, 38, 24, 20, 4, 27, 25, 24, 47, 23],
    [12, 4, 0, 25, 31, 35, 29, 27, 27, 42, 19, 21, 26, 26, 21, 33, 43, 28, 24, 1, 31, 29, 28, 51, 26],
    [13, 21, 23, 0, 13, 10, 12, 4, 3, 38, 25, 26, 2, 4, 11, 7, 30, 17, 7, 24, 13, 6, 6, 26, 1],
    [20, 19, 21, 12, 0, 18, 4, 9, 11, 46, 32, 34, 10, 9, 12, 16, 17, 6, 9, 22, 1, 7, 7, 32, 9],
    [25, 32, 35, 14, 19, 0, 17, 12, 14, 28, 27, 22, 13, 13, 20, 5, 29, 24, 17, 30, 18, 15, 15, 18, 11],
    [18, 22, 25, 9, 5, 15, 0, 6, 8, 43, 30, 31, 8, 7, 11, 13, 20, 11, 9, 25, 5, 5, 5, 29, 6],
    [12, 20, 23, 4, 13, 9, 11, 0, 2, 37, 25, 26, 2, 3, 10, 7, 24, 17, 6, 23, 13, 6, 6, 25, 1],
    [13, 21, 24, 4, 12, 11, 10, 2, 0, 38, 25, 26, 2, 1, 10, 9, 27, 15, 5, 24, 12, 4, 4, 28, 2],
    [30, 38, 41, 40, 54, 35, 52, 44, 43, 0, 27, 25, 43, 44, 48, 36, 56, 55, 45, 41, 54, 47, 47, 38, 41],
    [17, 18, 21, 25, 38, 27, 37, 29, 27, 26, 0, 3, 27, 29, 32, 26, 55, 39, 71, 21, 39, 31, 32, 43, 45],
    [20, 22, 25, 27, 41, 26, 39, 32, 30, 24, 3, 0, 30, 32, 35, 25, 57, 43, 69, 25, 41, 34, 34, 39, 29],
    [16, 20, 23, 4, 13, 12, 11, 2, 1, 38, 25, 26, 0, 2, 10, 10, 29, 16, 5, 24, 13, 4, 5, 29, 3],
    [16, 19, 22, 5, 11, 12, 8, 3, 3, 38, 26, 27, 3, 0, 8, 10, 27, 14, 4, 22, 11, 2, 3, 28, 3],
    [18, 16, 19, 8, 17, 19, 14, 9, 9, 40, 28, 28, 8, 9, 0, 16, 32, 17, 6, 19, 17, 11, 11, 35, 10],
    [23, 31, 34, 12, 22, 2, 20, 13, 14, 33, 27, 24, 14, 14, 20, 0, 37, 28, 16, 34, 22, 16, 16, 19, 13],
    [34, 31, 34, 29, 17, 35, 21, 25, 27, 62, 45, 47, 27, 26, 26, 33, 0, 11, 24, 34, 17, 25, 24, 39, 26],
    [23, 21, 24, 19, 6, 25, 10, 15, 17, 53, 35, 37, 17, 16, 16, 22, 17, 0, 15, 25, 7, 14, 14, 41, 15],
    [15, 18, 21, 7, 12, 15, 10, 6, 5, 41, 28, 29, 5, 5, 7, 13, 30, 14, 0, 21, 13, 8, 7, 32, 6],
    [12, 4, 1, 24, 30, 35, 27, 26, 26, 41, 19, 21, 26, 26, 20, 32, 41, 27, 23, 0, 30, 28, 27, 51, 26],
    [21, 19, 23, 10, 1, 15, 4, 10, 10, 38, 27, 36, 11, 10, 15, 20, 12, 6, 10, 26, 0, 9, 8, 27, 12],
    [16, 18, 22, 5, 6, 11, 3, 5, 3, 32, 22, 30, 4, 2, 11, 15, 18, 13, 7, 26, 7, 0, 3, 28, 5],
    [17, 16, 20, 6, 6, 12, 3, 5, 4, 33, 22, 30, 4, 3, 10, 15, 18, 12, 6, 23, 6, 5, 0, 28, 5],
    [29, 33, 38, 20, 25, 14, 23, 19, 21, 35, 31, 36, 27, 28, 33, 18, 34, 33, 30, 46, 28, 26, 29, 0, 25],
    [12, 15, 19, 1, 7, 8, 5, 1, 2, 28, 18, 25, 2, 3, 9, 11, 20, 15, 5, 22, 8, 2, 5, 24, 0]
]

KATEGORI_COLOR = {
    "Titik Awal":                 "#ef4444",
    "Wisata Pantai":              "#3b82f6",
    "Wisata Sejarah":             "#f97316",
    "Wisata Edukasi":             "#22c55e",
    "Wisata Bermain":             "#a855f7",
    "Wisata Kuliner":             "#eab308",
    "Wisata Religi":              "#14b8a6",
    "Wisata Edukasi dan Sejarah": "#64748b",
}

# ─────────────────────────────────────────────
# PARSE XLSX
# ─────────────────────────────────────────────
def parse_xlsx(file_bytes):
    xls    = pd.ExcelFile(io.BytesIO(file_bytes))
    sheets = xls.sheet_names

    daftar_sheet = next(
        (s for s in sheets if "daftar" in s.lower() or "wisata" in s.lower()), None
    )
    if daftar_sheet is None:
        raise ValueError(f"Sheet daftar wisata tidak ditemukan. Sheet tersedia: {sheets}")

    matriks_sheet = next(
        (s for s in sheets if ("matriks" in s.lower() or "matrix" in s.lower()) and "copy" not in s.lower()), None
    )
    if matriks_sheet is None:
        raise ValueError(f"Sheet matriks tidak ditemukan. Sheet tersedia: {sheets}")

    df_w = xls.parse(daftar_sheet)
    df_w.columns = [str(c).strip() for c in df_w.columns]

    def find_col(df, kws):
        for kw in kws:
            for c in df.columns:
                if kw.lower() in c.lower():
                    return c
        return None

    col_no  = find_col(df_w, ["no", "nomor", "#"])
    col_var = find_col(df_w, ["variabel", "var"])
    col_nam = find_col(df_w, ["nama"])
    col_kat = find_col(df_w, ["kategori", "jenis"])
    col_wkt = find_col(df_w, ["waktu", "jam", "time"])

    if not col_nam:
        raise ValueError("Kolom 'Nama' tidak ditemukan di sheet daftar wisata.")

    wisata_list = []
    for i, row in df_w.iterrows():
        nama = str(row[col_nam]).strip() if col_nam else f"Wisata {i+1}"
        if not nama or nama.lower() in ("nan", "none", ""):
            continue
        no  = int(row[col_no])  if col_no  and not pd.isna(row[col_no])  else (i + 1)
        var = str(row[col_var]).strip() if col_var and not pd.isna(row[col_var]) else f"x{no}"
        kat = str(row[col_kat]).strip() if col_kat and not pd.isna(row[col_kat]) else "Wisata Umum"
        wkt = 0.0
        if col_wkt and not pd.isna(row[col_wkt]):
            try:
                wkt = float(str(row[col_wkt]).replace(",", "."))
            except ValueError:
                wkt = 0.0
        wisata_list.append({"no": no, "var": var, "nama": nama, "kategori": kat, "waktu": wkt})

    if len(wisata_list) < 2:
        raise ValueError("Minimal 2 baris data wisata.")

    # baca matriks
    df_raw = xls.parse(matriks_sheet, header=None, index_col=None)
    df_raw = df_raw.dropna(how="all").dropna(axis=1, how="all")

    first_row = df_raw.iloc[0]
    first_col = df_raw.iloc[:, 0]

    def is_label_series(s):
        try:
            pd.to_numeric(s, errors="raise")
            return False
        except (ValueError, TypeError):
            return True

    col_is_label = is_label_series(first_col)
    row_is_header = is_label_series(first_row) or (
        pd.isna(df_raw.iloc[0, 0]) or str(df_raw.iloc[0, 0]).strip() in ("", "nan", "None")
    )

    sr = 1 if row_is_header else 0
    sc = 1 if col_is_label  else 0
    df_mat = df_raw.iloc[sr:, sc:].reset_index(drop=True)
    df_mat.columns = range(df_mat.shape[1])

    n_w = len(wisata_list)
    if df_mat.shape[0] != n_w or df_mat.shape[1] != n_w:
        raise ValueError(
            f"Ukuran matriks ({df_mat.shape[0]}×{df_mat.shape[1]}) "
            f"≠ jumlah wisata ({n_w}×{n_w})."
        )
    return wisata_list, df_mat.values.astype(float)


# ═════════════════════════════════════════════════════════════
# ALGORITMA GENETIKA — DISELARASKAN DENGAN LANGKAH MANUAL BAB IV
# ═════════════════════════════════════════════════════════════
#
# Perbedaan penting dari versi sebelumnya (diperbaiki agar sesuai makalah):
#   1. Waktu kunjungan per destinasi memakai kolom "waktu" (jam) pada
#      data wisata (waktu kunjungan/istirahat yang berbeda tiap tempat),
#      ikut dijumlahkan langsung ke f(x).
#   2. Fitness memakai rumus rank-based sesuai BAB III:
#         fit_k(x) = max_k f_k(x) + min_k f_k(x) - f_k(x)
#      (bukan 1/f(x)).
#   3. Pembentukan generasi baru mengikuti 2 tahap seperti di makalah:
#        a. Roulette Wheel memilih CALON induk crossover & CALON induk
#           mutasi secara terpisah (masing-masing sebanyak pop_size).
#        b. Uji probabilitas: r_i < Pc -> jadi induk crossover;
#                              r_i < Pm -> jadi induk mutasi.
#        c. Induk crossover dipasangkan berurutan lalu di-Cycle-Crossover.
#           Induk mutasi langsung di-Inversion-Mutation (tanpa uji ulang).
#        d. Semua anak (hasil crossover) + hasil mutasi dievaluasi, lalu
#           dipilih lagi dengan Roulette Wheel sebanyak pop_size untuk
#           menjadi populasi generasi berikutnya.
#   4. Kromosom terbaik (rute dengan f(x) minimum) pada tiap generasi
#      HANYA DICATAT sebagai hasil terbaik-sejauh-ini (best-ever), sesuai
#      langkah (c) BAB III - tidak disisipkan paksa / dipertahankan ke
#      populasi generasi berikutnya (bukan elitism), sama seperti contoh
#      numerik di BAB IV yang tidak memasukkan kromosom tersebut ke
#      populasi baru secara paksa.

def hitung_jarak_rute(kromosom, dist, wisata):
    """f(x) = total waktu perjalanan + total waktu kunjungan (memakai waktu
    kunjungan per tempat dari kolom 'Waktu (jam)' pada data wisata)."""
    rute = [0] + kromosom
    waktu_perjalanan = 0.0
    for i in range(len(rute) - 1):
        waktu_perjalanan += dist[rute[i]][rute[i + 1]]
    waktu_wisata = sum(wisata[n]["waktu"] * 60.0 for n in kromosom)
    return waktu_perjalanan + waktu_wisata


def hitung_fitness_list(f_list):
    """fit_k(x) = max f(x) + min f(x) - f_k(x)  (sesuai rumus BAB III)"""
    fmax, fmin = max(f_list), min(f_list)
    return [fmax + fmin - f for f in f_list]


def buat_populasi(ukuran, nodes):
    pop = []
    for _ in range(ukuran):
        k = nodes[:]
        random.shuffle(k)
        pop.append(k)
    return pop


def roulette_select_indices(fit_list, n_draws):
    """Roulette wheel berdasarkan fitness kumulatif, mengembalikan indeks
    terpilih beserta bilangan acak dan tabel kumulatif (untuk ditampilkan)."""
    total = sum(fit_list)
    q, acc = [], 0.0
    for f in fit_list:
        acc += f
        q.append(acc / total if total > 0 else 0.0)

    idx_terpilih, draws = [], []
    for _ in range(n_draws):
        r = random.random()
        idx = next((i for i, qi in enumerate(q) if r <= qi), len(q) - 1)
        draws.append(r)
        idx_terpilih.append(idx)
    return idx_terpilih, draws, q


def uji_probabilitas(idx_list, prob):
    """Uji r_i < prob untuk tiap calon induk. Yang lolos jadi induk sebenarnya."""
    lolos, draws = [], []
    for idx in idx_list:
        r = random.random()
        draws.append(r)
        if r < prob:
            lolos.append(idx)
    return lolos, draws


def pasangkan_induk(idx_list):
    """Pasangkan berurutan (i0,i1),(i2,i3),... Jika ganjil, elemen terakhir
    dipasangkan dengan elemen pertama (wrap-around) agar tetap genap."""
    if len(idx_list) < 2:
        return []
    lst = idx_list[:]
    if len(lst) % 2 == 1:
        lst.append(lst[0])
    return [(lst[i], lst[i + 1]) for i in range(0, len(lst), 2)]


def cycle_crossover(p1, p2):
    n       = len(p1)
    visited = [False] * n
    cycles  = []
    idx     = 0
    while idx < n:
        if not visited[idx]:
            siklus, cur = [], idx
            while not visited[cur]:
                visited[cur] = True
                siklus.append(cur)
                cur = p2.index(p1[cur])
            cycles.append(siklus)
        idx += 1
        while idx < n and visited[idx]:
            idx += 1

    c1, c2 = [None] * n, [None] * n
    for ci, siklus in enumerate(cycles):
        for pos in siklus:
            if ci % 2 == 0:
                c1[pos], c2[pos] = p1[pos], p2[pos]
            else:
                c1[pos], c2[pos] = p2[pos], p1[pos]
    return c1, c2, cycles


def inversion_mutation_forced(kromosom):
    """Induk yang sudah lolos uji Pm PASTI dimutasi (tanpa uji ulang),
    sesuai contoh di BAB IV: dua titik acak i<j, segmen dibalik."""
    k = kromosom[:]
    n = len(k)
    if n < 2:
        return k, 0, 0
    i = random.randint(0, n - 2)
    j = random.randint(i + 1, n - 1)
    k[i:j + 1] = k[i:j + 1][::-1]
    return k, i, j


def jalankan_ga(nodes, dist, wisata, pop_size, max_gen, pc, pm, seed=None):
    if seed is not None:
        random.seed(seed)

    pop    = buat_populasi(pop_size, nodes)
    best_k = None
    best_j = float("inf")
    log    = []

    for gen in range(max_gen):
        # 1. Evaluasi & fitness populasi saat ini
        f_list   = [hitung_jarak_rute(k, dist, wisata) for k in pop]
        fit_list = hitung_fitness_list(f_list)

        # 2. Kromosom terbaik generasi ini (hanya dicatat, TIDAK disisipkan paksa)
        idx_elite = int(np.argmin(f_list))
        elite_k, elite_j = pop[idx_elite][:], f_list[idx_elite]
        if elite_j < best_j:
            best_j = elite_j
            best_k = elite_k[:]

        # 3. Roulette wheel -> calon induk crossover & calon induk mutasi (terpisah)
        cand_cx_idx, cand_cx_r, q_cx = roulette_select_indices(fit_list, pop_size)
        cand_mt_idx, cand_mt_r, q_mt = roulette_select_indices(fit_list, pop_size)

        # 4. Uji probabilitas Pc / Pm -> induk sebenarnya
        induk_cx, thr_cx_r = uji_probabilitas(cand_cx_idx, pc)
        induk_mt, thr_mt_r = uji_probabilitas(cand_mt_idx, pm)

        # 5. Cycle Crossover pada pasangan induk crossover
        pairs = pasangkan_induk(induk_cx)
        anak, cx_details = [], []
        for (i1, i2) in pairs:
            p1, p2 = pop[i1], pop[i2]
            c1, c2, cycles = cycle_crossover(p1, p2)
            anak += [c1, c2]
            cx_details.append({
                "i1": i1, "i2": i2, "p1": p1, "p2": p2,
                "c1": c1, "c2": c2, "cycles": cycles,
                "j_c1": hitung_jarak_rute(c1, dist, wisata),
                "j_c2": hitung_jarak_rute(c2, dist, wisata),
            })

        # 6. Inversion Mutation langsung pada tiap induk mutasi terpilih
        mutasi, mt_details = [], []
        for i in induk_mt:
            base = pop[i]
            m, pi, pj = inversion_mutation_forced(base)
            mutasi.append(m)
            mt_details.append({
                "i": i, "base": base, "hasil": m, "pi": pi, "pj": pj,
                "j_base": hitung_jarak_rute(base, dist, wisata),
                "j_hasil": hitung_jarak_rute(m, dist, wisata),
            })

        # 7. Kumpulkan pool anak + mutasi, evaluasi
        pool = anak + mutasi
        if not pool:                      # fallback jika tidak ada yg lolos sama sekali
            pool = [p[:] for p in pop]
        pool_f   = [hitung_jarak_rute(k, dist, wisata) for k in pool]
        pool_fit = hitung_fitness_list(pool_f)

        # 8. Roulette Wheel generasi baru dari pool
        sel_idx, sel_r, q_pool = roulette_select_indices(pool_fit, pop_size)
        pop_baru = [pool[i][:] for i in sel_idx]

        log.append({
            "gen": gen + 1,
            "elite_k": elite_k, "elite_j": elite_j, "best_ever": best_j,
            "avg": float(np.mean(f_list)),
            "f_list": f_list, "fit_list": fit_list,
            "cand_cx_idx": cand_cx_idx, "cand_cx_r": cand_cx_r, "q_cx": q_cx,
            "induk_cx": induk_cx, "thr_cx_r": thr_cx_r,
            "pairs": pairs, "cx_details": cx_details,
            "cand_mt_idx": cand_mt_idx, "cand_mt_r": cand_mt_r, "q_mt": q_mt,
            "induk_mt": induk_mt, "thr_mt_r": thr_mt_r, "mt_details": mt_details,
            "pool": pool, "pool_f": pool_f, "pool_fit": pool_fit, "q_pool": q_pool,
            "sel_idx": sel_idx, "sel_r": sel_r,
        })

        pop = pop_baru

    return log, best_k, best_j


# ─────────────────────────────────────────────
# STREAMLIT UI
# ─────────────────────────────────────────────

st.set_page_config(
    page_title="GA Wisata Surabaya",
    page_icon="🗺️",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

html, body, [class*="css"] {
    font-family: 'Space Grotesk', sans-serif;
}
.block-container { padding-top: 1.2rem; }

[data-testid="stSidebar"] { background: #0f172a; }
[data-testid="stSidebar"] * { color: #cbd5e1 !important; }
[data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 {
    color: #f8fafc !important; font-weight: 700; letter-spacing: -.3px;
}
[data-testid="stSidebar"] .stSlider label,
[data-testid="stSidebar"] .stNumberInput label,
[data-testid="stSidebar"] .stFileUploader label {
    color: #94a3b8 !important; font-size: .82rem !important;
}
[data-testid="stSidebar"] hr { border-color: #1e293b !important; }

[data-testid="stFileUploader"] section {
    background-color: #1e293b !important;
    border: 1px dashed #334155 !important;
    padding: 20px !important;
}
[data-testid="stFileUploader"] button {
    background-color: #334155 !important;
    color: #cbd5e1 !important;
    border: 1px solid #475569 !important;
    border-radius: 8px !important;
}
[data-testid="stFileUploader"] button:hover {
    background-color: #475569 !important;
    border-color: #64748b !important;
    color: #ffffff !important;
}
[data-testid="stFileUploader"] section div div { color: #94a3b8 !important; }
[data-testid="stFileUploader"] svg { fill: #94a3b8 !important; }

h1 { font-size: 2rem !important; font-weight: 700 !important; color: #0f172a !important; letter-spacing: -.5px; }
h2, h3 { color: #1e293b !important; font-weight: 600 !important; }

.kpi-row { display:flex; gap:1rem; margin:.8rem 0 1.2rem; flex-wrap:wrap; }
.kpi { flex:1; min-width:130px; background:#0f172a; border:1px solid #e2e8f0;
       border-radius:12px; padding:1rem 1.2rem; }
.kpi .label { font-size:.75rem; font-weight:600; text-transform:uppercase;
              letter-spacing:.06em; color:#64748b; margin-bottom:.25rem; }
.kpi .value { font-size:1.5rem; font-weight:700; color:#f8fafc; }
.kpi .sub   { font-size:.75rem; color:#94a3b8; }

.step-box {
    background: #0f172a; color: #e2e8f0; border-radius: 10px;
    padding: .9rem 1.1rem; font-family: 'JetBrains Mono', monospace;
    font-size: .78rem; line-height: 1.8; margin: .5rem 0;
}
.hl-yellow { color:#fbbf24; font-weight:600; }
.hl-green  { color:#4ade80; font-weight:600; }
.hl-red    { color:#f87171; font-weight:600; }
.hl-blue   { color:#60a5fa; font-weight:600; }
.hl-purple { color:#c084fc; font-weight:600; }

.day-card { border-radius:12px; padding:1.1rem 1.3rem; margin:.5rem 0 1rem; }
.day-card-h1 { background:#eff6ff; border:1px solid #bfdbfe; }
.day-card-h2 { background:#f0fdf4; border:1px solid #bbf7d0; }
.day-card .day-title { font-size:1rem; font-weight:700; color:#1e293b; margin-bottom:.5rem; }
.day-card .dest-list { font-size:.84rem; color:#334155; line-height:2; }
.badge { display:inline-block; padding:.15rem .5rem; border-radius:999px; font-size:.72rem; font-weight:600; margin-left:.4rem; }

[data-baseweb="tab-list"] { gap:.5rem; }
[data-baseweb="tab"] { font-weight:600 !important; font-size:.85rem !important; border-radius:8px !important; }

[data-testid="stExpander"] { border: 1px solid #e2e8f0 !important; border-radius: 10px !important; }

.route-pill {
    display:inline-block; background:#f1f5f9; border:1px solid #e2e8f0;
    border-radius:8px; padding:.25rem .6rem; font-size:.8rem; font-weight:600;
    color:#334155; margin:.15rem;
}
.route-pill.depot { background:#fef2f2; border-color:#fecaca; color:#ef4444; }
.arrow { color:#94a3b8; font-size:.9rem; margin:0 .1rem; }
</style>
""", unsafe_allow_html=True)


def rute_str(kromosom, wisata, dgn_depot=True):
    parts = [f"x{wisata[n]['no']}" for n in kromosom]
    return ("UNAIR → " if dgn_depot else "") + " → ".join(parts)


# ══════════════════════════════════════════════
# SIDEBAR
# ══════════════════════════════════════════════
with st.sidebar:
    st.markdown("## 🗺️ GA Wisata Surabaya")
    st.markdown("Optimasi Rute · Open TSP")
    st.markdown("---")

    st.markdown("### 📂 Upload Data")
    uploaded = st.file_uploader(
        "File Excel (.xlsx)",
        type=["xlsx"],
        help="Butuh 2 sheet: 'Tabel Daftar Wisata' & 'Matriks'.",
    )

    if uploaded is not None:
        try:
            raw = uploaded.read()
            WISATA, DIST_MATRIX = parse_xlsx(raw)
            DIST_MATRIX = np.array(DIST_MATRIX, dtype=float)
            st.success(f"✅ {len(WISATA)} tempat wisata dimuat.")
            st.session_state["data_src"] = "upload"
        except Exception as e:
            st.error(f"❌ {e}")
            WISATA      = DEFAULT_WISATA
            DIST_MATRIX = np.array(DEFAULT_RAW_MATRIX, dtype=float)
            st.session_state["data_src"] = "default"
    else:
        WISATA      = DEFAULT_WISATA
        DIST_MATRIX = np.array(DEFAULT_RAW_MATRIX, dtype=float)
        st.session_state["data_src"] = "default"

    st.session_state["WISATA"]      = WISATA
    st.session_state["DIST_MATRIX"] = DIST_MATRIX

    st.markdown("---")
    st.markdown("### ⚙️ Parameter GA")

    pop_size  = st.number_input("Ukuran Populasi",  10, 1000, 10, 10)
    max_gen   = st.number_input("Maksimum Generasi", 1, 1000, 1, 10)
    pc = st.slider("Crossover Rate (Pc)", 0.1, 1.0, 0.70, 0.05, format="%.2f")
    pm = st.slider("Mutation Rate (Pm)",  0.01, 0.50, 0.05, 0.01, format="%.2f")

    st.markdown("---")
    st.markdown("### 🎲 Random Seed")
    use_seed = st.toggle("Aktifkan Seed", value=False)
    seed_val = None
    if use_seed:
        seed_val = st.number_input("Nilai Seed", 0, 99999, 42)

    st.markdown("---")
    run_btn = st.button("🚀 Jalankan GA", use_container_width=True, type="primary")


# ══════════════════════════════════════════════
# DATA DARI SESSION
# ══════════════════════════════════════════════
WISATA      = st.session_state.get("WISATA",      DEFAULT_WISATA)
DIST_MATRIX = st.session_state.get("DIST_MATRIX", np.array(DEFAULT_RAW_MATRIX, dtype=float))

all_nodes = list(range(1, len(WISATA)))

# ══════════════════════════════════════════════
# HEADER
# ══════════════════════════════════════════════
col_title, col_badge = st.columns([3, 1])
with col_title:
    st.markdown("# 🗺️ Optimasi Rute Wisata Surabaya")
    st.markdown(
        "Algoritma Genetika · **Roulette Wheel** · **Cycle Crossover** · **Inversion Mutation** · Open TSP"
    )
with col_badge:
    src = "📁 Data Upload" if st.session_state.get("data_src") == "upload" else "📦 Data Bawaan"
    st.info(src)

st.markdown("---")

# ══════════════════════════════════════════════
# JALANKAN GA
# ══════════════════════════════════════════════
if run_btn:
    with st.spinner("Menjalankan Algoritma Genetika…"):
        log, best_k, best_j = jalankan_ga(
            all_nodes, DIST_MATRIX, WISATA, pop_size, max_gen, pc, pm,
            seed=seed_val if use_seed else None,
        )
    st.session_state.update({
        "log": log, "best_k": best_k, "best_j": best_j,
        "snap": {"pop_size": pop_size, "max_gen": max_gen,
                 "pc": pc, "pm": pm,
                 "seed": seed_val if use_seed else "—"}
    })
    st.success(f"✅ Selesai! Jarak terbaik yang tercatat: **{best_j:.0f} menit** dalam {max_gen} generasi.")

# ══════════════════════════════════════════════
# TABS
# ══════════════════════════════════════════════
tab1, tab2, tab3 = st.tabs(["📍 Data Wisata", "🧬 Proses GA", "🏆 Hasil Terbaik"])

# ───────────────────────────────
# TAB 1 – DATA WISATA
# ───────────────────────────────
with tab1:
    st.markdown("### Daftar Tempat Wisata")

    df_w = pd.DataFrame([{
        "No": w["no"], "Variabel": w["var"],
        "Nama Tempat Wisata": w["nama"],
        "Kategori": w["kategori"],
        "Waktu (jam)": w["waktu"],
    } for w in WISATA])

    st.caption(
        "ℹ️ Kolom **Waktu (jam)** adalah waktu kunjungan/istirahat di tiap tempat dan "
        "**ikut dihitung langsung** dalam fungsi objektif GA (total waktu tempuh + total "
        "waktu kunjungan seluruh destinasi yang dipilih)."
    )

    col_tbl, col_viz = st.columns([2, 1])
    with col_tbl:
        def style_kat(val):
            c = KATEGORI_COLOR.get(val, "#94a3b8")
            return f"background-color:{c}18; color:{c}; font-weight:600;"
        st.dataframe(
            df_w.style.map(style_kat, subset=["Kategori"]),
            use_container_width=True, hide_index=True, height=480,
        )

    with col_viz:
        cats = df_w["Kategori"].value_counts().reset_index()
        cats.columns = ["Kategori", "Jumlah"]
        colors_pie = [KATEGORI_COLOR.get(k, "#aaa") for k in cats["Kategori"]]
        fig_pie = go.Figure(go.Pie(
            labels=cats["Kategori"], values=cats["Jumlah"],
            hole=.42, marker_colors=colors_pie,
            textinfo="label+value", showlegend=False,
        ))
        fig_pie.update_layout(margin=dict(t=20, b=10, l=0, r=0), height=260, paper_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig_pie, use_container_width=True)

        df_wkt = df_w.groupby("Kategori")["Waktu (jam)"].sum().reset_index()
        colors_bar = [KATEGORI_COLOR.get(k, "#aaa") for k in df_wkt["Kategori"]]
        fig_bar = go.Figure(go.Bar(
            x=df_wkt["Waktu (jam)"], y=df_wkt["Kategori"],
            orientation="h", marker_color=colors_bar,
            text=df_wkt["Waktu (jam)"], textposition="outside",
        ))
        fig_bar.update_layout(
            height=230, margin=dict(t=5, b=5, l=0, r=30),
            xaxis_title="Total Jam", yaxis_title="",
            plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
        )
        st.plotly_chart(fig_bar, use_container_width=True)

    st.markdown("### Matriks Jarak (menit)")
    node_labels = [f"x{w['no']}" for w in WISATA]
    df_mat_disp = pd.DataFrame(DIST_MATRIX.astype(float), index=node_labels, columns=node_labels)
    st.dataframe(
        df_mat_disp.style.format("{:.0f}").background_gradient(cmap="YlOrRd", axis=None),
        height=320, use_container_width=True,
    )

    with st.expander("📋 Panduan Format File Upload (.xlsx)"):
        st.markdown("""
**Sheet 1 — `Tabel Daftar Wisata`**

| No | Variabel | Nama Tempat Wisata | Kategori | Waktu Berwisata (jam, info) |
|----|----------|--------------------|----------|-----------------------|
| 1  | x1       | UNAIR Kampus C     | Titik Awal | 0 |
| 2  | x2       | Kenjeran Park      | Wisata Pantai | 4 |

- Baris pertama = **titik awal / depot** (tidak masuk rute GA).
- Kolom waktu hanya informatif; perhitungan GA memakai waktu kunjungan tetap dari sidebar.

**Sheet 2 — `Matriks`**
- Matriks **N×N** jarak (menit) semua titik termasuk depot.
- Baris/kolom header (nama node) otomatis terdeteksi.
- Nama sheet yang mengandung "Copy" otomatis diabaikan.
        """)

# ───────────────────────────────
# TAB 2 – PROSES GA
# ───────────────────────────────
with tab2:
    if "log" not in st.session_state:
        st.info("👈 Atur parameter di sidebar lalu klik **Jalankan GA**.")
        st.stop()

    log  = st.session_state["log"]
    snap = st.session_state["snap"]

    st.markdown("### 🔍 Detail Proses per Generasi")

    cols_p = st.columns(5)
    for col, (label, val) in zip(cols_p, [
        ("Pop Size", snap["pop_size"]),
        ("Max Generasi", snap["max_gen"]),
        ("Pc", f"{snap['pc']:.2f}"),
        ("Pm", f"{snap['pm']:.2f}"),
        ("Seed", snap["seed"]),
    ]):
        col.metric(label, val)

    st.markdown("---")

    if len(log) > 1:
        gen_idx = st.slider("Pilih Generasi:", 1, len(log), 1) - 1
    else:
        gen_idx = 0

    gen = log[gen_idx]

    c1, c2, c3 = st.columns(3)
    c1.metric("Generasi", gen["gen"])
    c2.metric("Terbaik Generasi Ini", f"{gen['elite_j']:.0f} mnt")
    c3.metric("Best Global s/d Sini", f"{gen['best_ever']:.0f} mnt")

    st.markdown(f"""<div class="step-box">
<span class="hl-yellow">Kromosom Terbaik Generasi {gen['gen']} (dicatat saja)</span> — Jarak: {gen['elite_j']:.0f} mnt<br>
{rute_str(gen['elite_k'], WISATA)}
</div>""", unsafe_allow_html=True)

    # ── Evaluasi & fitness populasi ──
    with st.expander("📊 1. Evaluasi & Fitness Populasi Saat Ini", expanded=False):
        n_pop = len(gen["f_list"])
        df_eval = pd.DataFrame({
            "Kromosom":  [f"K{i+1}" for i in range(n_pop)],
            "f(x) (mnt)": [round(v, 1) for v in gen["f_list"]],
            "fit(x) = max+min-f(x)": [round(v, 2) for v in gen["fit_list"]],
        })
        st.dataframe(df_eval, use_container_width=True, hide_index=True)
        st.caption("Rumus fitness sesuai BAB III: fit_k(x) = max f(x) + min f(x) − f_k(x)")

    # ── Seleksi calon induk (crossover & mutasi) ──
    with st.expander("🎯 2. Roulette Wheel — Calon Induk Crossover & Mutasi", expanded=False):
        col_a, col_b = st.columns(2)
        with col_a:
            st.markdown("**Calon Induk Crossover**")
            df_cc = pd.DataFrame({
                "Random ke-": list(range(1, len(gen["cand_cx_r"]) + 1)),
                "r": [round(r, 4) for r in gen["cand_cx_r"]],
                "Kromosom Terpilih": [f"K{i+1}" for i in gen["cand_cx_idx"]],
            })
            st.dataframe(df_cc, use_container_width=True, hide_index=True)
        with col_b:
            st.markdown("**Calon Induk Mutasi**")
            df_cm = pd.DataFrame({
                "Random ke-": list(range(1, len(gen["cand_mt_r"]) + 1)),
                "r": [round(r, 4) for r in gen["cand_mt_r"]],
                "Kromosom Terpilih": [f"K{i+1}" for i in gen["cand_mt_idx"]],
            })
            st.dataframe(df_cm, use_container_width=True, hide_index=True)

    # ── Uji probabilitas Pc / Pm ──
    with st.expander("✅ 3. Uji Probabilitas (r < Pc / r < Pm)", expanded=False):
        col_a, col_b = st.columns(2)
        with col_a:
            st.markdown(f"**Uji Crossover (Pc = {snap['pc']:.2f})**")
            df_tc = pd.DataFrame({
                "Calon": [f"K{i+1}" for i in gen["cand_cx_idx"]],
                "r": [round(r, 4) for r in gen["thr_cx_r"]],
                "Lolos (r<Pc)?": [
                    "✅" if gen["thr_cx_r"][i] < snap["pc"] else "❌"
                    for i in range(len(gen["thr_cx_r"]))
                ],
            })
            st.dataframe(df_tc, use_container_width=True, hide_index=True)
            st.markdown(f"Induk Crossover terpilih: **{', '.join(f'K{i+1}' for i in gen['induk_cx']) or '(tidak ada)'}**")
        with col_b:
            st.markdown(f"**Uji Mutasi (Pm = {snap['pm']:.2f})**")
            df_tm = pd.DataFrame({
                "Calon": [f"K{i+1}" for i in gen["cand_mt_idx"]],
                "r": [round(r, 4) for r in gen["thr_mt_r"]],
                "Lolos (r<Pm)?": [
                    "✅" if gen["thr_mt_r"][i] < snap["pm"] else "❌"
                    for i in range(len(gen["thr_mt_r"]))
                ],
            })
            st.dataframe(df_tm, use_container_width=True, hide_index=True)
            st.markdown(f"Induk Mutasi terpilih: **{', '.join(f'K{i+1}' for i in gen['induk_mt']) or '(tidak ada)'}**")

    # ── Cycle Crossover ──
    with st.expander(f"🔀 4. Cycle Crossover ({len(gen['pairs'])} pasangan)", expanded=False):
        if not gen["cx_details"]:
            st.info("Tidak ada induk crossover pada generasi ini.")
        for pi, d in enumerate(gen["cx_details"]):
            st.markdown(f"**Pasangan {pi+1}: K{d['i1']+1} × K{d['i2']+1}**")
            n_n = len(d["p1"])
            df_cx = pd.DataFrame({
                "Posisi":   [f"P{i+1}" for i in range(n_n)],
                "Induk 1":  [f"x{WISATA[n]['no']}" for n in d["p1"]],
                "Induk 2":  [f"x{WISATA[n]['no']}" for n in d["p2"]],
                "Anak 1":   [f"x{WISATA[n]['no']}" for n in d["c1"]],
                "Anak 2":   [f"x{WISATA[n]['no']}" for n in d["c2"]],
            })
            st.dataframe(df_cx, use_container_width=True, hide_index=True)
            st.caption(f"Jumlah siklus (cycle) terdeteksi: {len(d['cycles'])}")
            colA, colB = st.columns(2)
            with colA:
                st.markdown(f"""<div class="step-box">
<span class="hl-blue">Anak 1</span> — Jarak: {d['j_c1']:.0f} mnt<br>{rute_str(d['c1'], WISATA)}
</div>""", unsafe_allow_html=True)
            with colB:
                st.markdown(f"""<div class="step-box">
<span class="hl-green">Anak 2</span> — Jarak: {d['j_c2']:.0f} mnt<br>{rute_str(d['c2'], WISATA)}
</div>""", unsafe_allow_html=True)
            st.markdown("---")

    # ── Inversion Mutation ──
    with st.expander(f"🔄 5. Inversion Mutation ({len(gen['mt_details'])} individu)", expanded=False):
        if not gen["mt_details"]:
            st.info("Tidak ada induk mutasi pada generasi ini.")
        for mi, d in enumerate(gen["mt_details"]):
            b_s = [f"x{WISATA[n]['no']}" for n in d["base"]]
            a_s = [f"x{WISATA[n]['no']}" for n in d["hasil"]]
            seg_b = b_s[d["pi"]:d["pj"] + 1]
            seg_a = a_s[d["pi"]:d["pj"] + 1]
            st.markdown(f"""<div class="step-box">
<span class="hl-yellow">Mutasi {mi+1}</span> — dari K{d['i']+1}<br>
Posisi dibalik: {d['pi']+1}–{d['pj']+1}<br>
[{', '.join(seg_b)}] → [{', '.join(seg_a)}]<br>
Sebelum: {' '.join(b_s)}<br>
Sesudah: {' '.join(a_s)}<br>
Jarak: {d['j_base']:.0f} → <span class="hl-green">{d['j_hasil']:.0f}</span> mnt
</div>""", unsafe_allow_html=True)

    # ── Evaluasi pool & seleksi generasi baru ──
    with st.expander("🧮 6. Evaluasi Pool (Anak + Mutasi) & Roulette Wheel Generasi Baru", expanded=False):
        n_pool = len(gen["pool"])
        labels_pool = [f"Anak{i+1}" if i < len(gen["cx_details"]) * 2 else f"Mutasi{i - len(gen['cx_details'])*2 + 1}"
                       for i in range(n_pool)]
        df_pool = pd.DataFrame({
            "Individu": labels_pool,
            "f(x) (mnt)": [round(v, 1) for v in gen["pool_f"]],
            "fit(x)": [round(v, 2) for v in gen["pool_fit"]],
        })
        st.dataframe(df_pool, use_container_width=True, hide_index=True)

        st.markdown("**Seleksi Roulette Wheel untuk Populasi Generasi Berikutnya**")
        df_sel = pd.DataFrame({
            "Random ke-": list(range(1, len(gen["sel_r"]) + 1)),
            "r": [round(r, 4) for r in gen["sel_r"]],
            "Individu Terpilih": [labels_pool[i] for i in gen["sel_idx"]],
        })
        st.dataframe(df_sel, use_container_width=True, hide_index=True)

# ───────────────────────────────
# TAB 3 – HASIL TERBAIK
# ───────────────────────────────
with tab3:
    if "best_k" not in st.session_state:
        st.info("👈 Jalankan GA terlebih dahulu.")
        st.stop()

    best_k = st.session_state["best_k"]
    best_j = st.session_state["best_j"]
    snap   = st.session_state["snap"]

    rute_full   = [0] + best_k
    total_dest  = len(best_k)
    total_waktu = sum(WISATA[n]["waktu"] for n in best_k)

    st.markdown("### 🏆 Rute Terbaik yang Ditemukan")
    st.markdown(f"""
    <div class="kpi-row">
      <div class="kpi">
        <div class="label">Total Waktu (Jarak + Kunjungan)</div>
        <div class="value">{best_j:.0f}</div>
        <div class="sub">menit</div>
      </div>
      <div class="kpi">
        <div class="label">Jumlah Destinasi</div>
        <div class="value">{total_dest}</div>
        <div class="sub">tempat wisata</div>
      </div>
      <div class="kpi">
        <div class="label">Total Waktu Berwisata</div>
        <div class="value">{total_waktu:.1f}</div>
        <div class="sub">jam</div>
      </div>
      <div class="kpi">
        <div class="label">Generasi</div>
        <div class="value">{snap['max_gen']}</div>
        <div class="sub">iterasi GA</div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("#### 📍 Urutan Rute Optimal")
    pills_html = '<span class="route-pill depot">🏫 x1 · UNAIR</span><span class="arrow">→</span>'
    for i, n in enumerate(best_k):
        w = WISATA[n]
        pills_html += f'<span class="route-pill">{w["var"]} · {w["nama"]}</span>'
        if i < len(best_k) - 1:
            pills_html += '<span class="arrow">→</span>'
    st.markdown(pills_html, unsafe_allow_html=True)

    st.markdown("#### 📋 Tabel Detail Rute")
    rute_detail = []
    for i, n in enumerate(rute_full):
        jarak_ke = DIST_MATRIX[rute_full[i-1]][n] if i > 0 else 0
        rute_detail.append({
            "Urutan":                      i,
            "Variabel":                    WISATA[n]["var"],
            "Nama Tempat":                 WISATA[n]["nama"],
            "Kategori":                    WISATA[n]["kategori"],
            "Waktu Kunjungan (jam)":       WISATA[n]["waktu"] if i > 0 else 0,
            "Jarak dari Sebelumnya (mnt)": int(jarak_ke) if i > 0 else "—",
        })
    df_rute = pd.DataFrame(rute_detail)
    st.dataframe(df_rute, use_container_width=True, hide_index=True)

    st.markdown("#### 📊 Jarak Antar Titik dalam Rute Optimal")
    labels_e, jarak_e = [], []
    for i in range(1, len(rute_full)):
        fr, to = rute_full[i-1], rute_full[i]
        labels_e.append(f"{WISATA[fr]['var']}→{WISATA[to]['var']}")
        jarak_e.append(DIST_MATRIX[fr][to])

    max_j, min_j = max(jarak_e), min(jarak_e)
    colors_e_list = [
        "#ef4444" if j == max_j else ("#22c55e" if j == min_j else "#3b82f6")
        for j in jarak_e
    ]

    fig_b = go.Figure(go.Bar(
        x=labels_e, y=jarak_e, marker_color=colors_e_list,
        text=[f"{int(j)} mnt" for j in jarak_e], textposition="outside",
    ))
    fig_b.update_layout(
        xaxis_title="Segmen Rute", yaxis_title="Jarak (menit)",
        height=360, plot_bgcolor="white", paper_bgcolor="white", xaxis_tickangle=-45,
    )
    fig_b.update_yaxes(gridcolor="#f1f5f9")
    st.plotly_chart(fig_b, use_container_width=True)
    st.caption("🔴 Segmen terpanjang · 🟢 Segmen terpendek · 🔵 Lainnya")

    st.markdown("#### 📈 Konvergensi GA")
    log = st.session_state["log"]
    gens      = [g["gen"] for g in log]
    best_evs  = [g["best_ever"] for g in log]
    elite_gs  = [g["elite_j"] for g in log]
    avgs      = [g["avg"] for g in log]

    fig_cv = go.Figure()
    fig_cv.add_trace(go.Scatter(x=gens, y=avgs, mode="lines", name="Rata-rata Populasi",
                                 line=dict(color="#94a3b8", width=1.5, dash="dot")))
    fig_cv.add_trace(go.Scatter(x=gens, y=elite_gs, mode="lines", name="Terbaik per Generasi",
                                 line=dict(color="#3b82f6", width=2)))
    fig_cv.add_trace(go.Scatter(x=gens, y=best_evs, mode="lines+markers", name="Best Global",
                                 line=dict(color="#ef4444", width=2.5), marker=dict(size=4)))
    fig_cv.update_layout(
        xaxis_title="Generasi", yaxis_title="Waktu (menit)",
        height=380, hovermode="x unified",
        legend=dict(orientation="h", yanchor="bottom", y=1.02),
        plot_bgcolor="white", paper_bgcolor="white",
    )
    fig_cv.update_xaxes(gridcolor="#f1f5f9")
    fig_cv.update_yaxes(gridcolor="#f1f5f9")
    st.plotly_chart(fig_cv, use_container_width=True)
