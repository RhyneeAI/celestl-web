# Identifikasi & Audit Teknis Chart Batch 12 (`/home/luhung/Documents/Chart/1batch12`)

> **Status Dokumen:**
> - **Wave 1 (`#1`–`#10`) — SUDAH DI-IMPORT (`arcelest_2.4.0_release.apk`, `v2.4.0`; `chronophobia` jacket diganti ke versi berwarna di `v2.4.3`):** Seluruh 10 entri awal + merge official `Factorder`/`MARENYX` + BG invers (`bloom_conflict`, `nisemono_conflict`) + BG `malefisole` + restriksi `chapter1_tokonagi.json` telah dieksekusi via [`execute_import_batch12.py`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tools/execute_import_batch12.py).
> - **Wave 2 (`#11`–`#15`) — SUDAH DI-IMPORT (`arcelest_2.4.1_release.apk`, `v2.4.1`; CC `destruction321` BYD & `supernova` BYD disesuaikan di `v2.4.2`):** Seluruh **`5` arsip baru** (`achromaticcity`, `he4ven`, `destruction321` BYD merge, `tsuimochi`, `supernova` `[0..3]` + pindah BYD lama `12.3` ke ETR `[4]`) telah dieksekusi via [`execute_import_batch12_wave2.py`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tools/execute_import_batch12_wave2.py), teraudit bersih (`celest-audit --fix` 0 error, `554` lagu, `808` rated charts), serta ter-sync ke SQLite DB & `SongFileCache`. (`v2.4.2`: CC `destruction321` BYD `13.4 -> 13.0`, `supernova` BYD `13.3 -> 13.1`).
> - **Wave 3 / Final (`#16` — `Galaxy Collapse`) — SUDAH DI-IMPORT (`arcelest_2.4.10_release.apk`, `v2.4.10`):** **`Galaxy Collapse`** (`galaxycollapse`, pack `yue`, `side: 4`, `track: "tempestissimo"`, `bg: "touhou_boss"` `1920×1440`, difficulty baru **`Galaxy` / `[GLX]`** `13` (`13.5`) via **`legacybyd: "galaxy"`** / `ratingClassAlias: 2` **Patch 54**) telah dieksekusi via [`execute_import_galaxycollapse.py`](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tools/execute_import_galaxycollapse.py) dan lolos penuh `celest-audit --fix` (`556` lagu di DB `chart`, `809` rated charts).
> **Total Isi Direktori Saat Ini:** **16 entri Batch 12** (`Wave 1`: 10 lagu + `Wave 2`: 5 arsip + `Wave 3`: `Galaxy Collapse`).
> **Ringkasan Temuan Utama (Wave 1 + Wave 2):**
> - **Wave 2 (`5` arsip baru):**
>   - **`2` kandidat MERGE ke lagu eksisting di server:**
>     1. **`DESTRUCTION 3,2,1`** (`mope.destruction_321.arcpkg`, **`3.aff` BYD `13.4` + `狂.aff`/`蔵.aff` Chart Lab `32.1`**) cocok digabung ke **`destruction321`** eksisting (`phigros`, FTR `11.5` `AMORGZ, RED, REM`; slot `3` BYD & `4` ETR masih kosong) — korelasi PCM max **`0.8163 @ +4.0 ms`** (lagu identik!). Perlu konfirmasi rating `13.4` (tetap `13` atau dinormalisasi ke `12`/`12+`) serta apakah `狂`/`蔵` diikutkan ke slot `4`.
>     2. **`SUPERNOVA`** (`noitacretla.supernova.arcpkg`, **`0.aff` `7.0` / `1.aff` `9.75` / `2.aff` `11.75` / `3.aff` `13.35`**) cocok melengkapi **`supernova`** eksisting (`vstasis`, yang saat ini `[0, 1, 2].aff`-nya masih dummy `rating: 0` dan punya **BYD `12.3`** `Cycle Count:8266`) — korelasi PCM max **`0.9580 @ +4.9 ms`**. Slot `[0, 1, 2]` dapat diisi langsung (`7.0 / 9.8 / 11.8`), sementara `Encore 13.35` (`3.aff`) bisa masuk slot **`4` (ETR)** jika BYD `12.3` eksisting tetap dipertahankan!
>   - **`2` lagu baru pack `sdvx` (`MitsuneMuko`):** **`Achromatic City`** (*SOUND VOLTEX*, FTR `10.9`, `arccreate_yugamu.jpg` $\to$ `yugamu` atau `sdvx_conflict`) dan **`HE4VEN ～天国へようこそ～`** (*SOUND VOLTEX*, FTR **`11.0`** tanpa `side` eksplisit $\to$ **wajib konfirmasi `side` & BG**!).
>   - **`1` lagu baru `single` (`Fl00t`):** **`終望` (`tsuimochi`)** (*DanceRail3*, FTR `9.38` $\to$ `9.4`), audio **`-17.7 dB`** sangat pelan (**wajib boost `+6.5..8 dB`**) dan BG `tsuimochi.png` hanya **`492×369`** RGBA (**wajib Swin2SR 4×** atau ganti `single_conflict`).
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

