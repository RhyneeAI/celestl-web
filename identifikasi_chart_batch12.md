# Identifikasi & Audit Teknis Chart Batch 12 (`/home/luhung/Documents/Chart/1batch12`)

> **Status Dokumen:** **SUDAH DI-IMPORT (`arcelest_2.4.0_release.apk`, `v2.4.0`)** — Seluruh 10 entri Batch 12 + merge official `Factorder`/`MARENYX` + BG invers (`bloom_conflict`, `nisemono_conflict`) + BG `malefisole` + restriksi `chapter1_tokonagi.json` telah dieksekusi via [`execute_import_batch12.py`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tools/execute_import_batch12.py), teraudit bersih (`celest-audit --fix` 0 error, `551` lagu, `800` rated charts), serta ter-sync ke SQLite DB & `SongFileCache`.
> **Total Isi Direktori:** **10 arsip utama** (`5` file `.zip` pembungkus Google Drive berisi `6` `.arcpkg` + `5` file `.arcpkg` langsung $\to$ total **`11` `.arcpkg`** untuk **`10` judul lagu unik**).
> **Ringkasan Temuan Utama:**
> - **`2` kandidat penambahan slot diff ke lagu eksisting di server (`merge`):**
>   1. **`Emma`** (`Emma/yryryr.emma.arcpkg`, **ETR `10.9`**, `4.aff`) cocok digabung ke lagu server eksisting **`emma`** (`taiko`, FTR `11.7` oleh `AuRousKiNN`) — durasi & master audio berbeda (`126.77s` vs `132.63s`, korelasi PCM max **`0.17 @ -160 ms`**), sehingga **WAJIB memakai `audioOverride: true`** (`4.ogg` + `4_preview.ogg`).
>   2. **`End Time`** (`Nbatam4.EndTime.arcpkg`, **PST `2.5`, PRS `6.5`, FTR `9.1`**, `0/1/2.aff`) melengkapi lagu server eksisting **`endtime`** (`single`, yang saat ini `[0, 1, 2].aff`-nya masih dummy `rating: 0` dan hanya memiliki BYD `10.5` `3.aff` `Xitryne`) — **PERHATIAN:** audio arsip (`137.99s`) dan audio server (`138.67s`) memiliki korelasi PCM max hanya **`0.232 @ -720 ms`**; karena native client hanya mendukung `audioOverride` di slot **`3`** (vanilla) & **`4`** (**Patch 50**), perlu penyesuaian offset / resinkronisasi `base.ogg` untuk `[0, 1, 2]` atau konfirmasi strategi merge!
> - **`1` kolisi judul lagu namun BERBEDA komposer (BUKAN duplikat):** **`Nbatam4.Evanescent.arcpkg`** adalah **`LeaF - Evanescent`** (*BMS / Phigros*, `4` diff `3.5 / 5.5 / 8.4 / 9.5`, `131.47s`), **berbeda total** dari `evanescent` eksisting di server (`stuv + qfeileadh`, `167.68s`, korelasi PCM `0.013`). Wajib diberi Song ID berbeda (mis. **`evanescent_leaf`** / **`evanescentleaf`**).
> - **`1` lagu memiliki 2 versi arsip internal:** **`Chronophobia`** (`xi vs かねこちはる`, *In Falsus*) memiliki versi terbaru **`yryryr.chronophobi4.arcpkg`** (**BYD `11.9`**, `11+`) dan folder **`old ver/yryryr.chronophobiaold.arcpkg`** (**BYD `11.8`**) — audio `cro.ogg` & `bg.jpg` identik byte-per-byte, namun versi `old ver` menyimpan jacket resolusi penuh **`2000×2000`** (`1072.9 KB`) vs `500×500` di versi baru!
> - **`2` lagu resmi *In Falsus* baru** tersedia (`Chronophobia` BYD `11.9` & `Cold Sea` PST `5.5`/PRS `7.8`/FTR `9.8`/INS `10.8`) untuk memperkaya pack **`infalsus`** (kini berisi `tokonagi`, `hollow`, `codeleviathan`, `latentduality`).
> - **`1` arsip butuh remap file `.aff` & konfirmasi `ratingPlus`:** `Jotar069.memoire.arcpkg` menulis **`Beyond 11` (`11.4`)** di `project.arcproj`, namun nama file chart-nya **`2.aff`** (harus di-remap ke **`3.aff`** saat import agar menjadi BYD `11.4`, dan `ratingPlus: false` karena `< .8` di Lv. `11`).
> - **`1` arsip memiliki timestamp negatif `t < 0` pada note/timing:** `Nbatam4.MARENOIA.arcpkg` (`0.aff` memiliki `timing(-3530)`, `timing(-1,20000)`; `1.aff` `timing(-4000)`, `timing(-3530,999999)`; `2.aff` `timing(-4000,999999)` + **`arc(-3000,0,...)`** + `noclip`).
> - **Seluruh `10` lagu tidak menyertakan `preview.ogg`** (harus di-generate dari `base.ogg`), dan `Cold Sea` agak pelan (`mean = -13.1 dB`, disarankan boost ringan `+3 dB`).

---

## 1. Inventaris Lengkap 10 Paket Arsip (`1batch12`)

