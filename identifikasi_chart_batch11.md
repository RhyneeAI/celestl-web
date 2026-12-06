# Identifikasi & Audit Teknis Chart Batch 11 (`/home/luhung/Documents/Chart/1batch11`)

> **Status Dokumen:** **SUDAH DI-IMPORT (`v2.2.0`)** melalui [execute_import_batch11.py](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tools/execute_import_batch11.py) & diaudit bersih (`celest-audit --fix` `[PASSED]`, **`543` lagu**, **`775` rated charts**, **`0` BG missing**, APK **`arcelest_2.2.0_release.apk`**).
> **Total Isi Direktori:** **19 arsip `.arcpkg`** + **1 file gambar lepas** (`leporteur.jpg` `1274×960`).
> **Ringkasan Temuan Utama:**
> - **`1` duplikat 100% chart eksisting di server:** `Amorgz.BokuranoWars.arcpkg` (**0 baris unik** dibanding `bokuranowars/2.aff` + audio SHA identik `430164168f71` — sudah ter-import di pack `virtualsingers`).
> - **`1` kandidat penambahan slot diff ke lagu eksisting di server:** `SyNNerZy.翠杜.arcpkg` (`ETR 10.7`, `4.aff`) cocok digabung ke `suito` (`rotaeno`, FTR `10.7` `Kurumi087`), **memerlukan `audioOverride: true`** (`4.ogg` + `4_preview.ogg` dengan boost audio +8–9 dB karena master/offset berbeda, korelasi PCM `0.288`).
> - **`1` kolisi / kandidat blend multi-diff internal Batch 11:** **`Le Porteur d'Ombre`** (`Inseki` `FTR 10+` vs `UltraDark` `FTR 11.7` + file lepas `leporteur.jpg`) — master audio berbeda (`corr = 0.525`, `48 kHz` vs `44.1 kHz`), sehingga jika di-blend ke 1 lagu perlu `audioOverride: true` pada slot kedua.
> - **`1` arsip memiliki bug chart hilang:** `RainyuU.FUN.arcpkg` mendaftarkan `2.aff` (`Future 10`) & `4.aff` (`Eternal 10`) di `project.arcproj`, tetapi **hanya `4.aff` yang ada di dalam arsip**.
> - **`1` anomali ekstrem BPM & timestamp pasca-audio:** `SyNNerZy.ViyellasMelancholy.arcpkg` (`mean = -21.1 dB` ultra pelan!) memakai **`-66000000.00` BPM** (melebihi batas IEEE-754 mantissa `±16.000.000`) dan `arc(337000,339818)` di `timinggroup(){` tanpa `noinput` (jauh melampaui durasi audio `147.71s`).
> - **Tambahan World Map (`chapter1_tokonagi.json`):** Tersedia **`1` lagu *In Falsus* baru** di Batch 11 (`RainyuU.LatentDuality.arcpkg`, **BYD `11.5`**) untuk melengkapi koleksi *In Falsus* server (`codeleviathan` `BYD 11.5`, `hollow` `FTR 11.2`, `ordirehv` `FTR 10.3`, `chronomia` `FTR 10.0`/`ETR 10.5`) pada update restrict **Steps 65–69** (Bagian 7).

---

## 1. Inventaris Lengkap 19 Arsip + 1 File Lepas (`1batch11`)

> *Catatan kolom `Side` & `Background`:* Kolom `Background` membedakan **`Vanilla`** (terverifikasi ada di `arcaea_7.1.0c.apk`), **`Custom`** (file BG non-vanilla di dalam arsip), dan **`Tidak ada`** (`None` di `.arcproj`). Untuk lagu yang bertabrakan dengan server (`bokuranowars`, `suito`), metadata server eksisting dicantumkan sebagai pembanding `(server)`.