## 1. Inventaris Lengkap 16 Paket Arsip (`1batch12`)

> *Catatan kolom `Side` & `Background`:* Kolom `Background` membedakan **`Vanilla`** (terverifikasi ada di `arcaea_7.1.0c.apk`), **`Custom`** (file BG non-vanilla di dalam arsip), dan **`Tidak ada`** (`None` di `.arcproj`). Baris `1a`–`15` sudah di-import (`v2.4.0`–`v2.4.2`); baris **`16`** (`Galaxy Collapse`) adalah penutup Batch 12 (**`v2.4.10`**).

| # | Nama File Arsip (Path) | ID Arsip | Judul & Artist | Diff & Rating/CC | Side (`.arcproj`) | Background Arsip | Length | Charter / Illustrator | Origin (Verifikasi Web/Tag) | Status |
|---:|---|---|---|---|---|---|---:|---|---|---|
| 1a–10 | *(Wave 1 Batch 12: `Chronophobia`, `Emma`, `Factorder`, `Mémoire`, `MARENYX`, `Cold Sea`, `End Time`, `Evanescent (LeaF)`, `MARENOIA`, `彩 (Aya)`)* | — | — | — | — | — | — | — | — | **SUDAH DI-IMPORT (`v2.4.0`)** |
| 11 | `mitsunemuko.greycity.arcpkg` | `greycity` | **Achromatic City** — `かめりあ feat. かめりあ` *(alias: `灰色刃 - Ashen Edge`)* | FTR `10+` (`10.9`) | `1 (Conflict)` | **Vanilla (`arccreate_*`):** `arccreate_yugamu.jpg` (`1280×960` JPG) $\to$ **`yugamu`** *(atau `sdvx_conflict`)* | `2:04` (`123.98s`) | `MitsuneMuko` *(Jacket: `あゆた feat. あゆた`)* | ***SOUND VOLTEX*** (*Ashed Wings*, `sdvx`) | **BARU (Wave 2)**; `previewEnd: 5000` (broken preview!); `13× SC non-native` (`bgcreate`/`bgshow`/`bghide`) |
| 12 | `mitsunemuko.he4ven.arcpkg` | `he4ven` | **HE4VEN ～天国へようこそ～** — `カモメサノエレクトリックオーケストラ` *(alias: `HIK4RI ~夢子の世界へ~ [RECHART]`)* | **FTR `11`** (`11.0`) | *(tidak ada `side` eksplisit; `particle: light`)* | **Custom:** `he4ven.jpg` (`1280×960` RGB JPG) | `2:01` (`121.49s`) | `MitsuneMuko` *(Jacket: `Aoi Tagami`)* | ***SOUND VOLTEX*** (`searchTags: sdvx`) | **BARU (Wave 2)**; **`>= 11.0` tanpa `side`**; `previewEnd: 5000`; `he4ven.jpg` perlu upscale `1080p`; `2.aff` bersih (`TimingPointDensityFactor: 2.0`, `1× zero_bpm_gt0`) |
| 13 | `mope.destruction_321.arcpkg` | `destruction 3,2,1` | **DESTRUCTION 3,2,1** — `Normal1zer vs. Broken Nerdz` *(alias: `APOLLØ Destroyer [γ]...`)* | **BYD `13`** (`13.4`) + **`狂` `32.1`** + **`蔵` `32.1`** | `1 (Conflict)` (`track: tempestissimo`) | **Custom:** `destruction321.jpg` (`541×406` RGB JPG) | `2:39` (`159.11s`) | `M.O.P.E vs. pMEo.(Frowre)` *(Jacket: `rN`)* | ***Phigros*** (`destruction321` di server) | **BARU (Wave 2)** — **MERGE kandidat ke server `destruction321`** (`corr 0.8163 @ +4ms`); `2× angley` float (`× 10`), `167× SC` (`groupalpha`, typo `enwidenlane`, 5-arg `trackhide/show`), aset arsip low-res (`369×369`, `541×406`) |
| 14 | `mope.tsuimochi.arcpkg` | `tsuimochi` | **終望** *(Shūbō)* — `Fl00t` *(alias: `壊滅的な。`)* | FTR `9` (`9.38` $\to$ `9.4`) | `1 (Conflict)` | **Custom:** `tsuimochi.png` (**`492×369` PNG RGBA**, `<480p`) | `2:20` (`140.08s`) | `pMEo.(Frowre)` *(Jacket: `-`)* | ***Indie / DanceRail3*** (`single`) | **BARU (Wave 2)**; audio **`-17.7 dB`** sangat pelan; BG `492×369` RGBA sangat kecil; jacket `1022×1026` non-square 4px; `2.aff` bersih (`offset: 320`, `4× zero_arc_pure`) |
| 15 | `noitacretla.supernova.arcpkg` | `supernova` | **SUPERNOVA** — `Kyotsugyon` *(HTML `<color>` tags di `.arcproj`)* | `0.aff` **`7`** (`7.0`), `1.aff` **`9+`** (`9.75`), **`2.aff` `11+` (`11.75`)**, **`3.aff` Encore `13` (`13.35`)** | `1 (Conflict)` | **Custom:** `supernova_bigimagesize.png` (`2560×1920` RGBA, `4` salinan identik `SHA 04ae53f4`) | `3:33` (`213.04s`) | `NOITACRETLA` *(Jacket: `Lumbud84 & AriaL`)* | ***vivid/stasis*** (`supernova` di server) | **BARU (Wave 2)** — **MERGE kandidat ke server `supernova`** (`corr 0.9580 @ +4.9ms`); **`>= 11.0`**; `<color=#...>` rich-text wajib strip; `3.aff` ada `tg max=miss...`, `trackdisplay(302,0)` (`>255`), `9× groupalpha`; jacket `500×500` |
| 16 | `Galaxy Collapse/galaxycollapse/` *(proyek folder + `YueTh.GalaxyCollapse.arcpkg`)* | `galaxycollapse` | **Galaxy Collapse** — `黒皇帝` | **Galaxy `13` (`13.5`)** *(slot `3` `legacybyd: "galaxy"`, arsip `?` / `69.69`)* | `4` *(Achromic / Lephon-4, `track: tempestissimo`)* | **Custom:** `Scenecontrol/touhou_boss.jpg` (`1280×960` PNG-in-JPG $\to$ `1920×1440` RGB JPG **`touhou_boss`**) | `6:50` (`410.13s`) | ``identitY Unconfirmed-\vunknown Error :  `e1311619` `` *(Jacket: `ポップル`)* | ***BMS / Touhou* (`YueTh` / `yue`)** | **SUDAH DI-IMPORT (`v2.4.10`, Final Batch 12)**; `9575` baris bersih (`1041` tap, `423` hold, `6856` arc, `1032` arctap, `6K` `enwidenlanes`), preview `329021–349021` (`20.0s`) |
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

