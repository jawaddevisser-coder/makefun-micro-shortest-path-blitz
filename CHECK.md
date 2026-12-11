# CHECK.md — Verifikasi Lokal Shortest Path Blitz

Entry: `shortest-path-blitz` (slug `u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6`)
Solver: `main.py`, Python 3 stdlib saja, tanpa dependensi.
Tanggal verifikasi: 11 Des 2026. Lingkungan: Python 3.12.3, VM lokal.

## Cara menjalankan

`main.py` membaca SATU case dari `/input/<id>.in` dan menulis jawaban ke
`/output/<id>.out` (satu bilangan bulat eksak per query, `-1` bila tidak
terjangkau). Jalankan langsung:

```bash
python3 main.py
```

Tidak ada argumen, tidak ada file konfigurasi, tidak ada dependensi
eksternal.

Format input: baris pertama `N M Q`, lalu `M` baris edge `u v w`
(0-based, berarah, bobot bilangan bulat 0..10^12), lalu `Q` baris query
`s t`. Output: `Q` baris sesuai urutan query.

## Yang dites

### 1. Smoke test manual (1 case, dikerjakan tangan)

Graf 4 node, 5 edge, 4 query — mencakup jalur terpendek multi-hop,
query tak terjangkau, dan `s == t`:

```
Input:
4 5 4
0 1 2
0 2 5
1 2 1
1 3 4
2 3 1
0 3
0 2
3 0
1 1

Output (didapat):  4, 3, -1, 0
Output (diharapkan): 4, 3, -1, 0   -> COCOK
```

### 2. Fuzz vs referensi independen (60 kasus acak + 5 edge case)

Harness fuzz (`/tmp/spb_fuzz.py`, seed `20261211`) membangkitkan kasus
acak dan membandingkan output `main.py` dengan Dijkstra referensi
per-query (`heapq`, implementasi terpisah di harness). Setiap kasus
dijalankan lewat `python3 main.py` yang sesungguhnya dengan file
`/input/<id>.in` -> `/output/<id>.out`.

- 20 kasus rezim `maxw == 0` (jalur reachability/DFS) — N 1..60, M 0..200,
  Q 0..40, ~30% query duplikat.
- 20 kasus rezim `1 <= maxw <= 2` (jalur Dial's bucket queue) — bobot
  0..2, parameter sama.
- 20 kasus rezim `maxw > 2` (jalur `heapq` Dijkstra) — bobot 0..10^12,
  plus 1..3 edge per kasus yang sengaja diberi bobot > 2^53
  (sampai 10^18) untuk menguji jawaban bilangan bulat eksak.
- 5 edge case deterministik: graf kosong (M = 0), satu node dengan
  self-loop, edge paralel (9 / 3 / 7 — yang teringan harus menang),
  rantai bobot 2^60 per edge (jawaban 3 * 2^60, jauh di atas 2^53),
  dan siklus bobot-0.

Hasil: **65/65 kasus IDENTIK dengan referensi, 0 mismatch, exit code 0
semua.** Fuzz mencakup query duplikat, `s == t`, target tak terjangkau,
edge paralel, dan self-loop.

### 3. Perf smoke skala sedang (1 case)

Graf sintetis 12.000 node / 35.000 edge bobot 0..2 (jalur Dial), 500
query acak, seed 7:

- Waktu: **2,16 dtk** (wall, termasuk startup Python + parsing).
- Exit code 0, tepat 500 baris jawaban di `/output/perf.out`.

Angka ini hanya sanity check lokal, bukan klaim peringkat — skor akhir
ditentukan waktu CPU grader di hidden test.

## Yang TIDAK dites di sini

- Hidden test grader (format persis, batas N/M/Q maksimum, dan pola
  test "many sources" / "repeated pairs" dari STRATEGY.md) — hanya
  bisa dipastikan lewat submit + grading server.
- Perilaku bila `/input` berisi lebih dari satu file (grader mengirim
  satu case per run, sesuai spesifikasi).

## Kesimpulan

Solver lolos semua verifikasi lokal: jawaban eksak dan identik dengan
referensi independen pada 65 kasus (termasuk ketiga jalur bobot dan
bobot > 2^53), dan menyelesaikan graf 12k node / 35k edge dalam ~2 dtk
di VM lokal.
