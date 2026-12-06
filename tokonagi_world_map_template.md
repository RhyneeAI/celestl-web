# Template Map World Mode — Tokonagi (`▓`) — 70 Steps (Chapter 1)

Dokumen ini adalah template untuk menyusun 70 step (`position 0` s/d `69`) map World Mode pembuka **`tokonagi`** di **Chapter 1**. Setelah Anda isi tabel di bawah, file ini akan otomatis dikonversi menjadi JSON resmi di `ArcaeaServerFork/database/map/`.

---

## Keterangan Singkat Kolom & Pengaturan Map

### A. Pengaturan Root Map
| Field | Nilai Default | Keterangan |
| :--- | :--- | :--- |
| `map_id` | `chapter1_tokonagi` | ID unik map (boleh diubah) |
| `chapter` | `1` | Posisi di World Mode **Chapter 1** |
| `step_count` | `70` | Total step (`position 0` s/d `69`) |
| `stamina_cost` | `2` | Biaya stamina per play (`1` atau `2`) |
| `is_legacy` | `false` | `false` = World modern, `true` = Legacy |
| `coordinate` | `0,0` | Posisi titik map di Chapter 1 |
| `trigger_unlock` | `auto_after_reward` | Begitu tile ke-70 (`pos 69`) memberi reward `tokonagi`, langsung memicu **Unlock / Opening Scene** (`video.mp4` + `video_audio.ogg`) → Popup Pilih Difficulty → Gameplay + BGA |

### B. Penjelasan Kolom Tabel Step
1. **`Pos`**: Urutan tile (`0` s/d `69` = total 70 step). Jangan diubah.
2. **`Capture`**: Jumlah step/jarak HP untuk melewati ubin ini (angka positif mis. `5`, `8`, `12`; khusus tile terakhir `Pos 69` wajib `0`).
3. **`Step Type`**: Kosongkan (`-`) untuk tile normal, atau isi salah satu / kombinasi (pisahkan koma):
   - `plusstamina` — Tile bonus +Stamina
   - `speedlimit` — Tile batas kecepatan note (Speed Restriction)
   - `randomsong` — Tile acak lagu
   - `wall_impossible` — Tembok penghalang (jika butuh barrier khusus)
4. **`Extra Value`**: Isi angka bila `Step Type` memakai nilai:
   - Jika `plusstamina` → jumlah stamina (mis. `2`, `4`, `6`)
   - Jika `speedlimit` → batas max note speed $\times 10$ (mis. `35` = Speed 3.5, `20` = Speed 2.0)
   - Selain itu biarkan `-`
5. **`Restrict Type`**: Jenis pembatasan lagu pada tile (opsional, `-` bila bebas):
   - `song_id` — Kunci ke 1 lagu atau daftar lagu tertentu
   - `pack_id` — Kunci ke lagu dalam 1 pack tertentu
6. **`Restrict ID / IDs`**:
   - Jika `song_id` → tulis `id` lagu (atau pisahkan koma untuk beberapa pilihan lagu, mis. `fractureray,grievouslady`)
   - Jika `pack_id` → tulis `id` pack (mis. `base`, `kurumi`, `sdvx`, `phigros`)
7. **`Restrict Diff`**: Kunci difficulty opsional (`-` = bebas, `0`=PST, `1`=PRS, `2`=FTR, `3`=BYD, `4`=ETR).
8. **`Items (Reward)`**: Hadiah jika mendarat/melewati tile (pisahkan `;` jika lebih dari 1, atau `-` bila kosong):
   - `fragment:100` / `memory:50` / `core:core_hollow:1` / `world_song:tokonagi`

---

## Tabel 70 Step (`Pos 0` – `Pos 69`)