*(Catatan: baris `1a`–`10` sudah selesai di-import di `v2.4.0`; fokus review kini pada baris **`11`–`15`** di atas.)*

---

## 2. Analisis Duplikat, Merge ke Server & Kolisi Judul (Wave 1 + Wave 2)

### A. Penambahan Slot Difficulty ke Lagu Eksisting di Server
| Target Lagu Server | Slot Eksisting Server | Tambahan dari Batch 12 | Verifikasi Audio PCM & Rekomendasi |
|---|---|---|---|
| **`emma`** *(Wave 1 — SUDAH MERGE)* | Dummy `[0, 1].aff` + FTR `11.7` (`AuRousKiNN`) | `Emma/yryryr.emma.arcpkg` $\to$ **ETR `10.9`** (`4.aff`) | Selesai (`v2.4.0`): `audioOverride: true` (`4.ogg` + `4_preview.ogg`). |
| **`endtime`** *(Wave 1 — SUDAH MERGE)* | Dummy `[0,1,2]` + BYD `10.5` (`Xitryne`) | `Nbatam4.EndTime` $\to$ **PST `2.5` / PRS `6.5` / FTR `9.1`** | Selesai (`v2.4.0`): swap `base.ogg` & pindahkan `Xitryne` ke `3.ogg` (`audioOverride: true`). |
| **`destruction321`** *(Wave 2 — BELUM MERGE)* (`phigros`, `bg: destruction321`, `side: 1`) | Dummy `[0, 1].aff` + **FTR `11.5`** (`2.aff`, `AMORGZ, RED, REM`) | **`mope.destruction_321.arcpkg`** $\to$ **`3.aff` BYD `13.4`** *(serta opsional `狂.aff` / `蔵.aff` `32.1`)* | Audio arsip (`159.11s`, `-12.9 dB`) vs `destruction321/base.ogg` (`159.10s`, `-9.9 dB`) identik dengan **korelasi PCM max `0.8163 @ +4.0 ms`**. Slot `3` (BYD) & `4` (ETR) masih kosong: dapat langsung merge `3.aff` ke slot `3` (`base.ogg` bersama + sesuaikan offset `+4ms`, atau `3.ogg` override). Konfirmasi apakah `13.4` dipertahankan / di-cap ke `12+`, dan apakah `狂.aff`/`蔵.aff` perlu masuk slot `4` (ETR) atau diabaikan. |
| **`supernova`** *(Wave 2 — BELUM MERGE)* (`vstasis`, `bg: supernova`, `side: 1`, `© Hajime`) | Dummy **`[0, 1, 2].aff` (`rating: 0`)** + **BYD `12.3`** (`3.aff`, `Cycle Count:8266`) | **`noitacretla.supernova.arcpkg`** $\to$ **`0.aff` `7.0`, `1.aff` `9.75` (`9.8`), `2.aff` `11.75` (`11.8`), `3.aff` Encore `13.35`** | Audio arsip (`213.04s`, `-11.2 dB`) vs `supernova/base.ogg` (`213.04s`, `-10.3 dB`) identik dengan **korelasi PCM max `0.9580 @ +4.9 ms`**. Karena slot `[0, 1, 2]` di server masih **dummy**, `[0, 1, 2].aff` cocok langsung mengisi PST `7.0`, PRS `9.8`, FTR `11.8` sambil tetap menjaga **`3.aff` BYD `12.3`** eksisting, sedangkan **`Encore 13.35`** (`3.aff` dari arsip) dapat dialihkan ke slot **`4` (ETR)** *(atau konfirmasi jika mengganti slot `3`)*. |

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

- **Wave 2 (`5` arsip baru):**
  - **`mitsunemuko.greycity`**: FTR `10.9` $\to$ `rating: 10, ratingPlus: true` (`>= .7` di Lv. `10`). Perlu dummy `0/1.aff`.
  - **`mitsunemuko.he4ven`**: FTR `11.0` $\to$ `rating: 11, ratingPlus: false` (`< .8` di Lv. `11`). Perlu dummy `0/1.aff`.
  - **`mope.destruction_321`**: `3.aff` `13.4` (`BYD`) + `狂.aff`/`蔵.aff` `32.1` (`Chart Lab`) $\to$ **Konfirmasi**: apakah dibiarkan `13.4` (`rating: 13`) atau dinormalisasi ke `12+`/`12.x` (`<13`) sesuai batas standar server; dan `狂.aff` vs `蔵.aff` jika masuk slot `4` (`ETR`).
  - **`mope.tsuimochi`**: FTR `9.38` $\to$ dibulatkan **`9.4`** (`rating: 9, ratingPlus: false`). Perlu dummy `0/1.aff`.
  - **`noitacretla.supernova`**:
    - `0.aff` `7.0` $\to$ `rating: 7, ratingPlus: false`
    - `1.aff` `9.75` $\to$ **`9.8`** (`rating: 9, ratingPlus: true`)
    - `2.aff` **`11.75`** $\to$ **`11.8`** (**`ratingPlus: true`** karena `>= .8` di Lv. `11`, `legacy11` opsional)
    - `3.aff` **`13.35`** $\to$ **`13.4`** (`rating: 13` atau disesuaikan jika di-cap; **rekomendasi masuk slot `4` ETR** jika BYD `3.aff` `Cycle Count:8266` dipertahankan!)
    - **Strip tag `<color=#...>`** dari `title`, `composer`, `charter`, `difficulty`, `alias` di `project.arcproj`.
- **Wave 3 / Final (`Galaxy Collapse`):**
  - **`galaxycollapse`**: Slot `3` memakai difficulty custom baru **`"Galaxy"` (`[GLX]`)** via **`"legacybyd": "galaxy"`** / **`"ratingClassAlias": 2`** (Patch 54 `v2.4.10`), constant **`13.5`** (`rating: 13`, `ratingPlus: false`), disertai dummy wajib `0/1/2.aff` dan entries `unlocks` `[0, 1, 2]` saja (dilarang `ratingClass: 3` di `unlocks`).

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
| **`Emma` (`4.aff`)** | - **`24× zero_arc_at`** | - *(Selesai `v2.4.0`)* Perpanjang `24× zero_arc_at` $\to$ `+1 ms` |
| **`mitsunemuko.greycity` (`2.aff`)** *(Wave 2)* | - **`13× SC non-native`** (`bgcreate`, `bgsetlayer`, `bgshow`, `bghide`) | - Strip seluruh `13×` SC ArcCreate non-native (`bg*`); `69× zero_arc_pure` tetap dipertahankan |
| **`mitsunemuko.he4ven` (`2.aff`)** *(Wave 2)* | - `1× zero_bpm_gt0` (visual stop), `22× zero_arc_pure`, `TimingPointDensityFactor:2.0` | - Sudah bersih dan kompatibel native `v1.9.3+` (tidak ada pelanggaran fatal) |
| **`mope.destruction_321` (`3.aff`, `狂.aff`, `蔵.aff`)** *(Wave 2)* | - **`2× tg_eq`**: `angley=-10.00`, `angley=10.00` (derajat float)<br>- **`167× SC`** per file: `groupalpha` non-native, **typo `enwidenlane`** (kurang `s`), serta `trackhide(100,0,1)` / `trackshow(100,0,1)` 5-argumen + `*.sc.json`<br>- `5× camera()`, `3× neg_bpm`, `~150× zero_arc_pure` | - Skalakan `angley` $\times 10 \to$ **`angley-100` & `angley100`** (`0.1°` native)<br>- Strip `groupalpha` & argumen ekstra `trackhide/show`, perbaiki `enwidenlane` $\to$ `enwidenlanes`, hapus `*.sc.json` |
| **`mope.tsuimochi` (`2.aff`)** *(Wave 2)* | - `timing(0,78.00,9999.00);`, `timing(1,52.00,99999.00);`, `4× zero_arc_pure`, `AudioOffset:320` | - Sudah valid native; pertahankan beatline `9999.00`/`99999.00` |
| **`noitacretla.supernova` (`0..3.aff`)** *(Wave 2)* | - **`3.aff`**: `timinggroup(max=miss,perfect=miss,good=miss,miss=max){` (**`tg_eq` + `tg_comma`** fatal di Arcaea!), **`scenecontrol(208921,trackdisplay,302,0)`** (`> 255`), `9× groupalpha`<br>- **`2.aff`**: `9× groupalpha`, `175× zero_arc_pure` | - Strip atribut non-native `max=miss...` $\to$ **`timinggroup(){`** (`tg_comma` hilang otomatis)<br>- Normalisasi `trackdisplay` `302` (clamp/review `0..255`), strip `groupalpha` di `2.aff` & `3.aff` |
| **`Galaxy Collapse` (`galaxycollapse/3.aff`)** *(Wave 3)* | - **`117× SC non-native`**: `changeinfo`, `setdiff`, `intro`, `fxhit`, `chromaticaberration`, `lensdistortion`, `bg`, serta **typo `enwidenlane`** (`L7580` duplikat tepat sebelum `enwidenlanes`)<br>- **`1× tg_eq`**: `timinggroup(name="$zero.blink"){`<br>- Zero `0`-BPM, zero `>=10^8` BPM, zero `short_hold`, zero `zero_arc_at`, `max_t = 408634 ms` | - Strip seluruh `117×` SC non-native + typo `enwidenlane`<br>- Strip `name="$zero.blink"` $\to$ `timinggroup(){`<br>- Pertahankan `8× neg_bpm`, `807× camera()`, `1032× arctap`, serta `6K` `enwidenlanes` |

---

## 4. Audit Aset Gambar & Konfirmasi Wajib Chart `>= 11.0` (`Check 2`)

### A. Jacket yang Memerlukan Resize / Upscale / Konversi Format
Standar server wajib 4 file JPEG RGB per lagu (`base.jpg` `512×512`, `base_256.jpg` `256×256`, `1080_base.jpg` `768×768`, `1080_base_256.jpg` `384×384`):
- **Wajib Swin2SR 4× Upscale (`< 512px`):**
  - *(Wave 1 selesai)* `Nbatam4.Evanescent` (`384×384`), `Emma` (`454×453`), `Nbatam4.MARENOIA` (`500×500`), `Chronophobia` (pakai `old ver` `2000×2000`).
  - *(Wave 2)* **`mope.destruction_321`**: `base.jpg` **`369×369`** (`28.3 KB`) — jika digabung ke `destruction321`, disarankan pakai jacket HD server `destruction321` yang sudah ada.
  - *(Wave 2)* **`noitacretla.supernova`**: `base.jpg` **`500×500`** (`86.3 KB`) — jika digabung ke `supernova`, disarankan pakai jacket HD server `supernova` eksisting (`AriaL`), atau Swin2SR 4× bila memakai `jacketOverride`.
- **Wajib Crop Persegi / Downscale Standar (`>= 676px`):**
  - *(Wave 2)* **`mope.tsuimochi`**: `base.jpg` (`1022×1026` RGB JPG, selisih 4px non-square) $\to$ center-crop `1022×1022` lalu generate 4 ukuran JPEG RGB.
  - *(Wave 2)* **`mitsunemuko.greycity`**: `base.jpg` (`700×700` RGB JPG) $\to$ resize 4 ukuran standar (`768` Lanczos + downscale).
  - *(Wave 2)* **`mitsunemuko.he4ven`**: `base.jpg` (`676×676` RGB JPG) $\to$ resize 4 ukuran standar (`768` + downscale).
- **Wajib Konversi `PNG` $\to$ `JPEG RGB`:**
  - `Jotar069.memoire`: `image.png` (`1081×1079` **PNG RGBA**, selisih 2px non-square) $\to$ center crop `1079×1079` + konversi JPEG RGB.
  - `Factorder(BYD)`: `file_...png` (`1254×1254` **PNG RGB**) $\to$ konversi JPEG RGB.
- **Downscale Standar (Sudah JPG RGB $\ge 700\text{px}$):**
  - `Nbatam4.Cold_Sea`: `IMG_3275.jpg` (`543×543`, `75.3 KB`) & **`Jacket_coldsea.jpg` (`800×800`, `255.6 KB`, khusus INS)** — *(diperbarui `v2.4.10`: disamakan memakai `Jacket_coldsea.jpg` sebagai `base*.jpg` untuk seluruh difficulty dan `3*.jpg` / `jacketOverride` dihapus).*
  - `Nbatam4.EndTime`: `a2868570542_1x1_700.jpg` (`700×700`, `62.6 KB`) $\to$ jika digabung ke server `endtime`, bisa tetap pakai jacket `endtime` eksisting di server.
  - `MARENYX(INS)`: `1080_base.jpg` (`768×768` RGB JPG) $\to$ generate downscale `512/384/256`.
  - `彩 (Aya)`: `3F.jpg` (`1000×1000` RGB JPG) $\to$ generate 4 ukuran standar.

### B. Background (`arccreate_*` Substitusi, `PNG` $\to$ `JPG`, & Upscale `1080p`)
1. **Substitusi `arccreate_*` $\to$ Vanilla APK (`Check 2`):**
   - *(Wave 1)* `Jotar069.memoire`: `arccreate_eden_light.jpg` $\to$ **`eden_light`** (`bg_inverse: eden_conflict`).
   - *(Wave 2)* **`mitsunemuko.greycity`**: `arccreate_yugamu.jpg` $\to$ ada di APK vanilla sebagai **`yugamu`** *(atau konfirmasi jika memakai **`sdvx_conflict` / `sdvx_light`** untuk konsistensi pack `sdvx`)*.
2. **Custom BG Wave 2 Perlu Upscale ke `1920×1440` &/atau Merge Reuse:**
   - **`mitsunemuko.he4ven`**: `he4ven.jpg` (`1280×960` RGB JPG, `913 KB`; BG bertema SDVX prism cyan/magenta) $\to$ upscale **`1920×1440`** (`he4ven.jpg`) *(atau konfirmasi pakai `sdvx_light` / `sdvx_conflict`)*.
   - **`mope.tsuimochi`**: `tsuimochi.png` (**`492×369` PNG RGBA**, sangat rendah!) $\to$ wajib **Swin2SR 4× upscale** ke `1920×1440` + konversi RGB JPG (`tsuimochi.jpg`), *atau* konfirmasi ganti ke `single_conflict` / BG custom lain.
   - **`mope.destruction_321`**: `destruction321.jpg` arsip hanya `541×406` — jika digabung ke **`destruction321`**, **pertahankan `destruction321.jpg` `1920×1440` yang sudah ada di server**.
   - **`noitacretla.supernova`**: `supernova_bigimagesize.png` (`2560×1920` RGBA, `4` salinan duplikat) — jika digabung ke **`supernova`**, **pertahankan BG `supernova.jpg` server** atau ekspor `1920×1440` RGB JPG (`< 1 MB` vs PNG `4.9 MB`).

### C. Konfirmasi Wajib Chart `Rating >= 11.0` (`AGENTS.md` Check 2)
| Lagu | CC & Diff | BG / Track / `side` di Arsip | Poin Konfirmasi ke Pengguna |
|---|---|---|---|
| **HE4VEN ～天国へようこそ～** (`mitsunemuko.he4ven`) | `11.0` FTR (`11`, `ratingPlus: false`) | **Tidak ada `side` eksplisit** (`particle: light`) + custom `he4ven.jpg` (`1280×960`) | **Wajib konfirmasi (`>= 11.0` tanpa `side`):** `side` (**`0` Light** vs **`1` Conflict**), pack (**`sdvx`**), dan BG (**`he4ven.jpg`** upscale `1920×1440` vs **`sdvx_light`/`sdvx_conflict`**). |
| **DESTRUCTION 3,2,1** (`mope.destruction_321`) | `13.4` BYD + `32.1` `狂`/`蔵` | `side: 1`, `track: tempestissimo`, `destruction321.jpg` (`541×406`) | **Wajib konfirmasi merge:** gabung ke `destruction321` (`phigros`, BG server `destruction321`), batas rating `3.aff` (`13.4` vs `12+`), & apakah `狂`/`蔵` dipakai di slot `4`? |
| **SUPERNOVA** (`noitacretla.supernova`) | `2.aff` **`11.75` (`11+`)**, `3.aff` **`13.35`** (+ `0/1.aff` `7.0/9.75`) | `side: 1`, `supernova_bigimagesize.png` (`2560×1920`) | **Wajib konfirmasi merge:** isi `[0,1,2].aff` (`7.0 / 9.8 / 11.8`) pada `supernova` (`vstasis`), simpan `Encore 13.35` di **`4.aff` (ETR)** agar BYD `12.3` `Cycle Count:8266` tetap utuh (atau cap rating `13`), serta pertahankan BG `supernova` server? |
| *(Wave 1 selesai)* `Chronophobia`, `MARENYX`, `Mémoire` | `11.9` / `11.4` / `11.4` | Selesai di-import di `v2.4.0` | Sudah terkonfirmasi & aktif di `arcelest_2.4.0_release.apk`. |
| **Galaxy Collapse** (`galaxycollapse`) | **`13.5`** **Galaxy** (`rating: 13`, `legacybyd: "galaxy"`, `ratingClassAlias: 2`) | Arsip: `conflict`, `conflictvs`, `touhou_conflict` / custom `Scenecontrol/touhou_boss.jpg` (`1280×960` PNG-in-JPG) | **Terkonfirmasi (`v2.4.10`):** Pack **`yue`**, **`side: 4`**, **`track: "tempestissimo"`**, BG **`touhou_boss`** (`1920×1440` RGB JPG, tanpa `bg_inverse` karena `track` di-override), CC **`13.5`**. |

---

## 5. Audit Audio: Loudness & Rekomendasi Jendela `preview.ogg` (`15–25s`)

Seluruh 15 lagu di Batch 12 tidak menyertakan file `preview.ogg`, sehingga akan dipotong dari `base.ogg` (`15–25s` dengan fade-in/out 1.5s) saat import:

| Lagu | Durasi | `mean_db` | `audioPreview` Arsip | Status Preview & Rekomendasi |
|---|---:|---:|---|---|
| **Cold Sea** (`Cold_Sea`) | `155.04s` | **`-13.1 dB`** *(Agak Pelan!)* | `113103–133103` (`20.0s`) | *(Selesai `v2.4.4`)* Diperpanjang ke **`113103–137103` (`24.0s`)** via decode WAV bersih (`songlist` `date` dibump) |
| **Emma** (`yryryr.emma` ETR) | `126.77s` | `-11.0 dB` *(Lv. 10.9)* | `20180–47927` (**`27.7s`** `> 25s`) | Wajib `4.ogg` + `4_preview.ogg` (`audioOverride: true`, boost ringan `+1.5 dB`), potong preview ke **`39262–59262` (`20.0s`)** (atau `20180–40180`) |
| **MARENYX** (`mareins`) | `165.08s` | `-10.6 dB` *(Lv. 11.4)* | `32615–50769` (`18.2s`) | Pertimbangkan boost `+1.5–2 dB` untuk boss/Lv.11+; `32615–50769` valid |
| **End Time** (`Nbatam4`) | `137.99s` | `-10.6 dB` | `92666–112666` (`20.0s`) | Mengikuti strategi merge ke `endtime` (`base.ogg` vs `3.ogg` override) |
| **Factorder** (`factorder`) | `144.83s` | `-10.4 dB` | `102850–119643` (`16.8s`) | Jendela **`102850–119643` (`16.8s`)** valid |
| **Evanescent** (`Nbatam4` / `LeaF`) | `131.47s` | `-9.9 dB` | `87931–107984` (`20.05s`) | Jendela **`87931–107984` (`20.05s`)** valid |
| **Chronophobia** (`chronophobi4`) | `156.03s` | `-9.4 dB` *(Lv. 11.9)* | `80658–106200` (**`25.5s`** `> 25s`) | Pertimbangkan boost ringan `+1 dB` (Lv. 11.9); potong preview ke **`80658–100658` (`20.0s`)** |
| **彩 (Aya)** (`aya`) | `165.01s` | `-8.7 dB` | `70588–93177` (`22.6s`) | Jendela **`70588–93177` (`22.6s`)** valid |
| **Mémoire** (`Jotar069.memoire`) | `153.72s` | `-8.3 dB` | `22911–55244` (**`32.3s`** `> 25s`) | Wajib potong preview ke **`23281–43281` (`20.0s`)** |
| **MARENOIA** (`Nbatam4`) | `154.14s` | `-7.8 dB` | `64852–84861` (`20.0s`) | *(Selesai `v2.4.0`)* Audio sudah cukup keras; jendela `64852–84861` valid |
| **終望 (`tsuimochi`)** *(Wave 2)* | `140.08s` | **`-17.7 dB`** *(Sangat Pelan!)* | `89134–114070` (`24.9s`) | **WAJIB boost `+6.5 s/d +8.0 dB` + peak limiter**; `89134–114070` valid (puncak RMS `93559–113559`) |
| **DESTRUCTION 3,2,1** (`mope`) *(Wave 2)* | `159.11s` | **`-12.9 dB`** *(Server `-9.9 dB`)* | `103703–117471` (`13.8s`) | **Pakai `base.ogg` server** (`-9.9 dB`, `+4 ms` lag) agar tidak perlu `audioOverride`, atau boost `+3 dB` bila override `3.ogg` (`13.8s < 15s`, puncak RMS `15778–35778`) |
| **Achromatic City** (`greycity`) *(Wave 2)* | `123.98s` | `-11.7 dB` | `previewEnd: 5000` *(kosong `previewStart`!)* | Disarankan boost ringan `+1..1.5 dB`; jendela `preview.ogg` otomatis **`95538–115538` (`20.0s`)** |
| **HE4VEN ～天国へようこそ～** (`he4ven`) *(Wave 2)* | `121.49s` | `-11.4 dB` | `previewEnd: 5000` *(kosong `previewStart`!)* | Disarankan boost `+1.5..2 dB` (Lv. `11.0`); jendela `preview.ogg` otomatis **`30083–50083` (`20.0s`)** |
| **SUPERNOVA** (`noitacretla`) *(Wave 2)* | `213.04s` | `-11.2 dB` *(Server `-10.3 dB`)* | `146510–182404` (**`35.9s`** `> 25s`) | **Pakai `base.ogg` server** (`-10.3 dB`, `+4.9 ms` lag, `corr=0.9580`) + potong preview ke `147191–167191` (`20.0s`) |
| **Galaxy Collapse** (`galaxycollapse`) *(Wave 3)* | `410.13s` | `-9.6 dB` *(Peak `0.0 dB`)* | `329021–361056` (**`32.0s`** `> 25s`) | Tanpa boost (`peak = 0.0 dB`); potong **`preview.ogg` $\to$ `329021–349021` (`20.0s`)** dengan fade-in/out `1.5s` |

---

## 6. Status Akhir Wave 1 (`v2.4.0`), Wave 2 (`v2.4.1`) & Final Wave 3 (`v2.4.10`)

### Wave 1 — Selesai Di-import (`v2.4.0` / `arcelest_2.4.0_release.apk`, update `v2.4.3`)
- `chronophobia` (`infalsus`, jacket berwarna `chronophobi4` di `v2.4.3`), `memoire` (`infalsus`), `coldsea` (`infalsus`), `factorder` (`anima`), `marenyx` (`nextstage`), `emma` (`taiko` merge `[4]`), `endtime` (`single` merge `[0,1,2]` + `bloom_light`/`bloom_conflict`), `evanescent_leaf` (`single`, `nisemono_light`/`nisemono_conflict`), `marenoia` (`single`, `side: 4`, `malefisole` + `marenol`/`marenolfinal`), `aya` (`cytusii`), plus restriksi `chapter1_tokonagi.json`.

### Wave 2 — Selesai Di-import (`v2.4.1` / `arcelest_2.4.1_release.apk`)

| Song ID | Pack (`set`) | Slot Diff & CC | `side` | BG / `bg_inverse` | Keputusan Terapan (`v2.4.1`) |
|---|---|---|---|---|---|
| **`achromaticcity`** | **`sdvx`** | **`2.aff` FTR `10+` (`10.9`)** *(+ dummy `0/1`)* | `0` *(Light)* | Vanilla **`sdvx_light`** / **`sdvx_conflict`** | Sesuai instruksi user (`sdvx_light` + invers `sdvx_conflict`), preview `95538–115538`. |
| **`he4ven`** | **`sdvx`** | **`2.aff` FTR `11` (`11.0`)** *(+ dummy `0/1`)* | `0` *(Light)* | Vanilla **`sdvx_light`** / **`sdvx_conflict`** | Sesuai instruksi user (`sdvx_light` + invers `sdvx_conflict`), audio `+1.90 dB`, preview `30083–50083`. |
| **`destruction321`** *(merge)* | **`phigros`** *(eksisting)* | Tambah **`3.aff` BYD `13` (`13.0`**, *revisi `13.4 -> 13.0` di `v2.4.2`*) di atas FTR `11.5` | `1` *(eksisting)* | **`destruction321`** *(eksisting server)* | Hanya `3.aff` BYD `13` (`13.0`), share `base.ogg` server (`AudioOffset +4ms`), `angley×10`, `enwidenlanes`. |
| **`tsuimochi`** | **`single`** | **`2.aff` FTR `9` (`9.4`)** *(+ dummy `0/1`)* | `1` *(Conflict)* | **`bloom_conflict`** / **`bloom_light`** | Pakai BG **`bloom_conflict`** dari Wave 1 (+ invers `bloom_light`), audio boost `+6.50 dB`. |
| **`supernova`** *(merge/reorder)* | **`vstasis`** *(eksisting)* | **`0.aff` `7.0` / `1.aff` `9.8` / `2.aff` `11.8` / `3.aff` Encore `13` (`13.1`**, *revisi `13.3 -> 13.1` di `v2.4.2`*) / **`4.aff` ETR `12` (`12.3`)** | `1` *(eksisting)* | **`supernova`** *(eksisting server)* | BYD lama `12.3` dipindah ke `4.aff` (ETR), `Encore 13.1` masuk `3.aff`, share `base.ogg` (`+5ms`), strip `<color>`. |

### Wave 3 / Final — Selesai Di-import (`v2.4.10` / `arcelest_2.4.10_release.apk`)

| Song ID | Pack (`set`) | Slot Diff & CC | `side` | BG / Track | Keputusan Terapan (`v2.4.10`) |
|---|---|---|---|---|---|
| **`galaxycollapse`** | **`yue`** | **`3.aff` Galaxy (`[GLX]`) `13` (`13.5`)** (`legacybyd: "galaxy"`, `ratingClassAlias: 2` + dummy `0/1/2`) | `4` *(Achromic / Lephon-4)* | Custom **`touhou_boss`** (`1920×1440` RGB JPG) + `track: "tempestissimo"` | Patch 54 dark cosmic galaxy (`#261146` / `#180B34` + 8 PNG `_g`/`_glx`), `jacket 473×473` crop $\to$ 4 JPEG RGB, `preview 329021–349021`, `unlocks` hanya `[0, 1, 2]`, serta masuk pool `chapter1_tokonagi.json` steps `62, 64, 65, 66, 67, 68`. |
