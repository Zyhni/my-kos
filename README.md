# My Kos

Landing page 3D interaktif untuk My Kos, kos-kosan fiktif tiga lantai. Bangunan, kamar, dan perabotnya dimodelkan dan dirender realistis di Blender (Cycles). Gambarnya mengikuti guliran halaman: dinding depan terbuka, lalu kamera masuk ke salah satu kamar.

**[Buka demo langsung](https://zyhni.github.io/my-kos/)**

[![Film pembuka My Kos](pratinjau/film.gif)](https://zyhni.github.io/my-kos/)

| | |
|---|---|
| ![Halaman pembuka](pratinjau/hero.jpg) | ![Suasana kamar saat pesta](pratinjau/lampu.jpg) |
| ![Penata kamar 3D](pratinjau/tata.jpg) | ![Pilih kamar dari jendelanya](pratinjau/pilih.jpg) |

## Yang bisa dimainkan

- **Film yang mengikuti guliran.** Sore berganti malam, dinding depan terbuka, kamera masuk ke kamar. Ada 240 gambar.
- **Suasana kamar.** Lima lampu bisa dinyalakan satu per satu, jamnya bisa digeser, hujannya bisa diturunkan. Tiap sumber cahaya dirender terpisah, lalu dijumlahkan di shader WebGL.
- **Penata kamar 3D.** Geser, putar, warnai, tambah, dan buang perabot. Perabot yang bertabrakan ditolak, dan harga sewanya ikut berubah (three.js).
- **Pilih kamar.** Ketuk jendela bangunan untuk menyalakan lampu dan melihat isi kamar.
- **Jam pulang.** Geser jamnya dari petang sampai pagi, dan foto gerbangnya ikut berganti.
- **Pesan survei.** Isian jadwal langsung menjadi pesan siap kirim.
- **Cari Oyen.** Seekor kucing oren bersembunyi di lima tempat.
- **Tampilan HP dan mode tanpa gerak** untuk pengunjung yang mengaktifkan `prefers-reduced-motion`.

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

## Kredit

- Sebagian perabot, tanaman, tekstur, dan cahaya langit: [Poly Haven](https://polyhaven.com), CC0. Bangunan, selimut, bantal, dan Oyen dibuat dengan skrip di folder `blender/`.
- [three.js](https://threejs.org), lisensi MIT.
- Huruf [Overpass](https://github.com/RedHatOfficial/Overpass), SIL Open Font License.

My Kos adalah merek konsep. Harga, nomor kamar, aturan, dan ketersediaannya hanya contoh.
