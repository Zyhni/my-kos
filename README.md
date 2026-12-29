# My Kos

Landing page 3D interaktif untuk My Kos, kos-kosan fiktif tiga lantai. Bangunan, kamar, dan perabotnya dimodelkan dan dirender realistis di Blender (Cycles). Gambarnya mengikuti guliran halaman: dinding depan terbuka, lalu kamera masuk ke salah satu kamar.

**[Buka demo langsung](https://zyhni.github.io/my-kos/)**

[![Film pembuka My Kos](pratinjau/film.gif)](https://zyhni.github.io/my-kos/)

| | |
|---|---|
| ![Halaman pembuka](pratinjau/hero.jpg) | ![Suasana kamar saat pesta](pratinjau/lampu.jpg) |
| ![Penata kamar 3D](pratinjau/tata.jpg) | ![Pilih kamar dari jendelanya](pratinjau/pilih.jpg) |

## Menjalankan

Tidak ada proses build. Jalankan server statis dari folder ini, lalu buka `http://localhost:8000`.

```sh
python3 -m http.server 8000
```

Membuka `index.html` langsung dari folder tidak akan berfungsi, karena browser memblokir pemuatan film dan modelnya.

## Struktur

| Berkas | Isi |
|---|---|
| `index.html`, `gaya.css` | Halaman dan gaya |
| `film.js`, `film/` | Pemutar film dan gambarnya, dikemas dalam 10 berkas JSON |
| `lampu.js`, `lampu/` | Kamar dengan cahaya yang bisa diatur |
| `tata.js`, `tata/` | Penata kamar 3D dan model perabotnya |
| `main.js`, `foto/` | Pilih kamar, gerbang, pesan survei, Oyen, dan foto kamar |
| `vendor/` | three.js dan huruf Overpass |
| `blender/` | Skrip Python untuk Blender (`bpy`). Disimpan sebagai catatan proses: jalur foldernya perlu disesuaikan, dan aset mentahnya tidak disertakan |