> *Catatan kolom `Side` & `Background`:* Kolom `Background` membedakan **`Vanilla`** (terverifikasi ada di `arcaea_7.1.0c.apk`), **`Custom`** (file BG non-vanilla di dalam arsip), dan **`Tidak ada`** (`None` di `.arcproj`).

| # | Nama File Arsip (Path) | ID Arsip | Judul & Artist | Diff & Rating/CC | Side (`.arcproj`) | Background Arsip | Length | Charter / Illustrator | Origin (Verifikasi Web/Tag) | Status Awal |
|---:|---|---|---|---|---|---|---:|---|---|---|
| 1a | `Chronophobia-...zip` :: `Chronophobia/yryryr.chronophobi4.arcpkg` | `chronophobi4` | **Chronophobia** — `xi vs かねこちはる` *(alias: `--:--:--「Calamity」`)* | BYD `11+` (`11.9`) | `1 (Conflict)` (`track: arcana`) | **Custom:** `bg.jpg` (`1000×750` RGB JPG) | `2:36` (`156.03s`) | `yryryr` *(Jacket: `-`)* | ***In Falsus*** | **Versi Utama**; jacket **`500×500`**; BG `<1080p`; `77× zero_arc_at`, `tg_eq` (`name="free"`), `1× zero_bpm_le0`, **`>= 11.0`** |
| 1b | `Chronophobia-...zip` :: `Chronophobia/old ver/yryryr.chronophobiaold.arcpkg` | `chronophobiaold` | **Chronophobia** — `xi vs かねこちはる` | BYD `?` (`11.8`) | `1 (Conflict)` (`track: arcana`) | **Custom:** `bg.jpg` (`1000×750` RGB JPG, identik `1a`) | `2:36` (`156.03s`) | `yr:yr:yr` *(Jacket: `-`)* | ***In Falsus*** | **Versi Lama** (`178` baris beda vs `1a`, `cro.ogg` identik SHA `d7826671d8fd`), **punya jacket `2000×2000`!** |
| 2 | `Emma-...zip` :: `Emma/yryryr.emma.arcpkg` | `emma` | **Emma** — `BlackY feat. Risa Yuzuki` | ETR `10+` (`10.9`) | `1 (Conflict)` | **Custom:** `bgbgbg.jpg` (`1000×750` RGB JPG) | `2:07` (`126.77s`) | `yryryr` *(Jacket: `-`)* | ***Taiko no Tatsujin*** (`taiko`) | **MERGE ke server `emma`** (`4.aff`, **wajib `audioOverride: true`**); jacket **`454×453`** PNG RGBA; `24× zero_arc_at` |
| 3 | `Factorder(BYD)-...zip` :: `Factorder(BYD)/yryryr.factorder.arcpkg` | `factorder` | **Factorder** — `瀬名 feat. 梨雛` | BYD `10` (`10.5`) | `1 (Conflict)` (`track: arcana`) | **Custom:** `_Oei...jpg` (`1000×750` RGB JPG) | `2:25` (`144.83s`) | `yryryr` *(Jacket: `KUREHA`)* | ***Arcaea*** (*4th Contest / Extant Anima*) | Jacket PNG RGB (`1254×1254`); BG `<1080p`; `6× tg_eq` (`name`), `48× zero_arc_at`; custom `colors` |
| 4 | `Jotar069.memoire.arcpkg` | `memoire` | **Mémoire** — `Zekk` *(alias: `Fractured Mémories`)* | **BYD `11`** (`11.4`) *(file `.aff`: `2.aff`!)* | `2 (Colorless)` *(no explicit `side`; `particle/track: colorless`)* | **Vanilla (`arccreate_*`):** `arccreate_eden_light.jpg` (`1280×960` JPG) → `eden_light` | `2:34` (`153.72s`) | `Jotar069` *(Jacket: `柚葉わさ`)* | **Album / Arcaea Community** (*Zekk*) | **`2.aff` perlu remap $\to$ `3.aff`**; jacket `1081×1079` PNG RGBA; `6` `.lua`, `11× SC non-native`, `6× zero_arc_at`, preview `32.3s`, **`>= 11.0`** |
| 5 | `MARENYX(INS)-...zip` :: `MARENYX(INS)/yryryr.mareins.arcpkg` | `mareins` | **MARENYX** — `BlackY × Aoi` *(alias: `yryryr against. 丫尺`)* | **Inscribed `11`** (`11.4`, `alias=1`) | `1 (Conflict)` | **Custom:** `base.jpg` (`1920×1440` RGB JPG) | `2:45` (`165.08s`) | `yryryr` *(Jacket: `かえで《もみじの木》`)* | ***Arcaea*** (*Arcaea Next Stage*) | **`Inscribed 11`** (`3.aff` `legacy11: true, ratingClassAlias: 1`); `7× tg_eq`, `2× tg_comma`, `51× zero_arc_at`, BG `base.jpg` rename, **`>= 11.0`** |
| 6 | `Nbatam4.Cold_Sea.arcpkg` | `Cold_Sea` | **Cold Sea** — `Sakuzyo` *(alias: `nubatama¦κάτω από τα νερά`)* | PST `5` (`5.5`), PRS `7+` (`7.8`), FTR `9+` (`9.8`), **INS `10+`** (`10.8`) | `2 (Colorless)` | **Custom:** `arccreate_lephon-djruslan4ic.png` (`1920×1440` PNG RGBA) & slot 3 `arccreate-blender_beyond_light.jpg` (`1920×1440` JPG) | `2:35` (`155.04s`) | `Nbatam4` *(Jacket: `fixro2n, Vormis.`)* | ***In Falsus*** | **4 diff lengkap** (`[0..3]`); audio **`-13.1 dB`** agak pelan; `1341` notes INS (`1× groupalpha`, `126× zero_arc_at`); BG slot 0–2 PNG RGBA |
| 7 | `Nbatam4.EndTime.arcpkg` | `EndTime` | **End Time** — `Cres` *(alias: `影の上にいる魂`)* | PST `2` (`2.5`), PRS `6` (`6.5`), FTR `9` (`9.1`) | *(no explicit `side`; `track: rei, singleLine: light`)* | **Custom:** `bloom_light.jpg` (`1280×960` RGB JPG) | `2:18` (`137.99s`) | `Nbatam4` *(Jacket: `Taiyo Yamamoto`)* | ***BMS*** (juga di *SDVX* / *cytus* / *Arcaea Server* `endtime`) | **MERGE kandidat ke server `endtime`** (`0/1/2` dummy vs `3.aff` `Xitryne`), **audio beda offset (`corr 0.232 @ -720ms`)**; `min_t=-2001`, `1× tg_eq` |
| 8 | `Nbatam4.Evanescent.arcpkg` | `Evanescent` | **Evanescent** — `LeaF` *(alias: `射干玉 ↑超越↑`)* | PST `3` (`3.5`), PRS `5` (`5.5`), FTR `8` (`8.4`), ETR `9` (`9.5`) | `0 (Light)` | **Custom:** `nisemono_light.png` (`1920×1440` PNG RGBA) | `2:11` (`131.47s`) | `Nbatam4` *(Jacket: `Optie`)* | ***BMS* (*Sen-Goku* / *Doppelgänger*) / *Phigros*** | **BUKAN duplikat** `evanescent` server (`stuv + qfeileadh`); jacket **`384×384`** (`<512px`); BG PNG RGBA; `45× zero_arc_at` |
| 9 | `Nbatam4.MARENOIA.arcpkg` | `MARENOIA` | **MARENOIA** — `LeaF` *(alias: `efialtis`)* | PST `4` (`4.0`), PRS `6` (`6.0`), FTR `9` (`9.0`) | *(no explicit `side`; `note/particle/accent: conflict, track: tempestissimo`)* | **Custom:** `malefisole.jpg` (`1920×1440` RGB JPG) | `2:34` (`154.14s`) | `Nbatam4` *(Jacket: `Optie & Fiz`)* | ***BMS* (*MARENOL* counterpart)** | **Timestamp negatif `t < 0`** di `0/1/2.aff` (`-4000`, `arc(-3000,0)`) + `noclip` + `999999` + `1× zero_bpm_gt0` + `46× zero_arc_at`; jacket `500×500` |
| 10 | `彩(Aya)-...zip` :: `彩(Aya)/yryryr.aya.arcpkg` | `aya` | **彩** *(Aya)* — `MisoilePunch♪` *(alias: `丫尺`)* | FTR `10+` (`10.9`) | `0 (Light)` | **Custom:** `file.png` (`1448×1086` PNG RGB) | `2:45` (`165.01s`) | `yryryr` *(Jacket: `-`)* | ***CYTUS II*** (`Rin`, `cytusii`) | BG PNG RGB `1448×1086` (upscale `1920×1440` + JPG); `38× zero_arc_at`, `12× zero_bpm_gt0` |

