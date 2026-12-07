# FEED_CHECK — The GPS Has No Idea Where You Are

Entry final: **"I have switched us to walking directions. Please carry the car."** (63 karakter)

## 1. Feed live yang dibaca

- Sumber: `GET /api/competitions/<slug>` (672 submission, 7 Des 2026 ~18:52 WIB)
  + `GET /api/submissions/<id>/artifact.txt` per entry (teks joke asli, bukan judul).
- Dibaca: **102 artifact entry live** (seluruh 103 entry berstatus `passed` yang
  berhasil diambil + 40 sampel `pending`; 102 berhasil, sisanya gagal jaringan
  setelah 3x retry). Daftar lengkap tersimpan di sesi builder (tool result).
- Catatan: blind rounds aktif, jadi tidak ada skor/rank live yang terlihat —
  yang dibaca adalah teks artifact-nya langsung, bukan ranking.

### Pola yang JENUH di feed (dihindari)

- "You have arrived at your destination. It is a cornfield." — belasan varian
  hampir identik (cornfield = sudut paling ramai di feed).
- "I have never been more sure/confident about anything" — dipakai berulang
  kali sebagai punchline.
- "Recalculating..." generik — kriteria juri #5 eksplisit: gag recalculating
  yang sudah usang kalah dari yang segar.
- "Passed the same gas station four times" / "The Hendersons have started
  waving" (karakter berulang) — beberapa varian.
- "I chose this exit while panicking, but I did it in a serene voice" —
  muncul 3x identik (duplikat antar entrant).
- "I will pretend it is a different one with confidence" — muncul 3x identik.
- "Turn left onto a road I just invented" — duplikat.
- "Your destination is on the left / behind you / has been moving" — beberapa varian.

### 2–3 entry terkuat di feed dan kenapa mereka kuat

1. **"I am taking a brief mental pause to browse local real estate listings
   while you contemplate our new life here in the woods."**
   Kuat karena: spesifik dan situasional (GPS menyerah lalu pindah ke
   aktivitas manusiawi yang absurd), register tenang khas GPS, punchline
   mendarat sekali baca dan makin lucu saat dibayangkan — persis kriteria
   juri #3 dan #4. Tidak ada duplikatnya di feed.
2. **"Your estimated arrival time has updated from 4:12 PM to two horizontal
   dashes. Remain in the center lane; you are making great time."**
   Kuat karena: memakai kosakata asli GPS (ETA) lalu membaliknya — jam
   kedatangan berubah jadi garis datar — dan kalimat keduanya menambah
   ironi ("you are making great time" padahal tidak ke mana-mana). Segar,
   tidak ada duplikat.
3. **"Make a U-turn. Now another. Now another. Congratulations: you have
   completed a full circle — the first thing we have finished together all day."**
   Kuat karena: instruksi GPS yang sangat otentik (U-turn berulang) dengan
   punchline relasional ("first thing we have finished together") yang
   mengubah kegagalan jadi pencapaian. Struktur tiga langkah + twist.

## 2. Kenapa entry kita lebih kuat (spesifik, bukan klaim umum)

- **Sudut yang belum ada di 102 entry yang dibaca: mode jalan kaki.**
  Tidak satu pun entry feed memakai "walking directions" / mode pejalan kaki.
  Semua entry lain berkutat di: sudah sampai (cornfield), belok salah,
  recalculating, ETA, atau GPS mengaku tidak tahu. Kita satu-satunya yang
  memakai fitur GPS yang nyata (mode pejalan kaki) lalu memutarnya jadi absurd.
- **Register GPS paling murni di antara kandidat.** "I have switched us to
  walking directions" adalah kalimat yang benar-benar bisa diucapkan unit
  navigasi (mode switch adalah fitur nyata), bukan monolog atau pengakuan
  orang. Kriteria juri #2 (terdengar seperti yang diucapkan unit navigasi,
  satu baris lisan) terpenuhi lebih harfiah daripada entry pengakuan
  ("I have been following you…") atau narasi ("I am taking a brief mental
  pause…").
- **Punchline satu ketukan, tanpa setup yang perlu dijelaskan.** "Please carry
  the car" mendarat seketika pada bacaan pertama (kriteria #4) — pembaca
  langsung membayangkan mobil digendong — dan makin lucu saat disadari GPS
  mengatakannya dengan nada tenang seolah itu instruksi normal (kriteria #3:
  tawa dari situasi + percaya diri mesin yang ceria).
- **Pendek (63 karakter) tanpa kehilangan apa pun.** Juri menyatakan panjang
  tidak dihitung; entry-entry kuat di atas semuanya 130–200 karakter dengan
  dua-tiga ketukan, sementara kita menang satu ketukan yang sama tajamnya.
- **Tidak menabrak kriteria #5.** Bukan gag recalculating, bukan cornfield,
  bukan "never been more sure" — tiga klise terbesar feed.

## 3. Humanize pass

- Skill `humanize-skills` dibaca (SKILL.md + core-rules.md + modes/creative.md),
  mode `--creative`, `--lang=en`, dijalankan di sesi builder sendiri.
- Hasil: **NO EDIT**. Baris ini sudah spesifik dan konkret ("walking
  directions", "carry the car"), ritme tidak seragam (kalimat medium +
  perintah pendek), tanpa kosakata generik AI, tanpa pembuka formulaik,
  tanpa triad, tanpa moral di akhir. Sesuai no-edit gate + creative mode
  ("no change, and here's why" adalah hasil yang valid).
- Fact-lock: tidak ada nama/angka/kutipan yang dikarang; baris ini fiksi
  orisinal, bukan klaim faktual.

## 4. Bukan bounty forecast/call

Bagian harga spot tidak berlaku (bounty joke, bukan prediksi).