| # | Nama File | Format | ID (Arsip) | Judul & Artist | Diff & Rating/CC | Side | Background | Length | Charter / Jacket Illustrator | Origin (Verifikasi Web/Tag) | Status Awal |
|---:|---|---|---|---|---|---|---|---:|---|---|---|
| 1 | `Amorgz.BokuranoWars.arcpkg` | `.arcpkg` | `Amorgz.BokuranoWars` | **ぼくらの16bit戦争** — `sasakure.UK` | FTR `11` (`11.0`) *(server: `10+` `10.8`)* | `0 (Light)` *(server)* | **Vanilla (`arccreate_*`):** `arccreate_finale_light.jpg` → `finale_light` | `2:28` (`148.34s`) | `Amorgz` *(Jacket: `ChaKoro`)* | ***Project SEKAI* (*Virtual Singers*) / Album** | **DUPLIKAT SERVER 100%** (`bokuranowars` di `virtualsingers`; 0 diff unik) |
| 2 | `Amorgz.LunarMare.arcpkg` | `.arcpkg` | `Amorgz.LunarMare` | **Lunar Mare** — `xi vs sakuzyo` | FTR `10` (`10.4`) | `1 (Conflict)` | **Custom:** `distantpath_conflict.jpg` (`1280×960` **PNG RGBA palsu**) | `2:27` (`147.31s`) | `Amorgz vs Fragalis` *(Jacket: `-`)* | ***Cytus II* / *maimai DX*** | Jacket `360×360` JPG; BG `720p` PNG RGBA palsu; preview `12.0s`; `3× neg_bpm` |
| 3 | `Inseki.LePorteur_dOmbre10.arcpkg` | `.arcpkg` | `Inseki.LePorteur_d'Ombre10+` | **Le Porteur d'Ombre** — `黒皇帝 feat. AKA` | FTR `10+` *(no CC)* | `1 (Conflict)` | **Vanilla (`arccreate_*`):** `arccreate_prelude_conflict.jpg` → `prelude_conflict` | `2:30` (`150.06s`) | `Inseki` *(Jacket: `NekoFTR`)* | ***Lanota* / *Orzmic*** | **KOLISI / BLEND dengan #19 (`UltraDark`)**; jacket `500×500`; + `jacket.png` `1281×721` |
| 4 | `Jotar069.happyend.arcpkg` | `.arcpkg` | `Jotar069.happyend` | **What do you want more than a Happy ending?** — `Apo11o"HALO"program ft. 安月名 莉子 x 大瀬良あい` | **Inscribed `11`** (`BYD 11.6`, `alias=1`) | `0 (Light)` | **Custom:** `Benevolessence.png` (`1920×1440` **PNG RGBA**) | `2:42` (`162.21s`) | `Jotar069` *(Jacket: `-`)* | ***Phigros*** (*Chapter 9*) | **`5× zero_arc_at`**, `9× tg_eq`, `7× tg_comma`, `28× SC non-native`, `9` `.lua`, `10× camera`, **`>= 11.0`** |
| 5 | `Potato.RESSiSTSNCE.arcpkg` | `.arcpkg` | `Potato.RESSiSTSNCE` | **RESSiSTANCE** — `HyuN feat. ぐるたみん` | FTR `10+` (`10.8`) | `1 (Conflict)` | **Vanilla:** `zettai.jpg` → `zettai` | `2:28` (`147.71s`) | `Potato` *(Jacket: `LINUS`)* | ***Phigros* / *KALPA*** | Jacket **`256×256`** sangat kecil; preview `10.0s`; `.aff` bersih 100% |
| 6 | `RainyuU.ChouNightofKnights.arcpkg` | `.arcpkg` | `RainyuU.ChouNightofKnights` | **超ナイト・オブ・ナイツ** — `ZUN rearranged by beatMARIO, Maron` | FTR `10+` (`10.9`) | *(kosong/`None`)* | **Vanilla (`arccreate_*`):** `arccreate_rei.jpg` → `rei` | `2:11` (`130.87s`) | `RainyuU` *(Jacket: `-`)* | ***Touhou* / *CHUNITHM* / *maimai* / *Taiko*** | `side: None`, `10× groupalpha` + `2.sc.json`, jacket `740×740` |
| 7 | `RainyuU.FUN.arcpkg` | `.arcpkg` | `RainyuU.FUN` | **FUN!!** — `DECO*27 feat. MORE MORE JUMP!` | ETR `10` (`10.0`) *(FTR `2.aff` hilang!)* | *(kosong/`None`)* | **Vanilla/Mod (`arccreate_*`):** `arccreate_hime2_light.jpg` (`1280×960` JPG; vanilla: `hime_light`) | `1:55` (`115.21s`) | `RainyuU` *(Jacket: `s!on`)* | ***Project SEKAI*** | **`2.aff` tidak ada di arsip!** Audio `-12.1 dB`; `side: None`; `.aff` bersih |
| 8 | `RainyuU.Gypsophila.arcpkg` | `.arcpkg` | `RainyuU.Gypsophila` | **Gypsophila** — `linear ring with RNAcid` | BYD `10` (`10.4`) | *(kosong/`None`)* | **Vanilla (`arccreate_*`):** `arccreate_observer_light.jpg` → `observer_light` | `2:46` (`166.12s`) | `RainyuU x reflux` *(Jacket: `-`)* | ***Lanota*** | Jacket `500×500`, `side: None`, `3× tg_eq`, `3.sc.json` |
| 9 | `RainyuU.Hyouryuu.arcpkg` | `.arcpkg` | `RainyuU.Hyouryuu` | **漂流** — `THE SxPLAY & KIVΛ` | BYD `10` (`10.0`) | `1 (Conflict)` | **Tidak ada (`None`)** | `2:50` (`169.74s`) | `RainyuU` *(Jacket: `沙鍋鱷魚`)* | ***Cytus II*** (*PAFF*) / ***DEEMO II*** | **Tanpa BG (`None`)**, jacket `692×692`, `2× tg_eq`, `16× groupalpha` + `3.sc.json` |
| 10 | `RainyuU.LatentDuality.arcpkg` | `.arcpkg` | `RainyuU.LatentDuality` | **Latent Duality** — `Palme` | BYD `11` (`11.5`) | `1 (Conflict)` | **Custom:** `tainted_conflict.png` (`1920×1440` **PNG RGBA**, sama dengan `codeleviathan`) | `2:35` (`155.29s`) | `RainyuU` *(Jacket: `祝く月`)* | ***In Falsus*** (*Arc 1 Boss*) | **`5× tg_eq`, `3× tg_comma`**, `1× groupalpha`, BG kolisi nama `tainted_conflict`, **`>= 11.0`** |
| 11 | `RainyuU.Lower.arcpkg` | `.arcpkg` | `RainyuU.Lower` | **ロウワー** — `nulut feat. 25-ji, Nightcord de.` | FTR `10` (`10.1`) | `1 (Conflict)` | **Vanilla (`arccreate_*`):** `arccreate_hime_conflict.jpg` → `hime_conflict` | `1:48` (`107.74s`) | `RainyuU` *(Jacket: `-`)* | ***Project SEKAI*** | Jacket `740×740` **PNG RGBA palsu**, `2.sc.json` |
| 12 | `RainyuU.MysticLightQuest.arcpkg` | `.arcpkg` | `RainyuU.MysticLightQuest` | **Mystic Light Quest** — `KOTONOHOUSE, Ransol, Machiko` | FTR `9+` (`9.8`) | *(kosong/`None`)* | **Vanilla (`arccreate_*`):** `arccreate_single_light.jpg` (`1281×960` **PNG RGBA palsu**) → `single_light` | `3:27` (`207.07s`) | `RainyuU feat. SShimoe` *(Jacket: `-`)* | ***Arknights* (*Pepe EP*) / *BanG Dream!*** | `side: None`, jacket `544×544`, **`38× SC non-native`**, `6` `.lua` + `2.sc.json` |
| 13 | `RainyuU.NonBreathOblige.arcpkg` | `.arcpkg` | `RainyuU.NonBreathOblige` | **ノンブレス・オブリージュ** — `PinocchioP feat. 25ji Nightcord` | FTR `10` (`10.0`) | `0 (Light)` | **Tidak ada (`None`)** | `2:10` (`129.78s`) | `RainyuU` *(Jacket: `-`)* | ***Project SEKAI*** | **Tanpa BG (`None`)**, jacket `544×544`, `1× tg_eq`, `1× tg_comma`, `2.sc.json` |
| 14 | `RainyuU.Oracle.arcpkg` | `.arcpkg` | `RainyuU.Oracle` | **Oracle** — `DJ Noriken` | FTR `10+` (`10.8`) | *(kosong/`None`)* | **Custom:** `fof_bg_light.jpg` (`5000×3750` JPG RGB) | `2:30` (`149.86s`) | `RainyuU` *(Jacket: `-`)* | ***CHUNITHM* (*VERSE*) / *TANO\*C*** | `side: None`, jacket `544×544`, BG `5000×3750`, `.aff` bersih 100% |
| 15 | `RainyuU.Snooze.arcpkg` | `.arcpkg` | `RainyuU.Snooze` | **snooze** — `wotaku feat. MORE MORE JUMP!` | BYD `10` (`10.6`) | `0 (Light)` | **Custom:** `DistantPathNew.jpg` (`1280×960` **PNG RGBA palsu**) | `2:07` (`126.85s`) | `RainyuU` *(Jacket: `-`)* | ***Project SEKAI*** | `previewStart: None`, BG `720p` PNG RGBA palsu, `1× tg_eq`, `7× groupalpha` |
| 16 | `SyNNerZy.GrievousLaur.arcpkg` | `.arcpkg` | `SyNNerZy.GrievousLaur` | **Grievous Lady (Laur Remix)** — `Team Grimoire vs Laur` | BYD `11+` (`11.8`, `ratingPlus: true`) | `1 (Conflict)` | **Custom/Mod:** `BG_grievouslady3.png` (`1280×960` **PNG RGBA**) *(atau Vanilla `grievouslady`)* | `3:54` (`233.58s`) | `SyNNerZy` *(Jacket: `みしゃも`)* | **Album *Laur The BEST*** (*Arcaea Fanmade Remix*) | Audio **`-17.6 dB` sangat pelan**, `7× tg_eq`, `6× tg_comma`, BG PNG RGBA, **`>= 11.0`** |
| 17 | `SyNNerZy.ViyellasMelancholy.arcpkg` | `.arcpkg` | `SyNNerZy.ViyellasMelancholy` | **Viyella's Melancholy** — `Laur` | FTR `10` (`10.6`) | `1 (Conflict)` | **Custom:** `BG_viyellasmelancholy.jpg` (`3000×2250` JPG RGB) | `2:28` (`147.71s`) | `SyNNerZy` *(Jacket: `みしゃも`)* | **Album / *Viyella Series*** | Audio **`-21.1 dB` sangat pelan**, jacket PNG RGB, **`-66M` BPM & `arc(337000,339818)`!** |
| 18 | `SyNNerZy.翠杜.arcpkg` | `.arcpkg` | `SyNNerZy.翠杜` | **翠杜** — `隣の庭は青い(庭師+Aoi)` | ETR `10+` (`10.7`) | `0 (Light)` *(server)* | **Custom/Rotaeno:** `BG_rotaeno2_light.jpg` (`1280×960` JPG; server `suito`: `suito.jpg`) | `2:29` (`148.95s`) | `SyNNerZy` *(Jacket: `月裏`)* | ***Rotaeno*** | **MERGE ke server `suito`** (`4.aff` `audioOverride: true`); audio `-18.5 dB`, `2× zero_arc_at`, `2` `.lua` |
| 19 | `UltraDark.Le_Porteur_dOmbre.arcpkg` | `.arcpkg` | `UltraDark.Le Porteur d'Ombre` | **Le Porteur d'Ombre** — `黒皇帝 feat. AKA` | FTR `11+` (`11.7` → **`11`**, `ratingPlus: false`!) | `1 (Conflict)` | **Vanilla (`arccreate_*`):** `arccreate_vs_conflict.jpg` → `vs_conflict` | `2:30` (`150.18s`) | `UltraDark` *(Jacket: `NekoFTR`)* | ***Lanota* / *Orzmic*** | **KOLISI / BLEND dengan #3 (`Inseki`)**; `11.7` wajib `ratingPlus: false`; preview `36.0s`; **`>= 11.0`** |
| 20 | `leporteur.jpg` | `.jpg` *(lepas)* | — | *(Aset BG lepas untuk **Le Porteur d'Ombre**)* | — | — | **Custom:** `leporteur.jpg` (`1274×960` `720p` RGB JPG, `126.2 KB`) | — | — | Aset pendukung Batch 11 | Upscale ke `1920×1440` jika dipilih sebagai BG custom `leporteur` |

---

## 2. Analisis Duplikat, Merge ke Server & Kolisi Internal

### A. Duplikat 100% Sudah Ada di Server (Skip Import)
1. **`Amorgz.BokuranoWars.arcpkg` vs Server `bokuranowars` (`virtualsingers`):**
   - `base.ogg` (`dur=148.34s`, SHA256 `430164168f71`) **100% identik byte-per-byte** dengan `bokuranowars/base.ogg` di server.
   - Chart `2.aff` (`1613` baris) memiliki **`0` baris unik** dibanding `bokuranowars/2.aff` di server (perbedaan `200` baris hanya pengurutan posisi baris `timing(...)` oleh normalizer server). Server sudah menetapkan CC `10.8` (`rating: 10`, `ratingPlus: true`).
   - **Tindakan:** **Skip** (tidak perlu re-import).

### B. Penambahan Slot Difficulty ke Lagu Eksisting di Server
| Target Lagu Server | Slot Eksisting | Tambahan dari Batch 11 | Verifikasi Audio & Catatan Teknis |
|---|---|---|---|
| **`suito`** (*翠杜*, pack `rotaeno`, `bg: suito`, `side: 0`) | **FTR `10+` (`10.7`)** oleh `Kurumi087` (`2.aff`) | **`SyNNerZy.翠杜.arcpkg`** → **ETR `10+` (`10.7`)** oleh `SyNNerZy` (`4.aff`, `AudioOffset: -218`) | Audio arsip (`48 kHz`, `148.95s`, SHA `60205e6a1650`, **`-18.5 dB`**) berbeda dari `suito/base.ogg` server (`149.33s`, SHA `9d04dd87e11f`, **korelasi PCM `0.288`**). Wajib gabung memakai **`audioOverride: true`** (`4.ogg` + `4_preview.ogg` diboost **+8–9 dB**) agar chart FTR `Kurumi087` dan ETR `SyNNerZy` masing-masing sinkron sempurna! |

### C. Kandidat Blend / Kolisi Internal Batch 11
1. **`Le Porteur d'Ombre` (`Inseki.LePorteur_dOmbre10.arcpkg` FTR `10+` vs `UltraDark.Le_Porteur_dOmbre.arcpkg` FTR `11.7`):**
   - Keduanya men-chart lagu yang sama (**Le Porteur d'Ombre** — `黒皇帝 feat. AKA`, ilustrator jacket `NekoFTR`), dengan gaya & master audio berbeda:
     - **`Inseki`**: `FTR 10+`, `dur=150.06s` (`48 kHz`), `off=0`, `993` notes, preview `70909–88975` (`18.1s`).
     - **`UltraDark`**: `FTR 11.7` (**Lv. `11`**, `ratingPlus: false`), `dur=150.18s` (`44.1 kHz`), `off=80`, `886` notes, `13× zero_bpm_gt0` & `6× hidegroup`.
   - Korelasi PCM antara kedua audio hanya **`0.525`** (beda master/potongan `~360 ms`).
   - **Opsi Penanganan:** Gabung menjadi **`leporteurdombre`** (atau `leporteur`): **`Inseki`** di **`2.aff` (FTR `10.7`/`10.8`)** menggunakan `base.ogg` + **`UltraDark`** di **`3.aff` (BYD `11.7`)** atau **`4.aff` (ETR `11.7`)** dengan **`audioOverride: true`** (`3.ogg`/`4.ogg` + `_preview.ogg`), plus BG custom **`leporteur.jpg`** (upscale `1920×1440`) atau vanilla `vs_conflict` / `prelude_conflict`.

---

## 3. Audit Teknis Chart, `ratingPlus` & Anomali `.aff` (`AGENTS.md`)

### A. Temuan Metadata, Rating/CC & Aturan `ratingPlus`
1. **Chart Hilang di `RainyuU.FUN.arcpkg`:**
   - `FUN/project.arcproj` mendefinisikan 2 chart: `2.aff` (`Future 10`, CC `10.0`) dan `4.aff` (`Eternal 10`, CC `10.0`), tetapi file **`2.aff` tidak ada di dalam arsip**.
   - **Tindakan:** Import `4.aff` (**ETR `10.0`**), buat dummy placeholder `0.aff`, `1.aff`, `2.aff` (`rating: 0`).
2. **Koreksi Wajib `ratingPlus` (`Check 1`):**
   - **`UltraDark.Le_Porteur_dOmbre.arcpkg`:** `.arcproj` menulis `Future 11+` dengan `chartConstant: 11.7`. Aturan `AGENTS.md`: untuk Lv. `11`, `ratingPlus: true` **hanya jika desimal `>= .8`** → wajib **`11` (`ratingPlus: false`, `constant: 11.7`)**.
   - **`SyNNerZy.GrievousLaur.arcpkg`:** `Beyond 11+`, `chartConstant: 11.8` → valid **`11+` (`ratingPlus: true`, `constant: 11.8`)**.
   - **`Inseki.LePorteur_dOmbre10.arcpkg`:** tertulis `Future 10+` tanpa `chartConstant` eksplisit → perlu penetapan CC (mis. `10.7` / `10.8`).
3. **Inscribed Tier (`ratingClassAlias: 1`):**
   - **`Jotar069.happyend.arcpkg`** berstatus **`Inscribed 11` (`11.6`)** → di `songlist` diletakkan di slot **`ratingClass: 3` (`3.aff`)** dengan **`"legacy11": true, "ratingClassAlias": 1`** (`rating: 11`, `ratingPlus: false`, `constant: 11.6`).
4. **Placeholder `[0, 1, 2].aff` Wajib (`Check 1`):**
   - Seluruh 18 arsip baru bertipe single-diff di Batch 11 wajib dibuatkan dummy `0.aff`, `1.aff`, dan (khusus chart BYD/ETR: `happyend`, `FUN`, `Gypsophila`, `Hyouryuu`, `LatentDuality`, `Snooze`, `GrievousLaur`) juga dummy `2.aff` dengan `rating: 0`.

### B. Pelanggaran & Anomali `.aff` / `.lua` / `.sc.json` (`Check 3, 4, 6`)
| Lagu & File | Anomali Terdeteksi | Penanganan Wajib Saat Import (`celest-audit --fix` + Normalisasi) |
|---|---|---|
| **`SyNNerZy.ViyellasMelancholy` (`2.aff`)** | - **`timing(38182,-66000000.00,4.00);`** (melebihi batas IEEE-754 24-bit mantissa `±16.000.000`)<br>- **`45` baris `arc(337000,339818,...,none,true)`** di `timinggroup(){` tanpa `noinput` (`max_t = 339.8s`, melampaui audio `147.71s`)<br>- `1× tg_comma` + atribut non-native (`noarccap`, `nohead`, `noclip`), `17× zero_bpm_gt0`, `91× neg_bpm`, `999999` stops | - Clamp `-66000000.00` → **`-16000000.00`** (aman untuk `hidegroup` decoy di `t=37909..38114`)<br>- Strip atribut TG non-native (`noclip`, `nohead`, `noarccap`), pertahankan `0.00` BPM `t>0` & `94× hidegroup`<br>- **Konfirmasi/uji gameplay `arc(337000..339818)`**: cek apakah trace 0-tick di `337s` memanjangkan timer selesai lagu atau aman karena native `LogicChart` mengacu durasi audio / bisa diberi `noinput` |
| **`Jotar069.happyend` (`3.aff`)** | - **`5× zero_arc_at`** (termasuk `arctap(t, 1.10)` lebar custom)<br>- **`9× tg_eq`**, **`7× tg_comma`**, atribut non-native (`name="..."`, `noheightindicator`, `droprate=0.0`)<br>- **`28× SC non-native`** (`groupalpha` `17`, `intro` `9`, `setangle` `2`)<br>- **`9` file `.lua`** + `3.sc.json` (`26.5 KB`) + sprite `Scenecontrol/*.png`<br>- `10× camera`, `87× neg_bpm`, `21× zero_bpm_gt0` | - Perpanjang `5× zero_arc_at` → `+1 ms`, **pertahankan `arctap(t, 1.10)`** (Patch 44)<br>- Strip atribut TG non-native (`droprate`, `noheightindicator`, `name`), koma → `_`<br>- Strip `28× SC non-native`, `3.sc.json`, `.lua`, dan sprite `Scenecontrol/*`; pertahankan `noinput`, `10× camera`, & `0.00` BPM `t>0` |
| **`RainyuU.MysticLightQuest` (`2.aff`)** | - **`38× SC non-native`** (`groupalpha` `18`, `chromatic` `12`, `bloom` `4`, `colorgrade` `4`)<br>- **`6` file `.lua`** + `2.sc.json` (`21.2 KB`) | - Strip SC non-native, `.lua`, & `2.sc.json`; pertahankan `noinput` & `3× hidegroup` native |
| **`SyNNerZy.GrievousLaur` (`3.aff`)** | - **`7× tg_eq`**, **`6× tg_comma`**, atribut non-native (`name="..."`, `arcresolution`, `noarccap`, `noconnection`, `noshadow`)<br>- **`2× groupalpha`** + `3.sc.json` (`33.0 KB`)<br>- `33× zero_bpm_gt0`, `73× neg_bpm`, `48× hidegroup`, `enwidencamera/lanes`, `trackdisplay` | - Strip atribut TG non-native, koma → `_` (sisakan `fadingholds` / `noinput`), strip `groupalpha` & `3.sc.json`; pertahankan SC native & `0.00` BPM `t>0` |
| **`RainyuU.LatentDuality` (`3.aff`)** | - **`5× tg_eq`**, **`3× tg_comma`**, atribut non-native (`name="..."`, `noshadow`, `arcresolution`)<br>- **`1× groupalpha`** + `3.sc.json` (`5.3 KB`)<br>- `22× hidegroup` native, `noinput`, `fadingholds` | - Strip atribut TG non-native, koma → `_`, strip `groupalpha` & `3.sc.json`; pertahankan `22× hidegroup`, `noinput`, & `fadingholds` |
| **`SyNNerZy.翠杜` (`4.aff`)** | - **`2× zero_arc_at`** (`t=52417`, `t=63667`)<br>- **`1× groupalpha`** + **`2` `.lua`** (`triteleia_ui_enable_disable.lua`) + `4.sc.json` | - Perpanjang `2× zero_arc_at` → `+1 ms`; strip `groupalpha`, `.lua`, & `4.sc.json`; pertahankan `6× hidegroup` |
| **`RainyuU.ChouNightofKnights` (`2.aff`)** | - `10× groupalpha` + `2.sc.json` | - Strip `groupalpha` & `2.sc.json`; pertahankan `318× zero_arc_pure` |
| **`RainyuU.Hyouryuu` (`3.aff`)** | - `2× tg_eq`, `16× groupalpha` + `3.sc.json` | - Strip `tg_eq`, `groupalpha`, & `3.sc.json` |
| **`RainyuU.Snooze` (`3.aff`)** | - `1× tg_eq`, `7× groupalpha` + `3.sc.json`, `1× neg_bpm`, `1× zero_bpm_gt0` | - Strip `tg_eq`, `groupalpha`, & `3.sc.json` |
| **`RainyuU.Gypsophila` (`3.aff`)** | - `3× tg_eq` + `3.sc.json`, `18× hidegroup` native | - Strip `tg_eq` & `3.sc.json` |
| **`RainyuU.NonBreathOblige` (`2.aff`)** | - `1× tg_eq`, `1× tg_comma` + `2.sc.json` | - Strip `tg_eq`/`tg_comma` & `2.sc.json` |
| **`RainyuU.Lower` (`2.aff`)** & **`UltraDark.Le_Porteur_dOmbre` (`2.aff`)** | - Hanya menyertakan `.sc.json` dengan SC native (`trackdisplay`/`hidegroup`) | - Hapus `.sc.json` sisa; `.aff` sudah bersih |
| **`Amorgz.LunarMare`, `Inseki.LePorteur`, `Potato.RESSiSTSNCE`, `RainyuU.FUN` (`4.aff`), `RainyuU.Oracle`** | - `0` error `.aff`, tanpa `.sc.json`/`.lua` | - Bersih 100%; cukup tambahkan dummy placeholder `[0, 1, (2)].aff` |

---

## 4. Audit Aset Gambar & Konfirmasi Wajib Chart `>= 11.0` (`Check 2`)

### A. Jacket Perlu Perbaikan (`< 512px` Swin2SR, `PNG RGBA` Palsu, & Downscale)
Seluruh lagu baru wajib menghasilkan 4 ukuran RGB JPG standar (`base.jpg` 512, `base_256.jpg` 256, `1080_base.jpg` 768, `1080_base_256.jpg` 384):
- **Wajib Swin2SR 4× Upscale (`< 512px`):**
  - `Potato.RESSiSTSNCE`: `base.jpg` **`256×256`** JPG (`51.4 KB`) → wajib Swin2SR 4× agar tajam di `768×768`.
  - `Amorgz.LunarMare`: `base.jpg` **`360×360`** JPG (`70.6 KB`) → wajib Swin2SR 4×.
  - `Inseki.LePorteur_dOmbre10` & `RainyuU.Gypsophila`: `500×500` JPG → upscale ke `768×768` (atau pakai jacket `719×720` dari `UltraDark.Le_Porteur_dOmbre` saat blend, sambil crop 1px ke persegi `719×719` → `768/512/384/256`!).
  - `RainyuU.MysticLightQuest`, `RainyuU.NonBreathOblige`, `RainyuU.Oracle`, `RainyuU.Snooze` (`544×544` JPG) & `RainyuU.Hyouryuu` (`692×692` JPG): upscale tipis ke `768×768` + downscale 512/384/256.
- **Wajib Konversi `PNG` → `JPEG RGB`:**
  - `RainyuU.Lower`: `Lower_Game_Cover.jpg` (`740×740` **PNG RGBA palsu**)
  - `Jotar069.happyend`: `jacket.png` (`1080×1080` PNG RGB)
  - `SyNNerZy.ViyellasMelancholy`: `base.jpg` (`664×664` **PNG RGB palsu**)
  - `SyNNerZy.翠杜`: `base.png` (`1491×1491` PNG RGBA — abaikan jika memakai jacket eksisting `suito`)
- **Non-Square / Downscale Besar:**
  - `UltraDark.Le_Porteur_dOmbre`: `base.jpg` `719×720` (selisih 1px, square crop → 768/512/384/256)
  - `SyNNerZy.GrievousLaur`: `2160×2160` RGB JPG, `RainyuU.FUN`: `1400×1400`, `RainyuU.LatentDuality`: `1280×1280` → generate 4 ukuran standar.

### B. Background (`arccreate_*` Substitusi Native, `PNG RGBA → JPG`, & Upscale `1080p`)
1. **Substitusi `arccreate_*` & Nama Native APK:**
   - `Inseki.LePorteur_dOmbre10`: `arccreate_prelude_conflict.jpg` → **`prelude_conflict`**
   - `RainyuU.ChouNightofKnights`: `arccreate_rei.jpg` → **`rei`**
   - `RainyuU.Gypsophila`: `arccreate_observer_light.jpg` → **`observer_light`**
   - `RainyuU.Lower`: `arccreate_hime_conflict.jpg` → **`hime_conflict`**
   - `RainyuU.MysticLightQuest`: `arccreate_single_light.jpg` (`1281×960` PNG RGBA) → **`single_light`**
   - `UltraDark.Le_Porteur_dOmbre`: `arccreate_vs_conflict.jpg` → **`vs_conflict`** *(atau pakai `leporteur.jpg` lepas jika dipilih custom)*
   - `Potato.RESSiSTSNCE`: `zettai.jpg` (`1280×960`) → vanilla **`zettai`** (`zettai_light`)
   - `RainyuU.FUN`: `arccreate_hime2_light.jpg` (`1280×960` JPG) — catatan: di APK vanilla **hanya ada `hime_light`** (bukan `hime2_light`). Bisa pakai **`hime_light`** atau upscale custom `hime2_light.jpg` (`1920×1440`).
2. **Custom BG Perlu Konversi `PNG RGBA → RGB JPG` / Rename Kolisi / Upscale `1920×1440`:**
   - `RainyuU.LatentDuality`: `tainted_conflict.png` (`1920×1440` PNG RGBA, file sama persis dgn Batch 10 `codeleviathan`) → konversi RGB JPG menjadi **`latentduality.jpg`** *(atau share `codeleviathan` tanpa duplikasi file)*.
   - `Jotar069.happyend`: `Benevolessence.png` (`1920×1440` PNG RGBA, `4.0 MB`) → konversi RGB JPG menjadi **`benevolessence.jpg`** *(atau `happyend.jpg`)*.
   - `SyNNerZy.ViyellasMelancholy`: `BG_viyellasmelancholy.jpg` (`3000×2250` RGB JPG) → downscale RGB JPG ke **`viyellasmelancholy.jpg`** (`1920×1440`).
   - `RainyuU.Oracle`: `fof_bg_light.jpg` (`5000×3750` RGB JPG, belum dipakai di server) → downscale RGB JPG ke **`oracle.jpg`** *(atau `fof_bg_light.jpg`)* (`1920×1440`).
   - `Amorgz.LunarMare`: `distantpath_conflict.jpg` (`1280×960` **PNG RGBA palsu**) → konversi RGB JPG + upscale `1920×1440` (`lunarmare.jpg` / `distantpath_conflict.jpg`).
   - `RainyuU.Snooze`: `DistantPathNew.jpg` (`1280×960` **PNG RGBA palsu**) → konversi RGB JPG + upscale `1920×1440` (`snooze.jpg` / `distantpathnew.jpg`).
   - `SyNNerZy.GrievousLaur`: `BG_grievouslady3.png` (`1280×960` PNG RGBA) → konversi RGB JPG + upscale `1920×1440` (`grievouslaur.jpg`) **atau** gunakan vanilla **`grievouslady`**.
   - `leporteur.jpg` (file lepas `1274×960` RGB JPG) → upscale `1920×1440` ke **`leporteur.jpg`** jika dipakai untuk *Le Porteur d'Ombre*.
3. **Chart Tanpa Background (`None`) di Arsip:**
   - **`RainyuU.Hyouryuu`** (`side: 1` Conflict) → tidak ada BG di `.arcpkg` (perlu pilih: mis. `single_conflict` / `cytusii` vanilla/custom?).
   - **`RainyuU.NonBreathOblige`** (`side: 0` Light) → tidak ada BG di `.arcpkg` (perlu pilih: mis. `single2_light` / `hime_light` / `prelude_light`).

### C. Konfirmasi Wajib Chart `Rating >= 11.0` (`AGENTS.md` Check 2)
| Lagu | CC & Diff | BG / Track di Arsip | Side | Status & Poin Konfirmasi User |
|---|---|---|---|---|
| **Grievous Lady (Laur Remix)** | `11.8` BYD (`11+`, `ratingPlus: true`) | `BG_grievouslady3.png` (`1280×960` PNG RGBA), `track: arcana` | `1` (Conflict) | **Konfirmasi:** pakai custom **`grievouslaur.jpg`** (upscale `BG_grievouslady3.png` ke `1920×1440`) atau vanilla **`grievouslady`**, plus pack (`single`) |
| **Le Porteur d'Ombre** *(UltraDark)* | `11.7` FTR (**koreksi ke `11`, `ratingPlus: false`!**) | `arccreate_vs_conflict.jpg` (`vs_conflict`), `track: conflictvs` + file lepas **`leporteur.jpg`** | `1` (Conflict) | **Konfirmasi:** blend dengan `Inseki` FTR `10+` (`2.aff` + `3.aff`/`4.aff`), pack (`lanota` / `orzmic` / `single`), dan BG (**`leporteur.jpg`** lepas vs `vs_conflict`) |
| **What do you want more than a Happy ending?** | `11.6` **Inscribed `11`** (`BYD`, `alias=1`) | Custom `Benevolessence.png` (`1920×1440`) | `0` (Light) | **Konfirmasi:** `Inscribed 11` (`3.aff` `legacy11: true, ratingClassAlias: 1`), pack (`phigros`), & BG `benevolessence.jpg` |
| **Latent Duality** | `11.5` BYD | Custom `tainted_conflict.png` (`1920×1440`) | `1` (Conflict) | **Konfirmasi:** pack (`single` — atau pack khusus `infalsus`?), BG `latentduality.jpg` (`codeleviathan`), & integrasi map Tokonagi step 65–68 |

---

## 5. Audit Audio: Loudness & Rekomendasi Jendela `preview.ogg` (`15–25s`)

**Catatan Penting:** Tidak ada satu pun `.arcpkg` Batch 11 yang menyertakan `preview.ogg`, dan seluruh 3 chart dari **`SyNNerZy` memiliki loudness ekstrem pelan (`-17.6 dB` s/d `-21.1 dB`)** yang **wajib** di-boost saat import!

| Lagu | Durasi | `mean_db` | `audioPreview` Arsip | Status Preview & Rekomendasi (`preview.ogg` + Boost Audio) |
|---|---:|---:|---|---|
| **Viyella's Melancholy** | `147.71s` | **`-21.1 dB`** *(Ekstrem Pelan!)* | `94934–110207` (`15.3s`) | **WAJIB boost `+11–12 dB` + peak limiter**; rentang `94934–110207` (`15.3s`) valid (puncak RMS `19000–39000`) |
| **翠杜** *(SyNNerZy ETR)* | `148.95s` | **`-18.5 dB`** *(Sangat Pelan!)* | `21532–34282` (`12.8s`) | Jika blend ke `suito` dgn `audioOverride`: **wajib boost `+8–9 dB` + limiter** pada `4.ogg` & `4_preview.ogg`; preview `49000–69000` (`20.0s`) |
| **Grievous Lady (Laur Remix)** | `233.58s` | **`-17.6 dB`** *(Sangat Pelan!)* | `23277–41420` (`18.1s`) | **WAJIB boost `+7–8 dB` + peak limiter** (Lv. `11+`); rentang `23277–41420` (`18.1s`) valid (puncak RMS `172000–192000`) |
| **FUN!!** | `115.21s` | **`-12.1 dB`** *(Agak Pelan)* | `54516–69516` (`15.0s`) | Pertimbangkan boost `+2.5 dB`; rentang **`54516–69516` (`15.0s`)** valid |
| **ぼくらの16bit戦争** *(skip)* | `148.34s` | `-11.4 dB` | `80922–96660` (`15.7s`) | Sudah di server (`bokuranowars`) |
| **Mystic Light Quest** | `207.07s` | `-11.3 dB` | `36030–51030` (`15.0s`) | Pertimbangkan boost ringan `+1.5–2 dB`; rentang `36030–51030` (`15.0s`) atau puncak RMS `183000–203000` |
| **Non-Breath Oblige** | `129.78s` | `-11.3 dB` | `60000–80000` (`20.0s`) | Pertimbangkan boost ringan `+1.5–2 dB`; rentang **`60000–80000` (`20.0s`)** valid |
| **Happy ending?** | `162.21s` | `-10.9 dB` *(Lv. `11.6`)* | `60822–78904` (`18.1s`) | Boost ringan `+2 dB` untuk Lv. `11+`; rentang **`60822–78904` (`18.1s`)** valid |
| **Lower** | `107.74s` | `-10.5 dB` | `73636–88636` (`15.0s`) | Rentang **`73636–88636` (`15.0s`)** valid (atau puncak RMS `74000–94000`) |
| **snooze** | `126.85s` | `-10.3 dB` | **`None–15000`** *(Kosong!)* | Pakai puncak RMS **`102000–122000` (`20.0s`, `-10.0 dB`)** |
| **RESSiSTANCE** | `147.71s` | `-10.2 dB` | `52318–62318` (`10.0s`) | Terlalu pendek; perpanjang ke **`52318–72318` (`20.0s`)** atau puncak RMS `108000–128000` |
| **超ナイト・オブ・ナイツ** | `130.87s` | `-9.9 dB` | `75855–90855` (`15.0s`) | Rentang **`75855–90855` (`15.0s`)** valid |
| **Le Porteur d'Ombre** *(UltraDark)* | `150.18s` | `-9.5 dB` | `70984–106983` (`36.0s`) | Terlalu panjang (`36s`); potong ke **`70984–90984` (`20.0s`)** (atau RMS `121000–141000`) |
| **漂流** *(Hyouryuu)* | `169.74s` | `-9.5 dB` | `64552–84552` (`20.0s`) | Rentang **`64552–84552` (`20.0s`)** valid |
| **Lunar Mare** | `147.31s` | `-9.2 dB` | `89909–101909` (`12.0s`) | Terlalu pendek (`12s`); perpanjang ke **`89909–109909` (`20.0s`)** (atau RMS `45000–65000`) |
| **Le Porteur d'Ombre** *(Inseki)* | `150.06s` | `-9.2 dB` | `70909–88975` (`18.1s`) | Rentang **`70909–88975` (`18.1s`)** valid |
| **Latent Duality** | `155.29s` | `-9.1 dB` | `12706–32706` (`20.0s`) | Rentang **`12706–32706` (`20.0s`)** valid (atau RMS `71000–91000`) |
| **Gypsophila** | `166.12s` | `-8.3 dB` | `81855–101855` (`20.0s`) | Rentang **`81855–101855` (`20.0s`)** valid |
| **Oracle** | `149.86s` | `-7.6 dB` | `52685–72685` (`20.0s`) | Rentang **`52685–72685` (`20.0s`)** valid |

---

## 6. Spesifikasi Pemetaan Final Batch 11 (`v2.2.0` Dieksekusi)

| Song ID Final | Pack (`set`) | Slot Diff & CC Final | `side` | BG / `bg_inverse` / Track | Catatan Implementasi |
|---|---|---|---|---|---|
| **`bokuranowars`** *(skip)* | — | **Skip** | — | — | 100% duplikat server (`bokuranowars`). |
| **`suito`** *(merge)* | `rotaeno` *(eksisting)* | Tambah **`4.aff` ETR `10.7`** (`SyNNerZy`) | `0` *(eksisting)* | `suito` *(eksisting)* | **`audioOverride: true`** (`4.ogg` + `4_preview.ogg`, boost **`+9.00 dB`**). |
| **`grievouslady`** *(resmi + remix)* | **`yugamu`** *(Vicious Labyrinth)* | **`0/1/2` resmi (`6.0` / `9.0` / `11.0`) verbatim** + **`3.aff` BYD `11+` (`11.8`, *Laur Remix*)** | `1` *(Conflict)* | Base **`grievouslady`**; Diff 3 **`grievouslaur.jpg`** | `OFFICIAL_CHART_DIFFS["grievouslady"] = {0,1,2}` tanpa normalisasi; Diff 3 **`audioOverride: true`** (`+8.10 dB`) + **`jacketOverride: true`**. |
| **`leporteurdombre`** *(blend)* | **`orzmic`** | **`2.aff` FTR `10+` (`10.7`, `Inseki`)** + **`4.aff` ETR `11` (`11.7`, `UltraDark`)** | `1` *(Conflict)* | Custom **`leporteur.jpg`** (`1920×1440`), **`track: dark_vs`** | UltraDark **`audioOverride: true`** (`4.ogg`/`4_preview.ogg`); `11.7` ditetapkan `11` (`ratingPlus: false`). |
| **`latentduality`** | **`infalsus`** *(Side Story)* | **`3.aff` BYD `11.5`** *(+ dummy `0/1/2`)* | `1` *(Conflict)* | Custom **`latentduality.jpg`** *(dari `tainted_conflict.png`)* | Masuk pack `infalsus` (`select_infalsus.png`) + Tokonagi Step 65–68. |
| **`happyend`** | **`phigros`** | **`3.aff` BYD `11.6`** (**`Inscribed`**, `legacy11: true, ratingClassAlias: 1`) | `0` *(Light)* | Custom **`benevolessence.jpg`** (`1920×1440`) | Boost **`+1.40 dB`**; strip `9` `.lua` + `28` SC non-native + perpanjang `5× zero_arc_at`. |
| **`hyouryuu`** *(漂流)* | **`cytusii`** | **`3.aff` BYD `10.0`** *(+ dummy `0/1/2`)* | `1` *(Conflict)* | **`cytus_boss`** | Vanilla APK BG; strip `2× tg_eq` + `16× groupalpha`. |
| **`lunarmare`** | **`cytusii`** | **`2.aff` FTR `10.4`** | `1` *(Conflict)* | Custom **`lunarmare.jpg`** (`tempestissimo`) | Swin2SR 4× jacket (`360→1440`); preview `89909–109909`. |
| **`fun`** *(FUN!!)* | **`proseka`** | **`4.aff` ETR `10.0`** *(+ dummy `0/1/2`)* | `0` *(Light)* | **`hime_light`** / `hime_conflict` | `2.aff` absen di arsip; boost **`+0.90 dB`**. |
| **`lower`** *(ロウワー)* | **`proseka`** | **`2.aff` FTR `10.1`** | `1` *(Conflict)* | **`hime_conflict`** / `hime_light` | Jacket PNG→JPG. |
| **`nonbreathoblige`** | **`proseka`** | **`2.aff` FTR `10.0`** | `0` *(Light)* | **`virtualsingers_light`** / **`virtualsingers_conflict`** | Vanilla APK BGs. |
| **`snooze`** | **`proseka`** | **`3.aff` BYD `10.6`** *(+ dummy `0/1/2`)* | `0` *(Light)* | Custom **`snooze.jpg`** (`1920×1440`), `track: light` | Preview RMS `102000–122000`. |
| **`ressistance`** | **`kalpa`** | **`2.aff` FTR `10.8`** (`10+`) | `1` *(Conflict)* | **`zettai`** / `zettai_light` | Swin2SR 4× jacket (`256→1024`), boost **`+0.70 dB`**, preview `52318–72318`. |
| **`gypsophila`** | **`lanota`** | **`3.aff` BYD `10.4`** *(+ dummy `0/1/2`)* | `0` *(Light)* | **`observer_light`** / `observer_conflict` | Swin2SR 4× jacket (`500→2000`). |
| **`viyellasmelancholy`** | **`single`** | **`2.aff` FTR `10.7` (`10+`, `ratingPlus: true`)** | `1` *(Conflict)* | Custom **`viyellasmelancholy.jpg`** (`1920×1440`), `track: pentiment` | Boost **`+11.60 dB`**; blok trace `337000..339818` diberi `noinput` & `-66M → -16M`. |
| **`chounightofknights`** | **`single`** | **`2.aff` FTR `10.9`** (`10+`) | `0` *(Light)* | **`rei`** | Strip `10× groupalpha`. |
| **`mysticlightquest`** | **`single`** | **`2.aff` FTR `9.8`** (`9+`) | `0` *(Light)* | **`single_light`** / `single_conflict` | Strip `6` `.lua` + `38` SC non-native. |
| **`oracle`** | **`single`** | **`2.aff` FTR `10.8`** (`10+`) | `0` *(Light)* | Custom **`oracle.jpg`** (`1920×1440`) | `.aff` bersih 100%. |

---

## 7. Update World Chapter 1 (`chapter1_tokonagi.json`) — Steps 65–69 (*In Falsus* Restrict)

Seluruh `5` lagu *In Falsus* kini dikumpulkan di pack Side Story **`infalsus`** (`codeleviathan`, `hollow`, `ordirehv`, `chronomia`, `latentduality`) dan diterapkan ke [chapter1_tokonagi.json](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/database/map/chapter1_tokonagi.json#L557-L633) (`step_count: 70`, tetap berhenti di Step `69`):
- **Step `65`** (`restrict_difficulty: 3`): ditambah **`codeleviathan`**, **`latentduality`**.
- **Step `66`** (`restrict_difficulty: 3`): ditambah **`codeleviathan`**, **`latentduality`**.
- **Step `67`** (bebas diff): ditambah **`hollow`**, **`codeleviathan`**, **`latentduality`**, **`ordirehv`**, **`chronomia`**.
- **Step `68`** (**`restrict_difficulty: 2` dibuka/dihapus**): ditambah **`hollow`**, **`codeleviathan`**, **`latentduality`**, **`ordirehv`**, **`chronomia`**.
- **Step `69`**: tetap tile hadiah akhir (`world_song`: `tokonagi`).