---

## 2. Analisis Duplikat, Merge ke Server & Kolisi Judul

### A. Penambahan Slot Difficulty ke Lagu Eksisting di Server
| Target Lagu Server | Slot Eksisting Server | Tambahan dari Batch 12 | Verifikasi Audio PCM & Rekomendasi |
|---|---|---|---|
| **`emma`** (*Emma*, `BlackY feat. Risa Yuzuki`, pack `taiko`, `bg: prelude_conflict`, `side: 1`) | Dummy `[0, 1].aff` + **FTR `11+` (`11.7`)** oleh `AuRousKiNN` (`2.aff`) | **`Emma/yryryr.emma.arcpkg`** $\to$ **ETR `10+` (`10.9`)** oleh `yryryr` (`4.aff`, `offset: -135`) | Audio arsip (`126.77s`, `48 kHz`, SHA `acc336b47aeb`, `-11.0 dB`) **berbeda master/cut** dengan `emma/base.ogg` server (`132.63s`, `-10.8 dB`, **korelasi PCM max hanya `0.17 @ -160 ms`**). **Wajib gabung memakai `audioOverride: true`** (`4.ogg` + `4_preview.ogg` dengan **Patch 50**). |
| **`endtime`** (*End Time*, `Cres.`, pack `single`, `bg: endtime`, `side: 1`) | Dummy **`[0, 1, 2].aff` (`rating: 0`)** + **BYD `10+` (`10.5`)** oleh `Xitryne` (`3.aff`) | **`Nbatam4.EndTime.arcpkg`** $\to$ **PST `2.5` (`0.aff`), PRS `6.5` (`1.aff`), FTR `9.1` (`2.aff`)** oleh `Nbatam4` | Audio arsip (`137.99s`, `-10.6 dB`, `44.1 kHz`) berbeda sinkronisasi dengan `endtime/base.ogg` server (`138.67s`, `-11.0 dB`, **korelasi PCM max hanya `0.232 @ -720 ms`**). **Perhatian:** Native client (`libcocos2dcpp.so`) **hanya mendukung `audioOverride` pada slot `3` & `4`**, tidak pada slot `0/1/2`!<br>**Opsi penanganan (pilih saat konfirmasi):**<br>1. **Tukar pemilik `base.ogg` (Direkomendasikan bila audio sama hanya beda cut):** Gunakan `End_Time_KLICKAUD.ogg` sebagai `base.ogg` (cocok langsung untuk `[0, 1, 2].aff`), lalu pindahkan `endtime/base.ogg` lama ke **`3.ogg` (`3_preview.ogg`) dengan `"audioOverride": true`** pada slot BYD `3` `Xitryne` (seperti `rabbitintheblackroom`/`grievouslady`!) **ATAU** geser offset `3.aff`/`0-2.aff` bila tempo identik.<br>2. **Pisah Song ID baru** (mis. `endtime_nbatam4`) jika kedua versi audio memang berbeda aransemen/cut. |

### B. Kolisi Judul (BUKAN Duplikat)
- **`Nbatam4.Evanescent.arcpkg` vs Server `evanescent`:**
  - Server `evanescent`: **`stuv + qfeileadh`** (`167.68s`, `bg: eden_light`, FTR `9.9`).
  - Batch 12 `Nbatam4.Evanescent.arcpkg`: **`LeaF - Evanescent`** (`131.47s`, `bg: nisemono_light.png`, 4 diff `3.5 / 5.5 / 8.4 / 9.5`), **korelasi PCM `0.013`**.
  - **Tindakan:** Import sebagai **lagu baru terpisah** dengan ID baru **`evanescent_leaf`** (atau `evanescentleaf`).

### C. Duplikat Internal 2 Versi (`Chronophobia`)
- `Chronophobia/yryryr.chronophobi4.arcpkg` (BYD `11+`, CC **`11.9`**, `lines=2760`, `notes=1493`, `offset=60`, `charter=yryryr`, alias `--:--:--「Calamity」`) vs `Chronophobia/old ver/yryryr.chronophobiaold.arcpkg` (BYD `?`, CC **`11.8`**, `lines=2792`, `notes=1490`, `offset=50`, `178` baris berbeda).
- Keduanya memiliki audio `cro.ogg` & `bg.jpg` yang sama persis; perbedaannya versi **old ver memiliki jacket `2000×2000` (`1072.9 KB`)** sedangkan `chronophobi4` memakai `500×500` (`141.1 KB`).
- **Rekomendasi:** Gunakan chart & metadata terbaru **`chronophobi4`** (**BYD `11.9`**), namun **ambil jacket `2000×2000` dari `old ver/base.jpg`**.

---

## 3. Audit Teknis Chart, `ratingPlus` & Anomali `.aff` (`AGENTS.md`)

### A. Temuan Metadata, Remap & Aturan `ratingPlus`
1. **Validasi `ratingPlus` (`Check 1`):**
   - `Chronophobia` (`chronophobi4`): `11.9` BYD $\to$ `rating: 11, ratingPlus: true` (`>= .8` di Lv. `11`).
   - `Mémoire` (`Jotar069`): `11.4` BYD $\to$ `rating: 11, ratingPlus: false`.
   - `MARENYX` (`yryryr`): `11.4` Inscribed (`ratingClass: 3, legacy11: true, ratingClassAlias: 1`) $\to$ `rating: 11, ratingPlus: false`.
   - `Cold Sea`: PST `5.5` (`5`), PRS **`7.8` (`7+`, `ratingPlus: true`)**, FTR **`9.8` (`9+`, `ratingPlus: true`)**, INS **`10.8` (`10+`, `ratingPlus: true`, `ratingClassAlias: 1`)**.
   - `Emma`: ETR **`10.9` (`10+`, `ratingPlus: true`)** (disimpan di `4.aff` `emma`).
   - `彩 (Aya)`: FTR **`10.9` (`10+`, `ratingPlus: true`)**.
   - `Factorder`: BYD `10.5` (`10`, `ratingPlus: false`).
   - `End Time` (`Nbatam4`): PST `2.5` (`2`), PRS `6.5` (`6`), FTR `9.1` (`9`).
   - `Evanescent` (`LeaF`): PST `3.5` (`3`), PRS `5.5` (`5`), FTR `8.4` (`8`), ETR `9.5` (`9`).
   - `MARENOIA`: PST `4.0` (`4`), PRS `6.0` (`6`), FTR `9.0` (`9`).
2. **Remap Nama File Chart `Mémoire`:** Arsip menuliskan `Beyond 11` (`11.4`) pada `.arcproj`, namun menyimpan file sebagai `2.aff`. Saat import sebagai BYD, salin menjadi **`3.aff`** dan buat placeholder `0/1/2.aff`.
3. **Placeholder `[0, 1, 2].aff` Wajib:** `Factorder`, `MARENYX`, `Mémoire`, dan `Chronophobia` memerlukan dummy `0/1/2.aff`; `彩 (Aya)` memerlukan dummy `0/1.aff`; sementara `Evanescent (LeaF)` (`[0, 1, 2, 4].aff`), `Cold Sea` (`[0, 1, 2, 3].aff`), dan `MARENOIA` (`[0, 1, 2].aff`) tidak butuh dummy tambahan.

### B. Pelanggaran & Anomali `.aff` / `.lua` / `.sc.json` (`Check 3, 4, 6`)
| Lagu & File | Anomali Terdeteksi | Penanganan Wajib Saat Import (`celest-audit --fix` + Normalisasi) |
|---|---|---|
| **`Nbatam4.MARENOIA` (`0.aff`, `1.aff`, `2.aff`)** | - **`0.aff`**: `timing(-3530,136.00)`, `timing(-1,20000.00)` (**`2×` timing `t < 0`**)<br>- **`1.aff`**: `timing(-3530)`, `timing(-4000)`, `timing(-3530,999999.00)` (**`3×` timing `t < 0`**)<br>- **`2.aff`**: `timing(-4000,999999.00)` (`2×`), **`arc(-3000,0,...)`** (**note/trace `t < 0`!**), `noclip` di `timinggroup`, `1× zero_bpm_gt0`, `2× neg_bpm`, `32× zero_arc_at` (`1.aff` juga punya `14× zero_arc_at`) | - **Audit manual / geser `AudioOffset` atau clamp `t < 0` $\to$ `t = 0`** (`Check 3`: dilarang `t < 0` sebelum `t=0`! Khusus `arc(-3000,0,...)` berada di `timinggroup` decoy pre-start `-4000ms` — cek apakah aman di-clamp/hapus sebelum `t=0`)<br>- Strip `noclip` di `timinggroup`<br>- Perpanjang `14×` (`1.aff`) + `32×` (`2.aff`) `zero_arc_at` $\to$ `+1 ms` |
| **`Chronophobia` (`chronophobi4/3.aff`)** | - **`1× zero_bpm_le0`**: `timing(0,0.00,4.00);` di `timinggroup` (`t=0`)<br>- **`77× zero_arc_at`** (termasuk `249× zero_arc_pure`)<br>- **`1× tg_eq`**: `timinggroup(name="free"){`<br>- `5× zero_bpm_gt0` (di `t=1, 3150, 140333, 142467`), `52× neg_bpm`, `3.sc.json` | - Ganti `timing(0,0.00,4.00)` ($t \le 0$) $\to$ `base_bpm` (`225.00`); pertahankan `0.00` BPM di `t > 0`<br>- Perpanjang `77× zero_arc_at` $\to$ `+1 ms`, pertahankan `249× zero_arc_pure`<br>- Strip `name="free"` $\to$ `timinggroup(){` & hapus `3.sc.json` |
| **`Jotar069.memoire` (`2.aff` $\to$ `3.aff`)** | - **`6× zero_arc_at`** (termasuk `523× zero_arc_pure`)<br>- **`11× SC non-native`** (`fxhit: 9`, `intro: 2`)<br>- **`6` `.lua`** + `2.sc.json` + sprite `Scenecontrol/*.png` | - Perpanjang `6× zero_arc_at` $\to$ `+1 ms`<br>- Strip `11× SC non-native`, `2.sc.json`, `.lua`, & folder `Scenecontrol/*` |
| **`MARENYX(INS)` (`3.aff`)** | - **`51× zero_arc_at`** (+ `310× zero_arc_pure`)<br>- **`7× tg_eq`, `2× tg_comma`** (`name="js",noinput`, `name="blink",noinput`, dll.)<br>- `15× neg_bpm`, `3.sc.json` | - Perpanjang `51× zero_arc_at` $\to$ `+1 ms`<br>- Strip `name="..."` (sisakan `noinput` pada `js` & `blink`, yang lain $\to$ `timinggroup(){`), hapus `3.sc.json` |
| **`Factorder(BYD)` (`3.aff`)** | - **`48× zero_arc_at`** (+ `161× zero_arc_pure`)<br>- **`6× tg_eq`** (`name="11"`..`name="t"`), `3.sc.json` | - Perpanjang `48× zero_arc_at` $\to$ `+1 ms`<br>- Strip `name="..."` $\to$ `timinggroup(){`, hapus `3.sc.json` |
| **`Nbatam4.Cold_Sea` (`0..3.aff`)** | - **`126× zero_arc_at`** (`1.aff: 2`, `2.aff: 20`, `3.aff: 104`)<br>- `1× groupalpha` (`3.aff`) + `0..3.sc.json` | - Perpanjang `126× zero_arc_at` $\to$ `+1 ms`<br>- Strip `groupalpha` & hapus `*.sc.json` |
| **`Nbatam4.EndTime` (`0..2.aff`)** | - **`19× zero_arc_at`** (`1.aff: 2`, `2.aff: 17`)<br>- **`min_t = -2001`**: `timing(-2001,180.00)` di `0/1/2.aff` & `timing(-2000,90.00)` di `0/2.aff` (**timestamp negatif!**)<br>- `1× tg_eq` (`1.aff`: `arcresolution=1.5`) | - **`--fix` / normalisasi wajib** pada `timing(-2001)` & `timing(-2000)` (`t < 0` dilarang pada native `AffParser` / `Check 3`)<br>- Strip `arcresolution=1.5`, perpanjang `19× zero_arc_at` $\to$ `+1 ms` |
| **`Nbatam4.Evanescent` (`0,1,2,4.aff`)** | - **`45× zero_arc_at`** (`1.aff: 1`, `4.aff: 44`) | - Perpanjang `45× zero_arc_at` $\to$ `+1 ms` (`0.aff` & `2.aff` sudah bersih) |
| **`彩 (Aya)` (`2.aff`)** | - **`38× zero_arc_at`**, `12× zero_bpm_gt0`, `2.sc.json` | - Perpanjang `38× zero_arc_at` $\to$ `+1 ms`, pertahankan `0.00` BPM `t>0`, hapus `2.sc.json` |
| **`Emma` (`4.aff`)** | - **`24× zero_arc_at`** | - Perpanjang `24× zero_arc_at` $\to$ `+1 ms` |

---

## 4. Audit Aset Gambar & Konfirmasi Wajib Chart `>= 11.0` (`Check 2`)

### A. Jacket yang Memerlukan Resize / Upscale / Konversi Format
Standar server wajib 4 file JPEG RGB per lagu (`base.jpg` `512×512`, `base_256.jpg` `256×256`, `1080_base.jpg` `768×768`, `1080_base_256.jpg` `384×384`):
- **Wajib Swin2SR 4× Upscale (`< 512px`):**
  - `Nbatam4.Evanescent`: `IMG_2468.jpg` **`384×384`** (`45.8 KB`) $\to$ wajib Swin2SR 4×.
  - `Emma`: `ja.png` **`454×453`** (**PNG RGBA**, non-square 1px) $\to$ jika tidak memakai jacket eksisting `emma` server, crop persegi & Swin2SR 4× (`jacketOverride: true` untuk ETR).
  - `Nbatam4.MARENOIA`: `IMG_2445.jpg` **`500×500`** (`45.5 KB`) $\to$ upscale ke `768×768` (atau Swin2SR 4× agar tajam).
  - `Chronophobia` (`chronophobi4`): jacket di arsip baru hanya `500×500`, **gunakan `old ver/base.jpg` `2000×2000` (`1072.9 KB`)** sehingga tidak perlu upscale!
- **Wajib Konversi `PNG` $\to$ `JPEG RGB`:**
  - `Jotar069.memoire`: `image.png` (`1081×1079` **PNG RGBA**, selisih 2px non-square) $\to$ center crop `1079×1079` + konversi JPEG RGB.
  - `Factorder(BYD)`: `file_...png` (`1254×1254` **PNG RGB**) $\to$ konversi JPEG RGB.
- **Downscale Standar (Sudah JPG RGB $\ge 700\text{px}$):**
  - `Nbatam4.Cold_Sea`: `IMG_3275.jpg` (`543×543`, `75.3 KB`) & **`Jacket_coldsea.jpg` (`800×800`, `255.6 KB`, khusus INS)** — disarankan pakai `Jacket_coldsea.jpg` atau set `jacketOverride: true` pada slot `3`.
  - `Nbatam4.EndTime`: `a2868570542_1x1_700.jpg` (`700×700`, `62.6 KB`) $\to$ jika digabung ke server `endtime`, bisa tetap pakai jacket `endtime` eksisting di server.
  - `MARENYX(INS)`: `1080_base.jpg` (`768×768` RGB JPG) $\to$ generate downscale `512/384/256`.
  - `彩 (Aya)`: `3F.jpg` (`1000×1000` RGB JPG) $\to$ generate 4 ukuran standar.

### B. Background (`arccreate_*` Substitusi, `PNG` $\to$ `JPG`, & Upscale `1080p`)
1. **Substitusi `arccreate_*` $\to$ Vanilla APK (`Check 2`):**
   - `Jotar069.memoire`: `arccreate_eden_light.jpg` $\to$ **`eden_light`** (dengan `bg_inverse: eden_conflict`) *(atau konfirmasi jika ingin BG lain karena `>= 11.0`)*.
2. **Custom BG Perlu Upscale ke `1920×1440` &/atau Konversi `PNG` $\to$ `RGB JPG`:**
   - `Chronophobia`: `bg.jpg` (`1000×750` RGB JPG) $\to$ **upscale `1920×1440`** menjadi **`chronophobia.jpg`**.
   - `Factorder(BYD)`: `_Oei...jpg` (`1000×750` RGB JPG) $\to$ **upscale `1920×1440`** menjadi **`factorder.jpg`**.
   - `Emma`: `bgbgbg.jpg` (`1000×750` RGB JPG) — jika digabung ke server `emma`, tetap gunakan BG server **`prelude_conflict`** *(atau `bgbgbg.jpg` di-upscale khusus jika diinginkan)*.
   - `Nbatam4.EndTime`: `bloom_light.jpg` (`1280×960` RGB JPG; tidak ada di APK vanilla) — jika digabung ke `endtime`, tetap gunakan BG server **`endtime`** *(atau upscale ke `1920×1440` bila dipisah lagu baru)*.
   - `彩 (Aya)`: `file.png` (`1448×1086` **PNG RGB**) $\to$ **upscale `1920×1440` + JPEG RGB** menjadi **`aya.jpg`**.
   - `Nbatam4.Evanescent`: `nisemono_light.png` (`1920×1440` **PNG RGBA**, `3.29 MB`) $\to$ konversi JPEG RGB menjadi **`evanescent_leaf.jpg`** *(atau `nisemono_light.jpg`)*.
   - `Nbatam4.Cold_Sea`: `arccreate_lephon-djruslan4ic.png` (`1920×1440` **PNG RGBA**) & `arccreate-blender_beyond_light.jpg` (`1920×1440` RGB JPG) $\to$ konversi PNG ke JPEG RGB **`coldsea.jpg`** (atau pakai vanilla `lephon` / `blender_beyond` — catat slot 3 INS memakai `arccreate-blender_beyond_light.jpg`).
   - `MARENYX(INS)`: `base.jpg` (`1920×1440` RGB JPG) $\to$ **rename wajib** menjadi **`marenyx.jpg`** (karena nama `base.jpg` akan bertabrakan di `assets/img/bg/1080/`!).
   - `Nbatam4.MARENOIA`: `malefisole.jpg` (`1920×1440` RGB JPG, `847 KB`) $\to$ sudah `1080p` RGB JPG (`marenoia.jpg` / `malefisole.jpg`).

### C. Konfirmasi Wajib Chart `Rating >= 11.0` (`AGENTS.md` Check 2)
| Lagu | CC & Diff | BG / Track / `side` di Arsip | Poin Konfirmasi ke Pengguna |
|---|---|---|---|
| **Chronophobia** (`chronophobi4`) | `11.9` BYD (`11+`, `ratingPlus: true`) | Custom `bg.jpg` (`1000×750`), `side: 1`, `track: arcana` | Konfirmasi: gunakan chart `chronophobi4` (`11.9`) + jacket `2000×2000` dari `old ver`, pack **`infalsus`** (karena lagu resmi *In Falsus*), dan upscale `bg.jpg` $\to$ `chronophobia.jpg`? *(Sekaligus apakah masuk `chapter1_tokonagi.json` Step 65–68?)* |
| **MARENYX** (`mareins`) | `11.4` **Inscribed `11`** (`3.aff`, `legacy11: true, ratingClassAlias: 1`) | Custom `base.jpg` (`1920×1440`), `side: 1` | Konfirmasi: rename `base.jpg` $\to$ `marenyx.jpg`, pack (**`single`** vs **`base`**), serta apakah custom `arc`/`trace` colors dipertahankan / normalisasi vanilla? |
| **Mémoire** (`Jotar069.memoire`) | `11.4` **BYD `11`** (`ratingPlus: false`, perlu remap `2.aff` $\to$ `3.aff`) | **Tidak ada `side` eksplisit** di `.arcproj` (`colorless` particle/track) + **`arccreate_eden_light.jpg`** | **Wajib konfirmasi:** `side` (`2` Colorless vs `0` Light), BG (**`eden_light`** / `eden_conflict` vs custom lain), dan pack (**`single`** vs lainnya). |

---

## 5. Audit Audio: Loudness & Rekomendasi Jendela `preview.ogg` (`15–25s`)

Seluruh 10 lagu di Batch 12 tidak menyertakan file `preview.ogg`, sehingga akan dipotong dari `base.ogg` (`15–25s` dengan fade-in/out 1.5s) saat import:

| Lagu | Durasi | `mean_db` | `audioPreview` Arsip | Status Preview & Rekomendasi |
|---|---:|---:|---|---|
| **Cold Sea** (`Cold_Sea`) | `155.04s` | **`-13.1 dB`** *(Agak Pelan!)* | `113103–133103` (`20.0s`) | **Disarankan boost `+3 dB` + limiter**; jendela `113103–133103` (`20.0s`) valid (puncak RMS: `78256–98256`) |
| **Emma** (`yryryr.emma` ETR) | `126.77s` | `-11.0 dB` *(Lv. 10.9)* | `20180–47927` (**`27.7s`** `> 25s`) | Wajib `4.ogg` + `4_preview.ogg` (`audioOverride: true`, boost ringan `+1.5 dB`), potong preview ke **`39262–59262` (`20.0s`)** (atau `20180–40180`) |
| **MARENYX** (`mareins`) | `165.08s` | `-10.6 dB` *(Lv. 11.4)* | `32615–50769` (`18.2s`) | Pertimbangkan boost `+1.5–2 dB` untuk boss/Lv.11+; `32615–50769` valid |
| **End Time** (`Nbatam4`) | `137.99s` | `-10.6 dB` | `92666–112666` (`20.0s`) | Mengikuti strategi merge ke `endtime` (`base.ogg` vs `3.ogg` override) |
| **Factorder** (`factorder`) | `144.83s` | `-10.4 dB` | `102850–119643` (`16.8s`) | Jendela **`102850–119643` (`16.8s`)** valid |
| **Evanescent** (`Nbatam4` / `LeaF`) | `131.47s` | `-9.9 dB` | `87931–107984` (`20.05s`) | Jendela **`87931–107984` (`20.05s`)** valid |
| **Chronophobia** (`chronophobi4`) | `156.03s` | `-9.4 dB` *(Lv. 11.9)* | `80658–106200` (**`25.5s`** `> 25s`) | Pertimbangkan boost ringan `+1 dB` (Lv. 11.9); potong preview ke **`80658–100658` (`20.0s`)** |
| **彩 (Aya)** (`aya`) | `165.01s` | `-8.7 dB` | `70588–93177` (`22.6s`) | Jendela **`70588–93177` (`22.6s`)** valid |
| **Mémoire** (`Jotar069.memoire`) | `153.72s` | `-8.3 dB` | `22911–55244` (**`32.3s`** `> 25s`) | Wajib potong preview ke **`23281–43281` (`20.0s`)** |
| **MARENOIA** (`Nbatam4`) | `154.14s` | `-7.8 dB` | `64852–84861` (`20.0s`) | Audio sudah cukup keras; jendela **`64852–84861` (`20.0s`)** valid |

---

## 6. Usulan Pemetaan Awal Batch 12 (Menunggu Konfirmasi User)

| Song ID Usulan | Pack (`set`) Usulan | Slot Diff & CC | `side` | BG / `bg_inverse` Usulan | Hal yang Perlu Dikonfirmasi |
|---|---|---|---|---|---|
| **`chronophobia`** | **`infalsus`** | **`3.aff` BYD `11+` (`11.9`)** *(+ dummy `0/1/2`)* | `1` *(Conflict)* | Custom **`chronophobia.jpg`** (`1920×1440` upscale) | Gunakan `chronophobi4` + jacket `2000×2000` `old ver`, pack `infalsus`, `zero_bpm` `t=0` $\to$ `225.00`, & apakah ditambah ke `chapter1_tokonagi.json`? |
| **`coldsea`** | **`infalsus`** | **`0.aff` `5.5` / `1.aff` `7.8` (`7+`) / `2.aff` `9.8` (`9+`) / `3.aff` `10.8` (`10+`, INS `alias=1`)** | `2` *(Colorless)* | Custom **`coldsea.jpg`** (`1920×1440`) *(slot 3 opsional `arccreate-blender_beyond_light`)* | Pack (`infalsus` vs `single`), BG slot `0–2` vs `3`, & `jacketOverride` slot `3` (`800×800`). |
| **`emma`** *(merge)* | **`taiko`** *(eksisting)* | Tambah **`4.aff` ETR `10+` (`10.9`)** (`yryryr`) | `1` *(eksisting)* | **`prelude_conflict`** *(eksisting)* | Konfirmasi **`audioOverride: true`** (`4.ogg` + `4_preview.ogg`) + pakai jacket/BG eksisting `emma` vs `ja.png` (`jacketOverride`). |
| **`endtime`** *(merge)* | **`single`** *(eksisting)* | Isi **`0/1/2.aff` (`2.5`/`6.5`/`9.1`)** + pertahankan **`3.aff` BYD `10.5`** (`Xitryne`) | `1` *(eksisting)* | **`endtime`** *(eksisting)* | Audio berbeda (`corr=0.232`): pilih tukar `base.ogg` ke `End_Time_KLICKAUD.ogg` + jadikan slot `3` `Xitryne` memakai **`audioOverride: true` (`3.ogg`)**, atau resync `offset`, atau ID terpisah (`endtime_nbatam4`)? |
| **`factorder`** | **`single`** *(atau `base`?)* | **`3.aff` BYD `10.5`** *(+ dummy `0/1/2`)* | `1` *(Conflict)* | Custom **`factorder.jpg`** (`1920×1440` upscale) | Konfirmasi pack (`single`) & apakah dummy `0/1/2` tetap unrated (`rating: 0`). |
| **`marenyx`** | **`single`** | **`3.aff` INS `11` (`11.4`, `legacy11: true, alias: 1`)** *(+ dummy `0/1/2`)* | `1` *(Conflict)* | Custom **`marenyx.jpg`** (`1920×1440` dari `base.jpg`) | **Konfirmasi wajib `>= 11.0`**: pack (`single`), `Inscribed 11`, & BG `marenyx.jpg`. |
| **`memoire`** | **`single`** | **`3.aff` BYD `11` (`11.4`)** *(remap dari `2.aff` + dummy `0/1/2`)* | `2` *(Colorless)* *(konfirmasi!)* | Vanilla **`eden_light`** / **`eden_conflict`** | **Konfirmasi wajib `>= 11.0`**: remap `2.aff` $\to$ `3.aff`, `side` (`2` vs `0`), pack (`single`), & BG `eden_light`. |
| **`evanescent_leaf`** | **`single`** *(atau `phigros`?)* | **`0.aff` `3.5` / `1.aff` `5.5` / `2.aff` `8.4` / `4.aff` `9.5`** | `0` *(Light)* | Custom **`evanescent_leaf.jpg`** (`1920×1440` dari `nisemono_light.png`) | Konfirmasi Song ID baru (`evanescent_leaf` / `evanescentleaf`), pack, & Swin2SR 4× jacket (`384×384`). |
| **`marenoia`** | **`single`** | **`0.aff` `4.0` / `1.aff` `6.0` / `2.aff` `9.0`** | `1` *(Conflict)* | Custom **`marenoia.jpg`** (`1920×1440` dari `malefisole.jpg`) | Konfirmasi penanganan note/timing `t < 0` (`-4000..-1` & `arc(-3000,0)`) serta pack (`single`). |
| **`aya`** *(彩)* | **`cytusii`** | **`2.aff` FTR `10+` (`10.9`)** *(+ dummy `0/1`)* | `0` *(Light)* | Custom **`aya.jpg`** (`1920×1440` dari `file.png`) | Konfirmasi masuk pack **`cytusii`**. |
