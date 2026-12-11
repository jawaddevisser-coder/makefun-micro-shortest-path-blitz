# Strategi: Shortest Path Blitz

## Masalah
Satu case per run: graf berarah jarang (N ≤ 25.000, M ≤ 60.000, bobot
bilangan bulat 0..10^12), Q ≤ 50.000 query (s, t). Jawab jarak terpendek
eksak (bilangan bulat Python, bisa > 2^53) atau -1. Skor = waktu CPU
terkecil di antara entry yang lolos semua hidden test; 9 tercepat masuk
heat final. Program dibaca dari `/input/<id>.in`, menulis ke
`/output/<id>.out`.

## Desain (main.py, stdlib saja)
1. **Parsing cepat**: `list(map(int, data.split()))` sekali jalan, lalu
   indeks manual — tanpa `splitlines` / regex / per-baris `input()`.
2. **Satu Dijkstra per sumber berbeda, bukan per query.** Query
   dikelompokkan per sumber; pasangan (s, t) duplikat dijawab sekali.
   `s == t` langsung 0 tanpa pencarian.
3. **Berhenti dini**: pencarian satu sumber berhenti begitu semua target
   sumber itu sudah di-pop dari heap (jarak final). Ini krusial untuk
   test "many sources" (291 sumber, graf kecil-kecil) dan
   "repeated pairs" (50.000 query, 25 pasangan, 6 sumber).
4. **Stamp array, bukan alokasi per sumber**: `dist` / `seen` / `tmark`
   dialokasi sekali seukuran N; tiap sumber hanya menaikkan nomor
   penanda. Menghindari O(N) clearing per sumber (aturan menyebut ini
   sebagai jebakan lambat).
5. **Tiga jalur sesuai bobot maksimum** (dihitung saat parsing):
   - `maxw == 0`: semua jarak 0 — cukup DFS reachability per sumber.
   - `1 <= maxw <= 2`: **Dial's algorithm** — bucket queue berindeks
     jarak eksak (dict jarak -> list node), ekstraksi menaik
     monoton sehingga tiap pop bersifat final seperti Dijkstra, tapi
     push/pop O(1) tanpa heap. Jarak maks ≤ 2(N-1) sehingga sapuan
     bucket pendek. Terukur ~2,3x lebih cepat dari heapq pada graf
     sintetis 12k node / 35k edge bobot 0-2 — ini test "many ties".
   - Selain itu: Dijkstra + `heapq` klasik (push/pop di-bind lokal),
     lazy deletion (`d != dist[u]`).
6. **Tidak ada jalan pintas lain**: semua edge paralel dipertahankan
   (hanya yang teringan yang menang secara alami), bobot 0 tidak
   dibuang, graf tetap berarah, jawaban memakai bilangan bulat eksak
   (tanpa float), output `Q` baris sesuai urutan query.

## Yang sengaja TIDAK dilakukan
- Dijkstra dua arah: merugikan bila satu sumber punya ribuan target.
- Dedup edge per (u, v) via dict: biaya bangun dict > hemat heap pada
  graf jarang ini.
- Precompute semua pasangan: reach total dibatasi 160.000, tapi jumlah
  sumber berbeda bisa 458 — per-sumber dengan berhenti dini sudah
  optimal untuk pola test ini.