| Step | Pos | Capture | Step Type | Extra Value | Restrict Type | Restrict ID / IDs | Restrict Diff | Items (Reward) | Catatan |
| :---: | :---: | :---: | :--- | :---: | :--- | :--- | :---: | :--- | :--- |
| 1 | 0 | 25 | - | - | - | - | 3 | - | Start tile |
| 2 | 1 | 1 | - | - | - | - | - | fragment:30 |  |
| 3 | 2 | 1 | - | - | - | - | - | - |  |
| 4 | 3 | 0 | - | - | - | - | - | - |  |
| 5 | 4 | 0 | - | - | - | - | 3 | - |  |
| 6 | 5 | 1 | - | - | - | - | - | - |  |
| 7 | 6 | 0 | randomsong | - | song_id | amenohoakarinomikoto, odysseia, rabbitintheblackroom, hollow, codeleviathan, latentduality | - | - |  |
| 8 | 7 | 1 | - | - | - | - | - | fragment:50 |  |
| 9 | 8 | 1 | - | - | - | - | - | - |  |
| 10 | 9 | 30 | - | - | - | - | 3 | - |  |
| 11 | 10 | 2 | - | - | - | - | - | - |  |
| 12 | 11 | 2 | plusstamina | 2 | - | - | - | - |  |
| 13 | 12 | 1 | - | - | - | - | - | - |  |
| 14 | 13 | 4 | - | - | song_id | amenohoakarinomikoto, odysseia, rabbitintheblackroom, xhronoxapsule, aegleseeker, synthesis_ext | - | - |  |
| 15 | 14 | 35 | - | - | - | - | 3 | - |  |
| 16 | 15 | 3 | - | - | - | - | - | core:core_generic:1 |  |
| 17 | 16 | 0 | - | - | - | - | - | - |  |
| 18 | 17 | 2 | speedlimit | 35 | - | - | - | - |  |
| 19 | 18 | 6 | - | - | - | - | - | - |  |
| 20 | 19 | 40 | - | - | - | - | 3 | - |  |
| 21 | 20 | 0 | randomsong | - | song_id | amenohoakarinomikoto, odysseia, rabbitintheblackroom, xhronoxapsule, aegleseeker, synthesis_ext, parvorbital, amara, hollow, codeleviathan, latentduality | - | - |  |
| 22 | 21 | 1 | - | - | - | - | - | - |  |
| 23 | 22 | 4 | - | - | - | - | - | - |  |
| 24 | 23 | 0 | - | - | - | - | - | fragment:75 |  |
| 25 | 24 | 45 | - | - | - | - | 3 | - |  |
| 26 | 25 | 5 | plusstamina | 3 | - | - | - | - |  |
| 27 | 26 | 9 | - | - | - | - | - | - |  |
| 28 | 27 | 14 | - | - | song_id | amenohoakarinomikoto, odysseia, rabbitintheblackroom, xhronoxapsule, aegleseeker, synthesis_ext, parvorbital, amara, observatory, abyssalduality | - | - |  |
| 29 | 28 | 2 | - | - | - | - | - | - |  |
| 30 | 29 | 50 | - | - | - | - | 3 | - |  |
| 31 | 30 | 14 | - | - | - | - | - | - |  |
| 32 | 31 | 18 | plusstamina | 1 | - | - | - | - |  |
| 33 | 32 | 8 | speedlimit | 40 | - | - | - | - |  |
| 34 | 33 | 22 | - | - | - | - | - | - |  |
| 35 | 34 | 55 | randomsong | - | song_id | amenohoakarinomikoto, odysseia, rabbitintheblackroom, xhronoxapsule, aegleseeker, synthesis_ext, parvorbital, amara, observatory, abyssalduality, finorza, abyssgazer, codeleviathan, latentduality | 3 | - |  |
| 36 | 35 | 17 | - | - | - | - | - | - |  |
| 37 | 36 | 2 | - | - | - | - | - | - |  |
| 38 | 37 | 31 | - | - | - | - | - | - |  |
| 39 | 38 | 37 | - | - | - | - | - | - |  |
| 40 | 39 | 60 | - | - | - | - | 3 | - |  |
| 41 | 40 | 36 | - | - | - | - | - | fragment:100 |  |
| 42 | 41 | 5 | - | - | song_id | amenohoakarinomikoto, odysseia, rabbitintheblackroom, xhronoxapsule, aegleseeker, synthesis_ext, parvorbital, amara, observatory, abyssalduality, finorza, abyssgazer, hypermemories, avantgarde | - | - |  |
| 43 | 42 | 1 | - | - | - | - | - | - |  |
| 44 | 43 | 42 | plusstamina | 3 | - | - | - | - |  |
| 45 | 44 | 65 | - | - | - | - | 3 | - |  |
| 46 | 45 | 31 | - | - | - | - | - | - |  |
| 47 | 46 | 0 | - | - | - | - | - | - |  |
| 48 | 47 | 41 | - | - | - | - | - | core:core_generic:1 |  |
| 49 | 48 | 58 | randomsong | - | song_id | amenohoakarinomikoto, odysseia, rabbitintheblackroom, xhronoxapsule, aegleseeker, synthesis_ext, parvorbital, amara, observatory, abyssalduality, finorza, abyssgazer, hypermemories, avantgarde, opia, rei, hollow, codeleviathan, latentduality | - | - |  |
| 50 | 49 | 70 | - | - | - | - | 3 | - |  |
| 51 | 50 | 2 | - | - | - | - | - | - |  |
| 52 | 51 | 12 | speedlimit | 45 | - | - | - | - |  |
| 53 | 52 | 25 | - | - | - | - | - | - |  |
| 54 | 53 | 3 | - | - | - | - | - | - |  |
| 55 | 54 | 75 | - | - | - | - | 3 | - |  |
| 56 | 55 | 34 | - | - | song_id | amenohoakarinomikoto, odysseia, rabbitintheblackroom, xhronoxapsule, aegleseeker, synthesis_ext, parvorbital, amara, observatory, abyssalduality, finorza, abyssgazer, hypermemories, avantgarde, opia, rei, somioncernullset, suhouteni | - | - |  |
| 57 | 56 | 28 | plusstamina | 1 | - | - | - | - |  |
| 58 | 57 | 44 | - | - | - | - | - | - |  |
| 59 | 58 | 59 | - | - | - | - | - | - |  |
| 60 | 59 | 80 | - | - | - | - | 3 | - |  |
| 61 | 60 | 3 | plusstamina | 4 | - | - | - | - |  |
| 62 | 61 | 44 | - | - | - | - | - | - |  |
| 63 | 62 | 71 | - | - | pack_id | kurumi, yue | 3,4 | fragment:150 |  |
| 64 | 63 | 30 | - | - | - | - | - | - |  |
| 65 | 64 | 85 | randomsong | - | song_id | parvorbital, hate, unsanmusho, surtrswish, thrinospygmalion, rtx20000, avenoir, anu, amara, rendajoceky, armageddon, symphonyop1chaos, codeleviathan, latentduality | 3 | - |  |
| 66 | 65 | 90 | - | - | song_id | parvorbital, hate, unsanmusho, surtrswish, thrinospygmalion, rtx20000, avenoir, anu, amara, codeleviathan, latentduality | 3 | - |  |
| 67 | 66 | 95 | - | - | song_id | parvorbital, hate, unsanmusho, surtrswish, thrinospygmalion, rtx20000, avenoir, anu, amara, codeleviathan, latentduality | 3 | - |  |
| 68 | 67 | 1 | - | - | song_id | rei, hate, millionpp, finorza, calamitytempest, apocalypserebellion, rinka, suhouteni, hollow, codeleviathan, latentduality, ordirehv, chronomia | - | - |  |
| 69 | 68 | 1 | - | - | song_id | hivemindrmx, ifirmx, ignotusafterburn, lfdyrmx, mismal, overdead, redandblueandgreen, singularityvvvip, unknownrmx, hollow, codeleviathan, latentduality, ordirehv, chronomia | - | - | All 9 April Fools charts |
| 70 | 69 | 0 | - | - | - | - | - | `world_song:tokonagi` | Finish → auto-trigger unlock scene `tokonagi` |
