# analisis-ketimpangan-sekolah

Analisis ketimpangan pendidikan kabupaten/kota: dekomposisi indeks Theil (antar vs dalam provinsi), klasterisasi KMeans, dan dashboard Plotly.

## Struktur Proyek

```
analisis-ketimpangan-sekolah/
├── .gitignore
├── requirements.txt
├── data/
│   ├── dapodik_summary.csv
├── src/
│   ├── cluster_regions.py
│   ├── dashboard.py
│   ├── theil_index.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/theil_index.py
python src/cluster_regions.py
python src/dashboard.py
```

Dashboard tersimpan di `dashboard_pendidikan.html`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT
