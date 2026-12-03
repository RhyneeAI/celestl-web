# Identifikasi & Audit Teknis Chart Batch 10 (`/home/luhung/Documents/Chart/1batch10`)

> **Status Dokumen:** **SUDAH DI-IMPORT (`v2.1.0`)** melalui [execute_import_batch10.py](file:///home/luhung/Documents/project/Celestl/ArcaeaServerFork/tools/execute_import_batch10.py) & diaudit bersih (`celest-audit --fix` `[PASSED]`, APK **`arcelest_2.1.0_release.apk`**).
> **Total File di Direktori:** **37 arsip** (`23` `.arcpkg` dan `14` `.zip`).
> **Ringkasan Temuan Utama:**
> - **`2` duplikat 100% chart eksisting di server:** `n1d.ethersecond.arcpkg` (identik 0-line diff dengan `ethersecond`) dan `Kiitsusha.ViyellasMalice.arcpkg` (identik audio & chart dengan `viyellasmalice` ETR `11.5`).
> - **`2` penambahan slot diff bersih ke lagu eksisting:** `sano.ViyellasMalice.arcpkg` (`FTR 10.7`, audio SHA identik → isi slot `2.aff` di `viyellasmalice`) dan `Potato.UltimateForce.arcpkg` (`BYD 11.4`, korelasi PCM `0.995` → isi slot `3.aff` di `ultimateforce`).
> - **`3` kandidat merge/blend multi-chart internal Batch 10:** `Immaculate` (`RainyuU` FTR `10.8` + `cats` BYD `12.1`), `Fractured Angel` (`philvee` FTR `10.9` + `Potato` BYD `10.5`), dan `Non-Melodic Ragez` (`正常版.aff` normal + `2.aff` gimmick).
> - **`4` kolisi judul/lagu dengan chart berbeda di server:** `MARENOL` (`Arthas` vs `LightPlay` vs eksisting *prototype 2018 ver.*), `DANGEROOOOUS JUNGLE` (`DevilFairladyZ` vs eksisting `beane`), `SUPER EMULATOR` (`superemulator.zip` tanpa `songlist.txt` vs eksisting `Archtesia`).
> - **Seluruh `37` arsip tidak menyertakan `preview.ogg`**, dan banyak arsip `.zip` memiliki bug fatal pra-import (`set: base/devil`, `0.aff`/`1.aff` hilang meski rating non-zero tertulis, `songlist.txt` memuat entry sampah `tempestissimo`, charter teks sensitif).

---

## 1. Inventaris Lengkap 37 Arsip (`1batch10`)

> *Catatan kolom `Side` & `Background`:* Lagu yang sudah ada di server (`ethersecond`, `viyellasmalice`, `ultimateforce`, `marenol`, `dangeroooous`, `superemulator`) menyertakan `side`/`bg` server saat ini sebagai pembanding `(server)`. Kolom `Background` membedakan **`Vanilla`** (terverifikasi ada di `arcaea_7.1.0c.apk`), **`Custom`** (file BG non-vanilla di dalam arsip), dan **`Tidak ada`** (kosong di arsip; status BG custom yang belum PNG/1080p atau kolisi ikut dicatat). Kolom `Charter / Illustrator` menggunakan format `Charter` *(Jacket: `Illustrator`)* bila tersedia.

| # | Nama File | Format | ID (Arsip) | Judul & Artist | Diff & Rating/CC | Side | Background | Length | Charter / Jacket Illustrator | Origin (Verifikasi Web/Tag) | Status Awal |
|---:|---|---|---|---|---|---|---|---:|---|---|---|
| 1 | `Aki.WhatIsViyellaDreamingAbout.arcpkg` | `.arcpkg` | `Aki.WhatIsViyellaDreamingAbout` | **What is Viyella dreaming about?** — `Laur` | FTR `11` (`11.0`) | `1 (Conflict)` | **Custom:** `absolute_end_viyella.jpg` (`1920×1440` JPG) | `3:39` (`219.24s`) | `Aki` *(Jacket: `-`)* | **EP *Stigma* / *Rotaeno*** (*Viyella Series*) | Audio pelan `-13.9 dB`; perlu `preview.ogg` & konfirmasi pack (`rotaeno`/`single`) |
| 2 | `Arthas.marenol.arcpkg` | `.arcpkg` | `Arthas.marenol` | **MARENOL** — `LeaF` | BYD `9+` (`9.7`) | `1 (Conflict)` *(server)* | **Vanilla:** `omatsuri_conflict` *(server `marenol`: Custom `marenol`)* | `2:29` (`149.26s`) | `Arthas_0` *(Jacket server: `Optie`)* | **BMS (*BOFXV*)** | `.aff` bersih (`trackhide`/`trackshow`), audio `149.26s` |
| 3 | `Ascension to Heaven.zip` | `.zip` | `ascensiontoheaven` | **Ascension to Heaven** — `xi` | FTR `12` (`12.0`, `ratingPlus: false`) | `1 (Conflict)` | **Vanilla:** `lethaeus` *(dari `songlist.txt`)* | `5:12` (`312.32s`) | `【高天之歌】` *(Jacket: `-`)* | **BMS (*BOF2009*) / *Lanota*** | Jacket `1708×1708` duplikat, `preview` `44.25s`, missing `0/1.aff`, **`>= 11.0`** |
| 4 | `cats.immaculate.arcpkg` | `.arcpkg` | `cats.immaculate` | **Immaculate** — `ぺのれり` | BYD `12` (`12.1`) | `0 (Light)` | **Custom:** `fof_bg_light.jpg` (`5000×3750` JPG) | `3:10` (`190.30s`) | `cats` *(Jacket: `-`)* | ***Lanota*** (*Ch. 8 Final Boss*) | **BLEND dengan #25**; jacket `386×386`, BG `5000×3750`, strip SC/TG ArcCreate |
| 5 | `dangeroooousjungle.zip` | `.zip` | `dangeroooousjungle` | **Dangeroooous Jungle** — `Laur` | FTR `10+` *(no CC)* | **`0 (Light)`** *(server; zip=1)* | **Vanilla:** `chunithmthird_conflict` *(server `dangeroooous`: `tanoc_light`)* | `2:17` (`136.50s`) | `DevilFairladyZ` *(Jacket server: `みしゃも`)* | **BMS / *HARDCORE TANO\*C* (*WACCA*)** | **KOLISI SERVER** (`dangeroooous` FTR `10.7` `beane`); missing `0/1.aff` |
| 6 | `【DC】picasso.zip` | `.zip` | `picasso` | **Picasso** — `Sakuzyo` | FTR `11` *(no `ratingPlus`)* | `0 (Light)` | **Vanilla:** `lanota-light` *(dari `songlist.txt`)* | `2:37` (`156.61s`) | `MMisono & LivalinkZ` *(Jacket: `-`)* | **Album *Popcorn* / *Lanota*** | `set: "devil"`, `bg: "lanota-light"`, missing `0/1.aff`, jacket `500×500` |
| 7 | `determination.zip` | `.zip` | `determination` | **Determination** — `Laur feat. 棗いつき` | FTR `10+` *(no CC)* | `1 (Conflict)` | **Vanilla:** `chunithmthird_conflict` *(dari `songlist.txt`)* | `4:23` (`263.28s`) | `CRYSTALLIZED-AQUAMARINE` *(Jacket: `-`)* | **Album / *WACCA* / Komunitas** | `.aff` bersih; missing `0/1.aff`, preview `25.45s`, `bg: chunithmthird_conflict` |
| 8 | `Forsaken Tale.zip` | `.zip` | `forsakentale` | **Forsaken Tale** — `t+pazolite` | FTR `10+` *(no CC)* | `1 (Conflict)` | **Vanilla:** `chunithmthird_conflict` *(dari `songlist.txt`)* | `2:33` (`153.07s`) | `I'm the Milky Dragon` *(Jacket: `-`)* | ***CHUNITHM* (*LUMINOUS PLUS*)** | `set: "base"`, missing `0/1.aff`, jacket `3200×3200`, preview `13.85s` |
| 9 | `fragmentofmemories.zip` | `.zip` | `fragmentofmemories` | **Fragment of Memories** — `U-Ruri` | FTR `10` (`ratingPlus: false`) | `0 (Light)` | **Vanilla:** `prelude_light` *(dari `songlist.txt`)* | `2:50` (`169.99s`) | `LivalinkZ` *(Jacket: `-`)* | ***Milthm*** (*Chapter 1*) | `set: "base"`, `.aff` 100% bersih, audio `-14.0 dB`, jacket `4326×4326`, missing `0/1.aff` |
| 10 | `Hollow 空殻.zip` | `.zip` | `hollow` | **Hollow** — `Camellia feat. NANO` | FTR `11` (`ratingPlus: false`) | `1 (Conflict)` | **Vanilla:** `omatsuri_conflict` *(dari `songlist.txt`)* | `2:42` (`161.54s`) | `LivalinkZ` *(Jacket: `-`)* | ***In Falsus*** (*lowiro*) | `set: "base"`, `redline` (`232×`), missing `0/1.aff`, jacket `2160×2160`, **`>= 11.0`** |
| 11 | `KhronoLabyrinth.mutation.arcpkg` | `.arcpkg` | `KhronoLabyrinth.mutation` | **Mutation** — `Laur` | FTR `10+` (`10.8`) | `1 (Conflict)` | **Custom:** `wacca_conflict_simple.jpg` (`1281×960` `720p` JPG) | `2:26` (`145.56s`) | `KhronoLabyrinth + Kaivin` *(Jacket: `-`)* | ***maimai DX*** | Jacket `400×400`, BG `wacca_conflict_simple` (`720p`, non-vanilla), `3132× zero_arc_pure` |
| 12 | `KhronoLabyrinth.viyellasdestiny.arcpkg` | `.arcpkg` | `KhronoLabyrinth.viyellasdestiny` | **Viyella's Destiny** — `Laur` | FTR `11` (`11.0`) | `1 (Conflict)` | **Tidak ada** (`None` di arsip) | `4:59` (`298.68s`) | `KhronoLabyrinth + Kaivin` *(Jacket: `みしゃも`)* | **Album *Collapse*** (*Viyella Series*) | **Tanpa BG (`None`)**, audio `-6.4 dB`, **`>= 11.0`** |
| 13 | `KhronoLabyrinth.viyellasnightmare.arcpkg` | `.arcpkg` | `KhronoLabyrinth.viyellasnightmare` | **Viyella's Nightmare** — `Laur` | FTR `11+` (`11.7`!) | `1 (Conflict)` | **Custom:** `wacca_conflict_simple.jpg` (`1281×960` `720p` JPG) | `4:52` (`292.37s`) | `KhronoLabyrinth + Kaivin` *(Jacket: `みしゃも`)* | ***WACCA* / *Pump It Up*** (*Viyella Series*) | `11.7` → **`11` (`ratingPlus: false`)**, BG `wacca_conflict_simple` (`720p`), `2977` notes |
| 14 | `KhronoLabyrinth.viyellasscream.arcpkg` | `.arcpkg` | `KhronoLabyrinth.viyellasscream` | **Viyella's Scream** — `Laur` | FTR `11` (`11.3`) | `1 (Conflict)` | **Tidak ada** (`None` di arsip) | `2:37` (`157.01s`) | `KhronoLabyrinth` *(Jacket: `-`)* | ***O.N.G.E.K.I.*** (*Viyella Series*) | **Tanpa BG (`None`)**, audio `-5.2 dB`, **`>= 11.0`** |
| 15 | `Kiitsusha.ViyellasMalice.arcpkg` | `.arcpkg` | `Kiitsusha.ViyellasMalice` | **Viyella's Malice** — `Laur` | ETR `11` (`11.5`) | `1 (Conflict)` *(server)* | **Vanilla:** `arcanaeden` (`1920×1440`; sama dengan server) | `2:55` (`175.18s`) | `Kiitsusha` *(Jacket: `みしゃも`)* | **BMS / Album *The Angel's Message*** | **DUPLIKAT SERVER** (`viyellasmalice` ETR `11.5` sudah ter-import identik) |
| 16 | `LightPlay.MARENOL.arcpkg` | `.arcpkg` | `LightPlay.MARENOL` | **MARENOL** — `LeaF` | FTR `?` *(unrated)* | `1 (Conflict)` *(server)* | **Tidak ada** *(server `marenol`: Custom `marenol`)* | `2:29` (`149.15s`) | `LightPlay` *(Jacket: `Optie & Fiz`)* | **BMS (*BOFXV*)** | Chart gimmick ekstrem ArcCreate (`tg_eq`, `anglex/y`, `zero_arc_at`, `groupalpha`), no BG |
| 17 | `MitakeCocoa.FIRE_BIRD.arcpkg` | `.arcpkg` | `MitakeCocoa.FIRE BIRD` | **FIRE BIRD** — `Roselia` | FTR `9` (`9.5`) | `1 (Conflict)` | **Custom/Mod:** `arccreate_single2-V2_conflict.png` (`1281×960` PNG RGBA; atau Vanilla `single2_conflict`) | `2:11` (`130.73s`) | `MitakeCocoa` *(Jacket: `-`)* | ***BanG Dream! Girls Band Party!*** | Jacket `400×400`, BG `arccreate_single2-V2_conflict.png` (PNG RGBA), audio `-13.8 dB` |
| 18 | `n1d.christmasnante.arcpkg` | `.arcpkg` | `n1d.christmasnante` | **クリスマスなんて興味ないけど** — `かめりあ feat. ななひら` | FTR `9` (`9.4`) | *(kosong/`None`)* | **Vanilla (`arccreate_*`):** `arccreate_musedash_light.jpg` → `musedash_light` | `2:34` (`153.53s`) | `なーど` *(Jacket: `ししとう`)* | **Album *Goin!* (Camellia × Nanahira)** | Jacket `512×512` **PNG RGBA**, BG `arccreate_musedash_light.jpg` → `musedash_light`, strip SC |
| 19 | `n1d.ethersecond.arcpkg` | `.arcpkg` | `n1d.ethersecond` | **Ether Second** — `Akira Complex` | FTR `10` (`10.0` / `10.5`) | **`0 (Light)`** *(server; arsip=`None`)* | **Vanilla (`arccreate_*`):** `arccreate_prelude_light.jpg` → `prelude_light` *(sama dengan server)* | `2:08` (`128.00s`) | `なーど` *(Jacket: `-`)* | **Arcaea Original (*Contest*) / Fanmade** | **DUPLIKAT SERVER 100%** (`ethersecond/2.aff` diff = 0 baris) |
| 20 | `Non-Melodic Ragez.zip` | `.zip` | `nonmelodicragez` | **Non-Melodic Ragez** — `Normal1zer` | PST `4`, PRS `8`, FTR `10+` | `1 (Conflict)` | **Vanilla:** `single_conflict` *(dari `songlist.txt`)* | `2:19` (`139.40s`) | `Professional Gourmet` *(Jacket: `-`)* | ***Phigros*** (*Single / MUG Edit*) | **2 file `.aff`** (`2.aff` gimmick vs `正常版.aff` normal); `0/1.aff` hilang; 3 gambar jacket |
| 21 | `philvee.djraisei.fracturedangel.arcpkg` | `.arcpkg` | `philvee.djraisei.fracturedangel` | **Fractured Angel** — `DJ Raisei` | FTR `10+` (`10.9`) | `0 (Light)` | **Vanilla (`arccreate_*`):** `arccreate_rei.jpg` → `rei` | `3:01` (`180.84s`) | `philvee` *(Jacket: `-`)* | ***Phigros*** (*Chapter / Single*) | **MERGE/BLEND dengan #22**; `12× zero_arc_at`, `off=1867`, BG `arccreate_rei` → `rei` |
| 22 | `Potato.fracturedangel.arcpkg` | `.arcpkg` | `Potato.fracturedangel` | **Fractured Angel(cut ver.)** — `DJ Raisei` | BYD `10` (`10.5`) | *(kosong/`None`)* | **Vanilla (`arccreate_*`):** `arccreate_finale_light.jpg` → `finale_light` | `3:00` (`179.80s`) | `Potato` *(Jacket: `OsuMe65`)* | ***Phigros*** (*Single*) | **MERGE/BLEND dengan #21**; jacket identik `500×500`, `side: None`, BG `arccreate_finale_light` |
| 23 | `Potato.UltimateForce.arcpkg` | `.arcpkg` | `Potato.UltimateForce` | **Ultimate Force** — `Sakuzyo` | BYD `11` (`11.4`) | `1 (Conflict)` *(server)* | **Vanilla:** `chunithmthird_conflict` *(server `ultimateforce`: Custom `ultimateforce.jpg`)* | `2:29` (`149.38s`) | `Potato` *(Jacket: `-`)* | ***CHUNITHM*** (*NEW / SUN*) | **TAMBAH BYD (`3.aff`) ke server `ultimateforce`** (koreksi BG/side ke parent) |
| 24 | `RainyuU.codeLeviathan.arcpkg` | `.arcpkg` | `RainyuU.codeLeviathan` | **code:Leviathan** — `kanone` | BYD `11` (`11.5`) | `1 (Conflict)` | **Custom:** `tainted_conflict.png` (`1920×1440` **PNG RGBA** → perlu RGB JPG) | `2:48` (`167.85s`) | `RainyuU` *(Jacket: `NOMISAKI`)* | ***In Falsus*** (*lowiro*) | `15× zero_arc_at`, `5× tg_eq`, `4× tg_comma`, BG `tainted_conflict.png` (PNG RGBA) |
| 25 | `RainyuU.Immaculate.arcpkg` | `.arcpkg` | `RainyuU.Immaculate` | **Immaculate** — `penoreri` | FTR `10+` (`10.8`) | `0 (Light)` | **Custom:** `gildedether_conflict.jpg` (`1280×960` `720p` JPG) | `3:10` (`190.33s`) | `RainyuU with smary and Zenth` *(Jacket: `-`)* | ***Lanota*** (*Ch. 8 Final Boss*) | **BLEND dengan #4**; `13` `.lua`, SC non-native (`bgcreate`/`bloom`/dll.), BG `720p` |
| 26 | `S2erp5ent.Igallta.arcpkg` | `.arcpkg` | `S2erp5ent.Igallta` | **Igallta** — `Se-U-Ra` | ETR `11` (`11.2`) | *(kosong/`None`)* | **Custom/Mod:** `arccreate-blender_vs_light.png` (`1280×960` PNG RGBA; atau Vanilla `vs_light`) | `2:03` (`122.58s`) | `S2erp5ent『神』` *(Jacket: `Se-U-Ra`)* | ***Phigros*** (*Chapter 6 Boss*) | `19× zero_arc_at`, `side: None`, `arccreate-blender_vs_light.png` (`720p` PNG RGBA) |
| 27 | `San.9876734123.arcpkg` | `.arcpkg` | `San.9876734123` | **9876734123** — `Silentroom` | FTR `10` (`10.3`) | *(kosong/`None`)* | **Vanilla:** `prelude_light` (`prelude_light.jpg` `1920×1440`) | `2:05` (`125.35s`) | `San` *(Jacket: `-`)* | ***Rotaeno* / *Paradigm: Reboot*** | `index.yml` `directory` bertipe integer, `side: None`, BG `prelude_light` |
| 28 | `San.meme.arcpkg` | `.arcpkg` | `San.meme` | **めめ** — `Frums(めめ)` | FTR `?` *(unrated)* | *(kosong/`None`)* | **Custom:** `meme.jpg` (`3860×2896` JPG) | `2:14` (`133.95s`) | `めめ` *(Jacket: `めめ`)* | **BMS (*BOFXVII*)** | Jacket `725×720` (non-square 5px), BG `meme.jpg` (`3860×2896`), `preview` `5.0s` |
| 29 | `San.SLIMEINCIDENT.arcpkg` | `.arcpkg` | `San.SLIMEINCIDENT` | **SLIME INCIDENT** — `Camellia` | BYD `11` (`11.4`) | `1 (Conflict)` | **Custom:** `slime.jpg` (`1281×960` **PNG RGBA palsu** → JPG 1080p) | `5:09` (`309.17s`) | `San` *(Jacket: `U.U.F.O`)* | **Album *U.U.F.O.*** (feat. Nyanners) | BG `slime.jpg` (`1281×960` **PNG RGBA** palsu), `2861` notes, **`>= 11.0`** |
| 30 | `san.wanttorun.arcpkg` | `.arcpkg` | `run` (`san.wanttorun`) | **we want to run** — `frums` | FTR `10+` *(no CC)* | `0 (Light)` *(songlist)* | **Vanilla:** `aegleseeker` *(dari `songlist.txt` + file `aegleseeker.jpg` `720p`)* | `4:13` (`253.05s`) | `SANNI` / `EnDlEss RUnnInG . JUST LET ME GO` *(Jacket: `Frums`)* | ***vivid/stasis*** (*Ch. / Single*) | File sampah `QQ截图20230417215914.png`, BG `aegleseeker.jpg` (`720p` → pakai vanilla) |
| 31 | `sano.ViyellasMalice.arcpkg` | `.arcpkg` | `sano.ViyellasMalice` | **Viyella's Malice** — `Laur` | FTR `10+` (`10.7`) | `1 (Conflict)` *(server)* | **Vanilla (`arccreate_*`):** `arccreate_arcana_eden.jpg` → `arcanaeden` *(sama dengan server)* | `2:55` (`175.18s`) | `星落` *(Jacket: `みしゃも`)* | **BMS / Album *The Angel's Message*** | **MERGE ke server `viyellasmalice`** sebagai `2.aff` (audio SHA identik `b77ce8452cbe`) |
| 32 | `Skibidi Toilet Takeover.zip` | `.zip` | `skibiditoilettakeover` | **Skibidi Toilet Takeover** — `Bag Named Bleg` | FTR `10` *(no `ratingPlus`)* | `1 (Conflict)` | **Vanilla:** `observer_conflict` *(dari `songlist.txt`)* | `2:21` (`140.76s`) | `LivalinkZ` *(Jacket: `-`)* | **Meme / Custom Komunitas** | `set: "devil"`, missing `0/1.aff`, jacket `3000×3000`, `40× enwidencamera` |
| 33 | `superemulator.zip` | `.zip` | `superemulator` *(tidak ada `songlist.txt`)* | **SUPER EMULATOR** *(terdeteksi dari chart/file)* | FTR *(tanpa metadata)* | **`4 (Lephon Dark)`** *(server)* | **Custom:** `saikyostronger2.jpg` (`1280×960` `720p` JPG; server `superemulator`: Vanilla `pentiment`) | `2:56` (`176.43s`) | `-(tidak ada metadata)` *(Jacket server: `Neg`)* | **Album / *CHUNITHM* / Komunitas** | **KOLISI SERVER** (`superemulator` `11.0` `Archtesia`); **TIDAK ADA `songlist.txt`**; BG `saikyostronger2` |
| 34 | `The Angel's Message.zip` | `.zip` | `theangelsmessage` | **The Angel's Message** — `Laur feat.Sennzai` | PST `6`, PRS `9`, FTR `11` | `0 (Light)` | **Custom:** `message.jpg` (`1281×960`, **KOLISI `phigros/message`**) + `illust_69317501...jpg` (`5176×2916`) | `5:03` (`303.00s`) | `【终焉の祷告】` *(Jacket: `-`)* | **Album *The Angel's Message* / *KALPA*** | `set: "devil"`, missing `0/1.aff`, **kolisi `bg: "message"`**, preview `56.75s` |
| 35 | `Traxxendenza.zip` | `.zip` | `traxxendenza` | **Traxxendenza** — `CS4W` | FTR `11` (`ratingPlus: false`) | `1 (Conflict)` | **Vanilla:** `chunithmthird_conflict` *(dari `songlist.txt`)* | `2:35` (`155.12s`) | `LivalinkZ & DAYE` *(Jacket: `榊原またぎ`)* | **Collab *4.T.U.N.A.*** (*TAKUMI³* / *Paradigm: Reboot*) | `set: "devil"`, missing `0/1.aff`, jacket `3200×3200`, **`>= 11.0`** |
| 36 | `xenolith.zip` | `.zip` | `xenolith` | **Xenolith** — `Tatsh` | FTR `9+` *(no CC)* | `1 (Conflict)` | **Vanilla:** `single2_conflict` *(dari `songlist.txt`)* | `2:17` (`137.26s`) | `【Finding Sexy Jews】` *(perlu ganti; Jacket: `2AI4wU4`)* | ***Dynamix* / *Phigros* / *Paradigm: Reboot*** | `set: "base"`, missing `0/1.aff`, charter teks sensitif |
| 37 | `ハードコア・シンドローム.zip` | `.zip` | `battleno2` *(+ sampah `tempestissimo`)* | **ハードコア・シンドローム** — `t+pazolite` | PST `4`, PRS `7`, FTR `10+` | `1 (Conflict)` | **Vanilla:** `tanoc_conflict` *(dari `songlist.txt`)* | `2:35` (`155.39s`) | `HardcoreLadyZ` *(Jacket: `-`)* | ***HARDCORE TANO\*C* / *CHUNITHM* / *maimai* / *Ongeki*** | **`songlist.txt` rusak (2 lagu + entry troll `tempestissimo`)**, ID salah `battleno2`, jacket `PNG RGBA`, missing `0/1.aff` |

---

## 2. Analisis Duplikat, Penggabungan Multi-Diff & Kolisi Eksisting

### A. Duplikat 100% Sudah Ada di Server (Skip Import)
1. **`n1d.ethersecond.arcpkg` vs Server `ethersecond`:**
   - Chart `2.aff` (`88700b5f4d15` vs `55801ab25d5a`) setelah dicek dengan `difflib.unified_diff` menghasilkan **0 baris perbedaan (`0 diff`)** — server `ethersecond` (`single`, FTR `10.5` oleh `なーど`) adalah hasil import persis dari arsip ini (audio & preview di server bahkan sudah ter-normalize).
   - **Tindakan:** **Skip** (tidak perlu import ulang).
2. **`Kiitsusha.ViyellasMalice.arcpkg` vs Server `viyellasmalice`:**
   - Audio `VMcut.ogg` (`dur=175.18s`, `mean=-9.1 dB`, SHA256 `b77ce8452cbe`) **identik byte-per-byte** dengan `viyellasmalice/base.ogg` di server (`ETR 11.5` oleh `Kiitsusha`, `set: single`). Perbedaan hash `4.aff` hanya karena `viyellasmalice/4.aff` di server sudah dinormalisasi oleh `celest-audit --fix`.
   - **Tindakan:** **Skip `Kiitsusha`**, namun gunakan **`sano.ViyellasMalice.arcpkg` (#31)** untuk melengkapi slot FTR!

### B. Penambahan Difficulty Bersih ke Lagu Eksisting di Server
| Target Lagu Server | Slot Eksisting | Tambahan dari Batch 10 | Verifikasi Sinkronisasi Audio & Catatan Teknis |
|---|---|---|---|
| **`viyellasmalice`** (*Viyella's Malice*, `single`) | ETR `11.5` (`Kiitsusha`, `4.aff`, `off=100`) | **`sano.ViyellasMalice.arcpkg`** → **FTR `10+` (`10.7`)** oleh `星落` (`2.aff`, `off=107`) | `base.ogg` memiliki **SHA256 `b77ce8452cbe` yang 100% identik** (`175.18s`, `-9.1 dB`). Tidak perlu `audioOverride`; cukup salin `2.aff` (pertahankan `AudioOffset:107`), perbaiki `2.aff` `zero_bpm_gt0` (pertahankan). |
| **`ultimateforce`** (*Ultimate Force*, `single`) | FTR `11.6` (`Rended-Ash`, `2.aff`, `off=0`) & ETR `11.8` (`Adr`, `4.aff`, `off=30`) | **`Potato.UltimateForce.arcpkg`** → **BYD `11` (`11.4`)** oleh `Potato` (`3.aff`, `off=56`) | **Korelasi PCM `0.995`**, beda offset master **`+14 ms`** (`149.38s` vs `149.30s`/`149.35s`). Sangat aman masuk **slot BYD (`3.aff`) tanpa `audioOverride`** (sesuaikan `AudioOffset` `3.aff` dari `56` ke `~42` terhadap `base.ogg` eksisting; pakai BG eksisting `ultimateforce.jpg`). |

### C. Kandidat Merge / Blend Multi-Diff Internal Batch 10
1. **`Immaculate` (`RainyuU.Immaculate.arcpkg` FTR `10.8` + `cats.immaculate.arcpkg` BYD `12.1`)**:
   - Durasi nyaris sama (`190.33s` vs `190.30s`), korelasi PCM `0.684` (perbedaan mastering/trim `~287 ms`, loudness `-9.0 dB` vs `-8.9 dB`).
   - **Rekomendasi:** Gabung ke 1 folder **`immaculate`** (`FTR 10.8` di `2.aff` + `BYD 12.1` di `3.aff`). Karena korelasi master agak berbeda (`0.684`, `RainyuU` pakai `44.1 kHz` vs `cats` `48 kHz`), paling aman gunakan **`audioOverride: true` (`3.ogg` & `3_preview.ogg`)** atau cek sync telinga jika ingin memakai 1 `base.ogg`.
2. **`Fractured Angel` (`philvee.djraisei.fracturedangel.arcpkg` FTR `10.9` + `Potato.fracturedangel.arcpkg` BYD `10.5`)**:
   - Memakai file jacket **identik byte-per-byte** (SHA256 `1bac98b52118`, `500×500` RGB JPG). `philvee` berdurasi `180.84s` (`off=1867`), `Potato` (`cut ver.`) berdurasi `179.80s` (`off=0`); korelasi PCM menunjukkan selisih lead-in **`+1931 ms`** (`corr = 0.661`, cocok dengan `AudioOffset:1867`).
   - **Rekomendasi:** Gabung ke **`fracturedangel`** (`FTR 10.9` `philvee` + `BYD 10.5` `Potato` dengan `audioOverride: true`, atau pangkas lead-in `philvee` agar berbagi 1 master audio).
3. **`Non-Melodic Ragez.zip` (`2.aff` vs `正常版.aff`)**:
   - `2.aff` (`1198` notes) adalah **versi gimmick/soflan** (stop `999999.00` + BPM negatif `-410.00`), sedangkan `正常版.aff` (`1257` notes) adalah **versi normal** tanpa gimmick ekstrem.
   - **Rekomendasi:** Jadikan `正常版.aff` sebagai **FTR (`2.aff`)** dan `2.aff` gimmick sebagai **BYD (`3.aff`)** — atau pilih salah satu.
4. **`MARENOL` (`Arthas` vs `LightPlay` vs Server `marenol`)**:
   - Server `marenol` saat ini adalah **`MARENOL (prototype 2018 ver.)`** (`8.8` + `10.2`) dengan audio prototipe yang berbeda (`corr = 0.553`).
   - Sementara `Arthas.marenol.arcpkg` (`BYD 9.7`, `149.26s`, bersih) dan `LightPlay.MARENOL.arcpkg` (`FTR ?`, `149.15s`, heavy ArcCreate gimmick) memakai audio BMS *MARENOL* final yang **sama** (`corr = 0.920`, shift `-73 ms`).
   - **Opsi:** Buat entri baru terpisah **`marenolfinal` / `marenol`** (pindah `prototype` atau buat entri baru `MARENOL`), atau ambil `Arthas` sebagai `BYD 9.7` (dan putuskan apakah `LightPlay` perlu diambil karena penuh `max=miss` / `anglex=90`).

### D. Kolisi Lain dengan Lagu Eksisting Server
| Lagu Batch 10 | Data Server Eksisting | Perbedaan Kunci & Opsi Penanganan |
|---|---|---|
| **`dangeroooousjungle.zip`** (`DevilFairladyZ`, FTR `10+`, `1395` notes, `136.50s`, `-5.3 dB`) | **`dangeroooous`** (`single`, `beane` FTR `10.7`, `854+?` notes, `138.0s`) | Audio batch terpotong `-1500 ms` di awal (`corr = 0.902`). Bisa di-blend sebagai **BYD / ETR (`audioOverride: true`)** jika ingin kedua chart ada, atau **skip** jika cukup 1 versi `beane`. |
| **`superemulator.zip`** (tanpa `songlist.txt`, `2.aff` `off=212`, `1393` notes, `176.43s`, `-7.8 dB`, `saikyostronger2.jpg`) | **`superemulator`** (`single`, `Archtesia` FTR `11.0`, `off=0`, gimmick `9999/999999 BPM`) | **Chart berbeda total** (`diff = 3492` baris) meski durasi & audio berasal dari lagu sama (`shift = -919 ms`, `corr = 0.834`). Perlu konfirmasi apakah di-blend sebagai BYD/ETR (`audioOverride`) atau skip karena `Archtesia` sudah memakai `2.aff`. |

---

## 3. Audit Teknis Chart, `ratingPlus` & Metadata (`AGENTS.md`)

### A. Kerusakan Metadata, `set`, ID & Aturan `ratingPlus` (`Check 1 & Check 7`)
1. **`ハードコア・シンドローム.zip` (Rusak Berat di `songlist.txt`):**
   - `songlist.txt` berisi **2 objek song**: `battleno2` (*ハードコア・シンドローム*) + entri sampah `tempestissimo` (`audioPreview: 114, audioPreviewEnd: 514`, `difficulties: []`) yang wajib dihapus.
   - ID `battleno2` salah tempel dari arsip *Battle No.1/2*; wajib ganti menjadi **`hardcoresyndrome`**.
2. **`superemulator.zip`:** **Tidak memiliki `songlist.txt`** (metadata lagu/charter kosong di arsip, hanya ada `2.aff`, `base.ogg`, `base.jpg`, `saikyostronger2.jpg`). Wajib lengkapi metadata jika tetap di-import.
3. **`set` Tidak Sesuai di Arsip `.zip`:**
   - **`set: "base"`** dipakai oleh `Forsaken Tale`, `Hollow`, `fragmentofmemories`, `xenolith`.
   - **`set: "devil"`** (pack non-eksisten!) dipakai oleh `Skibidi Toilet Takeover`, `The Angel's Message`, `Traxxendenza`, `【DC】picasso`.
   - Wajib dipetakan ke **`single`** atau pack game asalnya (lihat Bagian 6).
4. **Placeholder `[0, 1, 2].aff` Hilang Padahal `rating` Non-Zero / Single-Diff:**
   - **Bahaya Crash (`nullptr`):** `The Angel's Message.zip` (`PST 6`, `PRS 9`), `Non-Melodic Ragez.zip` (`PST 4`, `PRS 8`), dan `ハードコア・シンドローム.zip` (`PST 4`, `PRS 7`) mendeklarasikan rating PST & PRS yang valid di `songlist.txt`, namun file `0.aff` & `1.aff` **tidak ada di dalam zip**! Wajib disetel menjadi dummy `rating: 0` dan dibuatkan `0.aff` & `1.aff` standar (`(1000,1);`).
   - Semua arsip single-diff lainnya juga wajib dilengkapi `[0, 1, 2]` + dummy `.aff` (termasuk `2.aff` dummy untuk chart khusus BYD/ETR seperti `cats.immaculate`, `Potato.UltimateForce`, `code:Leviathan`, `Igallta`, `SLIME INCIDENT`, `Arthas.marenol`, `Potato.fracturedangel`, `sano.ViyellasMalice`).
5. **Koreksi `ratingPlus` & Rating `?` (`Check 1`):**
   - **`KhronoLabyrinth.viyellasnightmare.arcpkg`:** `.arcproj` menuliskan `Future 11+` dengan `chartConstant: 11.7`. Aturan `AGENTS.md`: untuk Lv. 11, `ratingPlus: true` **hanya jika desimal `>= .8`** → wajib dikoreksi menjadi **`11` (`ratingPlus: false`, `constant: 11.7`)**.
   - **Chart tanpa rating angka (`Future ?`) atau tanpa `constant`:**
     - `LightPlay.MARENOL.arcpkg` (`Future ?`), `San.meme.arcpkg` (`Future ?`) → butuh penetapan rating & `constant` (atau `rating: 10` sesuai chart).
     - `san.wanttorun.arcpkg` (`FTR 10+`), `Determination` (`10+`), `Forsaken Tale` (`10+`), `Non-Melodic Ragez` (`10+`), `Dangeroooous Jungle` (`10+`), `ハードコア・シンドローム` (`10+`), `Xenolith` (`9+`), `Picasso` (`11`), `The Angel's Message` (`11`), `Skibidi Toilet Takeover` (`10`) belum memiliki field `constant` eksplisit.
6. **Bug Tipe Data & Teks Charter:**
   - **`San.9876734123.arcpkg`:** Field `title`/`directory` di `index.yml`/YAML ter-parse sebagai integer `9876734123` → pastikan string `"9876734123"` di `songlist`.
   - **`xenolith.zip`:** `chartDesigner` tertulis **`"【Finding Sexy Jews】"`** — wajib disensor/diganti atau dikonfirmasi sebelum rilis publik agar tidak menimbulkan isu moderasi.
   - **`san.wanttorun.arcpkg`:** Charter tertulis `"EnDlEss RUnnInG . JUST LET ME GO"`; `KhronoLabyrinth` & `Aki` tidak mengisi `bg` atau `side`.

### B. Pelanggaran & Anomali `.aff` / Ekstensi ArcCreate (`Check 3, 4, 6`)
| Lagu & File | Anomali Terdeteksi | Penanganan Wajib Saat Import (`celest-audit --fix`) |
|---|---|---|
| **`LightPlay.MARENOL` (`2.aff`)** | - **`76×` `zero_arc_at`** (0ms arc dengan `arctap`)<br>- **`19×` `tg_eq`**, **`5×` `tg_comma`**, atribut non-native (`name="..."`, `max=miss`, `miss=max`)<br>- **`tg_angle`**: `anglex=90.00`, `angley=90.00`<br>- **`141×` `groupalpha`** + `2.sc.json` (`46×` `hidegroup` native)<br>- `12×` `zero_bpm_gt0` | - Perpanjang `76×` `zero_arc_at` menjadi `+1 ms`<br>- Strip atribut `timinggroup` non-native, koma → `_`, konversi **`anglex900` & `angley900` (`× 10`)**<br>- Strip `groupalpha` & `2.sc.json` (catatan: karena ada `miss=max` / visual berat ArcCreate, chart ini sangat bergantung pada Lua/gimmick ArcCreate!) |
| **`RainyuU.Immaculate` (`2.aff`)** | - `3×` `tg_eq`, atribut non-native (`name="..."`, `conflict`)<br>- **`71×` SC non-native** (`groupalpha` `16`, `bgshow` `13`, `bgcreate` `9`, `bloom` `8`, `trackskindisplay` `8`, `bgsetlayer` `4`, `disableui`/`setdiff` `@3`, `enableui`/`colorgrade`/`comboalpha` `@2`, `changeinfo`/`changetrackskin`/`combochange`/`fxhit` `@1`)<br>- **`13` file `.lua`** + `2.sc.json` + sprite `Scenecontrol/*.png`<br>- `1443×` `zero_arc_pure` | - Strip seluruh atribut `timinggroup` non-native, SC non-native, `2.sc.json`, folder `Scenecontrol/*.lua`, & sprite SC PNG; pertahankan `trackdisplay` (`1×`) & `1443×` trace 0ms murni (`Check 6`) |
| **`cats.immaculate` (`3.aff`)** | - `5×` `tg_eq`, `1×` `tg_comma`, atribut non-native (`arcresolution=2.0..4.0`, `autoplay`)<br>- **`17×` `groupalpha`** + `3.sc.json` (`10× hidegroup`, `6× trackdisplay`, `4× enwidenlanes/camera` native)<br>- `8×` `zero_bpm_gt0` | - Strip `arcresolution` / `autoplay`, ubah koma → `_`, strip `groupalpha` & `3.sc.json`; pertahankan SC native & `0.00` BPM (`t > 0`) |
| **`RainyuU.codeLeviathan` (`3.aff`)** | - **`15×` `zero_arc_at`** (0ms arc dengan `arctap`)<br>- **`5×` `tg_eq`**, **`4×` `tg_comma`**, atribut non-native (`name="..."`, `nohead`, `noheightindicator`, `noshadow`, `arcresolution=1.5`)<br>- `1×` `zero_bpm_gt0` | - Perpanjang `15×` `zero_arc_at` menjadi `+1 ms`<br>- Strip atribut non-native, ubah koma → `_`, pertahankan `0.00` BPM (`t > 0`) |
| **`Kiitsusha.ViyellasMalice` (`4.aff`)** | - *(Sudah ada di server)*: `1×` `zero_bpm_le0` (di `t<=0`), `34×` `zero_arc_at`, `1×` `groupalpha` + `4.sc.json` | - Di server sudah dinormalisasi; hanya perlu dipertimbangkan jika re-sync |
| **`S2erp5ent.Igallta` (`4.aff`)** | - **`19×` `zero_arc_at`** | - Perpanjang `19×` `zero_arc_at` menjadi `+1 ms` |
| **`philvee.fracturedangel` (`2.aff`)** | - **`12×` `zero_arc_at`** | - Perpanjang `12×` `zero_arc_at` menjadi `+1 ms` |
| **`n1d.christmasnante` (`2.aff`)** | - `6×` `groupalpha` + `2.sc.json`, `2×` `zero_bpm_gt0`, `78` timinggroup | - Strip `groupalpha` & `2.sc.json`; pertahankan `0.00` BPM (`t > 0`) |
| **`KhronoLabyrinth.mutation` (`2.aff`)** | - `3132×` `zero_arc_pure`, `43` TG (`7×` `hidegroup` native), `9×` `zero_bpm_gt0`, `2.sc.json` *(kosong/native)* | - Hapus `2.sc.json`; pertahankan `0.00` BPM (`t > 0`) & trace 0ms murni (`3132×` jauh aman tanpa extrusion) |
| **`Non-Melodic Ragez` (`2.aff`)** | - Di `2.aff`: mengandung stop `999999.00` (`< 16M`, aman) & BPM negatif `-410.00`; sedangkan `正常版.aff` bersih | - Format BPM negatif & stop tetap valid; hapus `.aff` duplikat yang tidak dipakai atau pisahkan jadi FTR + BYD |
| **Sisanya (`Ascension`, `Forsaken Tale`, `Hollow`, `Determination`, `The Angel's Message`, `Traxxendenza`, `Skibidi`, `Xenolith`, `Viyella's Destiny/Nightmare/Scream/Dreaming`, `SLIME INCIDENT`, `we want to run`, `Potato.fracturedangel`, `Potato.UltimateForce`, `San.9876734123`, `San.meme`)** | - `0` `zero_arc_at`, `0` `tg_eq`, `0` `non_native_sc` (hanya memakai `hidegroup`, `trackdisplay`, `trackhide`/`trackshow`, `enwidencamera`, `enwidenlanes`, `redline`, `0.00` BPM `t>0`) | - Sudah bersih terhadap `AffParser`; cukup bersihkan `.sc.json` kosong (`San.9876734123`, `San.meme`, `viyellasnightmare`) dan lengkapi placeholder `[0, 1]` |

---

## 4. Audit Aset Gambar (Jacket & Background) & Konfirmasi Rating `>= 11.0`

### A. Jacket Perlu Perbaikan (`PNG RGBA`, `< 512px`, Non-Square, & Downscale Jumbo)
Seluruh lagu wajib menghasilkan 4 ukuran RGB JPG standar (`base.jpg` 512, `base_256.jpg` 256, `1080_base.jpg` 768, `1080_base_256.jpg` 384):
- **Wajib Swin2SR Upscale (resolusi `< 512px`):**
  - `cats.immaculate`: `jacket.jpg` (`386×386` JPG) *(atau pakai jacket `720×720` dari `RainyuU.Immaculate` saat blend!)*
  - `KhronoLabyrinth.mutation`: `400×400` JPG (`65.7 KB`)
  - `MitakeCocoa.FIRE_BIRD`: `400×400` JPG (`76.9 KB`)
  - `philvee` & `Potato` `fracturedangel`: `500×500` JPG (`70.5 KB`) → upscale tipis ke `768×768` atau Lanczos dari `500px`
  - `Igallta`, `San.meme`, `【DC】picasso`: `500×500` / `725×720` (crop simetris 5px pada `San.meme` lalu scale ke 768/512/384/256)
  - `superemulator.zip`: `518×518` (`base.jpg` & `base_256.jpg` file identik — atau pakai jacket eksisting `superemulator`!)
- **Wajib Konversi `PNG RGBA` → `JPEG RGB`:**
  - `n1d.christmasnante`: `base.jpg` (`512×512` **PNG RGBA palsu**, `465.4 KB`)
  - `ハードコア・シンドローム.zip`: `base.jpg` (`750×750` **PNG RGBA palsu**, `1208.8 KB`)
  - `Non-Melodic Ragez.zip`: ada 3 gambar (`base.jpg` `1501×1501` JPEG RGB valid; abaikan `NMR.jpg` `948×500` PNG RGBA & `原版.jpg` `499×499` PNG RGBA kecuali dipakai untuk override)
- **Wajib Generate 4 Ukuran Standar (karena `base_256` masih sama besar dengan `base.jpg` atau file jumbo):**
  - `Ascension to Heaven` (`1708×1708`), `determination` (`1600×1600`), `fragmentofmemories` (`4326×4326`! — **2.39 MB × 2**), `Hollow` (`2160×2160`), `Skibidi Toilet Takeover` (`3000×3000`), `【DC】picasso` (`500×500`), `SLIME INCIDENT` (`1600×1600`), `Potato.UltimateForce` (`1582×1582`), `code:Leviathan` (`1280×1280`), `The Angel's Message` (`2400×2400`), `Traxxendenza` (`3200×3200`), `Forsaken Tale` (`3200×3200`), `dangeroooousjungle` (`3200×3200`), `Xenolith` (`1672×1672`), `san.wanttorun` (`1736×1736` namun hanya `92.5 KB`, pastikan kompresi kualitas baik).

### B. Background Perlu Pembersihan `arccreate_*`, Konversi PNG RGBA, Upscale `1080p`, & Cek Kolisi
1. **Substitusi Wajib `arccreate_*` ke Nama Native Vanilla APK (`AGENTS.md` Check 2):**
   - `n1d.christmasnante`: `arccreate_musedash_light.jpg` → **`musedash_light`** (vanilla APK)
   - `philvee.djraisei.fracturedangel`: `arccreate_rei.jpg` → **`rei`** (vanilla APK)
   - `Potato.fracturedangel`: `arccreate_finale_light.jpg` → **`finale_light`** (vanilla APK)
   - `S2erp5ent.Igallta`: `arccreate-blender_vs_light.png` → **`vs_light`** atau custom Phigros (`1280×960` PNG RGBA tidak boleh dipakai langsung)
   - `MitakeCocoa.FIRE_BIRD`: `arccreate_single2-V2_conflict.png` (`1281×960` PNG RGBA) → **`single2_conflict`** (vanilla APK) atau konversi & rename jika memang varian custom V2
   - `sano.ViyellasMalice` & `n1d.ethersecond`: sudah di-handle oleh entri server eksisting (`arcanaeden` & `prelude_light`)
2. **Kolisi Filename BG & Sampah Arsip:**
   - **`The Angel's Message.zip` (`bg: "message"` + `message.jpg` `1281×960`):** **BERTABRAKAN** dengan server `phigros/message` yang sudah memakai `message.jpg`! Wajib rename BG custom menjadi **`theangelsmessage.jpg`** (upscale ke `1920×1440`, atau pakai `illust_69317501_20211108_080504.jpg` `5176×2916` yang juga ada di dalam zip!).
   - **`san.wanttorun.arcpkg`:** Hapus file sampah screenshot **`QQ截图20230417215914.png`** dan `aegleseeker.jpg` (`720p`) → cukup pakai vanilla **`bg: "aegleseeker"`** (`bg_inverse: "aegleseeker_grey"`).
3. **Custom BG Perlu Konversi `PNG RGBA → RGB JPG` &/atau Upscale ke `1920×1440`:**
   - `RainyuU.codeLeviathan` (`tainted_conflict.png`): `1920×1440` **PNG RGBA (`3.9 MB`)** → konversi ke RGB JPG (`codeleviathan.jpg` atau `tainted_conflict.jpg`).
   - `San.SLIMEINCIDENT` (`slime.jpg`): `1281×960` **PNG RGBA palsu (`2.3 MB`)** → konversi ke RGB JPG + **upscale ke `1920×1440`**.
   - `KhronoLabyrinth.mutation` & `viyellasnightmare` (`wacca_conflict_simple.jpg`): `1281×960` (`720p`, **tidak ada** di vanilla APK) → upscale ke `1920×1440` (`wacca_conflict_simple.jpg`) atau pakai vanilla **`wacca_conflict`** / **`wacca_boss`**.
   - `RainyuU.Immaculate` (`gildedether_conflict.jpg`): `1280×960` (`720p`) → upscale ke `1920×1440` (atau gunakan `fof_bg_light.jpg` `5000×3750` dari `cats` yang di-downscale ke `1920×1440` sebagai light/conflict pair!).
   - `superemulator.zip` (`saikyostronger2.jpg`): `1280×960` (`720p`) → upscale ke `1920×1440` jika di-import terpisah.
   - **Sudah Valid (`1920×1440+` RGB JPG):** `absolute_end_viyella.jpg` (`1920×1440`, `What is Viyella dreaming about?`), `meme.jpg` (`3860×2896`, downscale opsional ke `1920×1440`), `fof_bg_light.jpg` (`5000×3750`, downscale ke `1920×1440`).

### C. Konfirmasi Wajib Chart `Rating >= 11.0` (`AGENTS.md` Check 2)
Seluruh chart `>= 11.0` yang **tidak memiliki BG custom / `side` eksplisit / ada tabrakan** wajib dikonfirmasi sebelum import:

| Lagu | CC & Diff | BG / Track di Arsip | Side | Status & Poin Konfirmasi |
|---|---|---|---|---|
| **Ascension to Heaven** | `12.0` FTR | Vanilla **`lethaeus`** | `1` (Conflict) | `lethaeus` valid di APK; **perlu konfirmasi** pakai `lethaeus` + pack (`lanota`/`single`) |
| **Immaculate** *(BYD)* | `12.1` BYD (`cats`) + `10.8` FTR (`RainyuU`) | `cats`: custom `fof_bg_light` (`light`); `RainyuU`: `gildedether_conflict` (`light`, `track: nijuusei`) | `0` (Light) | **Konfirmasi** merge ke pack `lanota` + pilihan BG (`fof_bg_light` / `gildedether_conflict`) |
| **Viyella's Nightmare** | `11.7` FTR *(koreksi dari `11+`)* | `wacca_conflict_simple` (`720p`) | `1` (Conflict) | **Konfirmasi** CC `11.7` (`ratingPlus: false`) & BG (`wacca_conflict_simple` upscale / `wacca_boss` / `wacca_conflict`) |
| **code:Leviathan** | `11.5` BYD | Custom `tainted_conflict.png` → RGB JPG | `1` (Conflict) | Custom BG tersedia; **konfirmasi** penamaan BG & pack (`single`) |
| **SLIME INCIDENT** | `11.4` BYD | Custom `slime.jpg` (`1281×960` PNG RGBA → upscale `1920×1440`) | `1` (Conflict) | Custom BG tersedia; **konfirmasi** pack (`single`) & CC `11.4` |
| **Ultimate Force** *(BYD)* | `11.4` BYD (`Potato`) | `chunithmthird_conflict` | `1` (Conflict) | Masuk slot `3.aff` di `ultimateforce` (ikuti BG parent `ultimateforce.jpg` + diff BG opsional) |
| **Viyella's Scream** | `11.3` FTR | **TIDAK ADA BG (`None`)** | `1` (Conflict) | **WAJIB KONFIRMASI** BG & track (`wacca_conflict` / `omatsuri_conflict` / `arcanaeden`?) |
| **Igallta** | `11.2` ETR | `arccreate-blender_vs_light.png` (`side: None`), `track: "rei"` | **`None`** | **WAJIB KONFIRMASI** `side` (`0` Light / `1` Conflict) & BG pengganti (`vs_light` / `rei` / custom Phigros) |
| **Hollow** | `11.0` FTR | Vanilla **`omatsuri_conflict`** | `1` (Conflict) | Valid di APK; **konfirmasi** `omatsuri_conflict` & CC (`11.0`) |
| **The Angel's Message** | `11.0` FTR | `message.jpg` *(**KOLISI** dengan `phigros/message`)* / `illust_69317501` | `0` (Light) | **WAJIB KONFIRMASI** pakai `theangelsmessage.jpg` atau artwork `illust_69317501` + pack (`kalpa`/`single`) |
| **Traxxendenza** | `11.0` FTR | Vanilla **`chunithmthird_conflict`** (`set: devil`) | `1` (Conflict) | Valid di APK; **konfirmasi** pack (`paraboot`/`takumi3`/`single`) |
| **Picasso** | `11.0` FTR | Vanilla **`lanota-light`** (`set: devil`) | `0` (Light) | Valid di APK; **konfirmasi** pack (`lanota`/`single`) |
| **Viyella's Destiny** | `11.0` FTR | **TIDAK ADA BG (`None`)** | `1` (Conflict) | **WAJIB KONFIRMASI** BG & track (`single_conflict` / `arcanaeden` / `tempestissimo`?) |
| **What is Viyella dreaming about?** | `11.0` FTR | Custom **`absolute_end_viyella.jpg`** (`1920×1440`), `track: "pentiment"` | `1` (Conflict) | Custom BG 1080p siap pakai; konfirmasi pack (`rotaeno`/`single`) |

---

## 5. Audit Audio: Loudness & Rekomendasi Jendela `preview.ogg` (`15–25s`)

**Penting:** Tidak ada satu pun dari **37 arsip** yang menyertakan `preview.ogg`. Semua lagu yang di-import wajib memiliki `preview.ogg` berdurasi **15–25 detik** serta field `audioPreview` & `audioPreviewEnd` yang sinkron di `songlist`.

| Lagu | Durasi | `mean_db` | `audioPreview` Arsip | Status Preview & Rekomendasi `preview.ogg` (Berbasis Puncak RMS 20s) |
|---|---:|---:|---|---|
| **Ether Second** *(skip)* | `128.00s` | `-15.3 dB` | `96000–114400` (`18.4s`) | Sudah di server (`ethersecond`) |
| **Fragment of Memories** | `169.99s` | **`-14.0 dB`** *(Pelan!)* | `77942–105994` (`28.1s`) | **Boost audio (`+4 dB` + limiter)**; potong ke **`77942–97942` (`20.0s`)** (RMS `73000–93000`) |
| **What is Viyella dreaming about?** | `219.24s` | **`-13.9 dB`** *(Pelan!)* | `None–5000` *(Kosong!)* | **Boost audio (`+4 dB` + limiter)**; potong puncak RMS **`58000–78000` (`20.0s`, `-11.7 dB`)** |
| **FIRE BIRD** | `130.73s` | **`-13.8 dB`** *(Pelan!)* | `84865–115465` (`30.6s`) | **Boost audio (`+3–4 dB`)**; potong ke **`84865–104865` (`20.0s`)** (RMS `78000–98000`) |
| **Fractured Angel** *(Potato BYD)* | `179.80s` | **`-13.1 dB`** | `65980–82525` (`16.5s`) | Rentang `16.5s` valid (jika blend pakai audio `philvee` `-12.7 dB` dengan **boost `+3 dB`** & **`73000–93000`**) |
| **Fractured Angel** *(philvee FTR)* | `180.84s` | **`-12.7 dB`** | `64677–83777` (`19.1s`) | Rentang **`64677–83777` (`19.1s`) valid** + boost ringan `+2–3 dB` |
| **Skibidi Toilet Takeover** | `140.76s` | `-12.3 dB` | `53201–66442` (`13.2s`) | Terlalu pendek; perpanjang ke **`48000–68000` (`20.0s`)** (puncak RMS `-8.7 dB`) + boost ringan `+2 dB` |
| **めめ** (*San.meme*) | `133.95s` | `-11.4 dB` | `2424–7424` (`5.0s`) | Terlalu pendek (`5s`); pakai puncak RMS **`48000–68000` (`20.0s`, `-7.7 dB`)** |
| **Picasso** | `156.61s` | `-11.0 dB` *(Lv. 11)* | `100800–128700` (`27.9s`) | Potong ke **`100800–120800` (`20.0s`)** (RMS `77000–97000`, `-6.2 dB`) + boost ringan `+2 dB` |
| **9876734123** | `125.35s` | `-10.8 dB` | `25986–38215` (`12.2s`) | Terlalu pendek; perpanjang ke **`25986–43986` (`18.0s`)** (atau puncak RMS `36000–56000`) |
| **Hollow** | `161.54s` | `-10.7 dB` *(Lv. 11)* | `92093–111069` (`19.0s`) | Rentang **valid (`19.0s`)**; pertimbangkan boost ringan (`+2 dB`) untuk Lv. 11 |
| **Forsaken Tale** | `153.07s` | `-10.7 dB` | `97391–111237` (`13.85s`) | Terlalu pendek; geser/perpanjang ke **`93000–111237` (`18.2s`)** atau `50000–70000` (`-7.0 dB`) |
| **Mutation** | `145.56s` | `-10.6 dB` | `None–5000` *(Kosong!)* | Pakai puncak RMS **`93000–113000` (`20.0s`, `-6.3 dB`)** |
| **Ascension to Heaven** | `312.32s` | `-10.0 dB` *(Lv. 12)* | `240000–284250` (`44.3s`) | Terlalu panjang; potong ke **`240000–260000` (`20.0s`)** (atau RMS puncak `25000–45000`, `-5.8 dB`) + pertimbangkan boost `+2 dB` |
| **we want to run** | `253.05s` | `-9.9 dB` | `21850–38467` (`16.6s`) | Rentang **valid (`16.6s`)** |
| **code:Leviathan** | `167.85s` | `-9.9 dB` *(Lv. 11.5)* | `117791–137791` (`20.0s`) | Rentang **valid (`20.0s`)**; pertimbangkan boost ringan `+1.5 dB` |
| **クリスマスなんて興味ないけど** | `153.53s` | `-9.7 dB` | `73455–104558` (`31.1s`) | Potong ke **`79000–99000` (`20.0s`, `-7.0 dB`)** |
| **Xenolith** | `137.26s` | `-9.6 dB` | `38853–62147` (`23.3s`) | Rentang **valid (`23.3s`)** |
| **ハードコア・シンドローム** | `155.39s` | `-9.5 dB` | `1342–10736` (`9.4s`) | Terlalu pendek (`9.4s`); pakai puncak RMS **`31000–51000` (`20.0s`, `-4.4 dB`)** |
| **Non-Melodic Ragez** | `139.40s` | `-9.1 dB` | `60876–81950` (`21.1s`) | Rentang **valid (`21.1s`)** |
| **Viyella's Malice** *(sano)* | `175.18s` | `-9.1 dB` | `95821–115536` (`19.7s`) | Pakai audio & preview eksisting `viyellasmalice` (SHA audio identik) |
| **Immaculate** *(RainyuU & cats)* | `190.33s` | `-9.0 dB` / `-8.9 dB` | RainyuU `830–29030` (`28.2s`) / cats `68315–87825` (`19.5s`) | Pakai rentang `cats` **`68315–87825` (`19.5s`)** atau puncak RMS `137000–157000` (`-6.2 dB`) |
| **MARENOL** *(Arthas & LightPlay)* | `149.26s` | `-8.9 dB` / `-8.7 dB` | `17142–32568` (`15.4s`) / `18300–32550` (`14.3s`) | Pakai **`17142–32568` (`15.4s`)** (`12000–32000` RMS `-6.8 dB`) |
| **SLIME INCIDENT** | `309.17s` | `-8.9 dB` | `22500–46500` (`24.0s`) | Rentang **valid (`24.0s`)** |
| **Igallta** | `122.58s` | `-8.3 dB` | `2870–19565` (`16.7s`) | Rentang **valid (`16.7s`)** (atau puncak RMS `86000–106000`, `-5.7 dB`) |
| **Traxxendenza** | `155.12s` | `-7.8 dB` | `27120–40620` (`13.5s`) | Terlalu pendek; perluas ke **`27120–45120` (`18.0s`)** (atau puncak RMS `120000–140000`, `-5.1 dB`) |
| **SUPER EMULATOR** *(zip)* | `176.43s` | `-7.8 dB` | *(Tanpa metadata)* | Puncak RMS **`134000–154000` (`20.0s`, `-3.9 dB`)** (atau ikuti eksisting) |
| **Ultimate Force** *(Potato)* | `149.38s` | `-7.4 dB` | `114666–124666` (`10.0s`) | Pakai `base.ogg` & `preview.ogg` eksisting `ultimateforce` |
| **The Angel's Message** | `303.00s` | `-7.3 dB` | `213250–270000` (`56.8s`) | Terlalu panjang; potong ke **`252000–272000` (`20.0s`, `-4.5 dB`)** |
| **Determination** | `263.28s` | `-6.8 dB` | `61818–87272` (`25.45s`) | Potong 454ms ke **`61818–86818` (`25.0s`)** |
| **Viyella's Destiny** | `298.68s` | `-6.4 dB` | `94666–116000` (`21.3s`) | Rentang **valid (`21.3s`)** |
| **Viyella's Nightmare** | `292.37s` | `-5.8 dB` | `205636–225274` (`19.6s`) | Rentang **valid (`19.6s`)** |
| **Dangeroooous Jungle** *(zip)* | `136.50s` | `-5.3 dB` | `1500–13500` (`12.0s`) | Terlalu pendek; pakai `107000–127000` (`20.0s`) atau eksisting `dangeroooous` |
| **Viyella's Scream** | `157.01s` | `-5.2 dB` | `78165–95779` (`17.6s`) | Rentang **valid (`17.6s`)** |

---

## 6. Spesifikasi Pemetaan Final Batch 10 & Poin Cek Terakhir

### A. Pemetaan Final Terkonfirmasi (`Pack Asal Game` + Sisanya `single`)

> **Catatan Standarisasi Teknis (`AGENTS.md` & APK `v2.0.0`):**
> - **Aturan Pack:** Lagu masuk ke pack game asalnya jika tersedia di `packlist` (`lanota`, `phigros`, `milthm`, `kalpa`, `takumi3`, `paraboot`, `vstasis`, `rotaeno`), dan sisanya ke **`single`**.
> - **Dream & Inscribed:** Pada `patch_arcaea.py` (`Patch 48`), label **`Dream`** aktif lewat **`"legacyftr": "dream"`** (`ratingClassAlias: 2`) khusus di slot **`ratingClass: 2` (`2.aff` / FTR)** (bukan `legacy11` atau BYD). *DIFF INSCRIBED* pada BYD memakai `"legacy11": true, "ratingClassAlias": 1`.
> - **Arc Designant vs Grey Trace:** Di `.aff`, `true` adalah grey trace (terlepas dari angka warna), sedangkan `color=2` pada `false` adalah green playable arc (`color=1` = red playable arc). Parameter `,designant` (`traceType == 2`) me-render **Designant crimson red trace** (non-playable).

| Lagu / Target ID | Pack (`set`) | Slot Diff & CC | `side` | `bg` / `bg_inverse` / `track` | Catatan Normalisasi, Merge & Audio |
|---|---|---|---|---|---|
| **`ethersecond`** *(n1d)* | — | **Skip** | — | — | 100% duplikat server (`ethersecond`). |
| **`viyellasmalice`** *(merge)* | `single` *(eksisting)* | **`2.aff` FTR `10.7`** *(sano)*; skip `Kiitsusha` (`4.aff` ada) | `1` *(eksisting)* | `arcanaeden`, **pastikan `"track": "arcana"`** | `sano` SHA audio identik dgn `base.ogg` server. |
| **`ultimateforce`** *(merge)* | `single` *(eksisting)* | **`3.aff` BYD `11.4`** *(Potato)* | `1` *(eksisting)* | `ultimateforce` *(eksisting)* | Shift `AudioOffset` ~`+14 ms` terhadap `base.ogg` eksisting. |
| **`dangeroooous`** *(merge)* | `single` *(eksisting)* | **`4.aff` ETR `10.8`** *(DevilFairladyZ)* | `0` *(eksisting)* | `tanoc_light` / `tanoc_conflict` *(eksisting)* | **`audioOverride: true`** (`4.ogg` & `4_preview.ogg`). |
| **`superemulator`** *(merge)* | `single` *(eksisting)* | **`3.aff` BYD `11.1`** *(chartDesigner: `""`)* | `4` *(eksisting)* | `pentiment` *(eksisting)* | **`audioOverride: true`** (`3.ogg` & `3_preview.ogg`). |
| **`ascensiontoheaven`** | **`lanota`** | **`2.aff` FTR `12.0`**, **`"legacyftr": "dream"`** *(belum ada di server → entri baru)* | `1` *(Conflict)* | `lethaeus` | Tetap `2.aff` FTR dengan label **`Dream`**, dummy `0/1.aff`, perpanjang/potong preview `20s`. |
| **`immaculate`** *(blend)* | **`lanota`** | **`2.aff` FTR `10.8`** (`"legacyftr": "dream"`) + **`3.aff` BYD `12.1`** (`"legacy11": true, "ratingClassAlias": 1`) | `2` *(Colorless)* | `exoplanetarymirage` *(custom server)* | Blend `RainyuU` + `cats`, **`audioOverride: true`** di `3.aff`, strip `.lua` & SC non-native. |
| **`picasso`** *(Picasso)* | **`lanota`** | **`2.aff` FTR `11.2`** | `0` *(Light)* | `lanota-light` / `lanota-conflict` | Dummy `0/1.aff`, upscale jacket `500px`. |
| **`fragmentofmemories`** | **`milthm`** | **`2.aff` FTR `10.3`**, **`"legacyftr": "dream"`** | `0` *(Light)* | `prelude_light` / `prelude_conflict` | Boost audio (`-14.0 dB`), dummy `0/1.aff`. |
| **`fracturedangel`** *(blend)* | **`phigros`** | **`2.aff` FTR `10.9`** (`philvee`) + **`3.aff` BYD `10.5`** (`Potato`) | `2` *(Colorless)* | **`finale_light` / `finale_conflict`** | Judul sama **`Fractured Angel`** (hapus `(cut ver.)`); `audioOverride: true` pada `3.aff`. |
| **`igallta`** *(Igallta)* | **`phigros`** | **`4.aff` ETR `11.2`** *(+ dummy `0/1/2`)* | `1` *(Conflict)* | `vs_conflict` / `vs_light` | Perpanjang `19× zero_arc_at`, `track: "rei"` (opsional). |
| **`nonmelodicragez`** | **`phigros`** | **`3.aff` BYD `10.6`** *(gimmick `2.aff`)* + dummy `0/1/2` | `1` *(Conflict)* | `single2_conflict` / `single2_light` | Memakai versi gimmick di BYD (`3.aff`); FTR placeholder `0`. |
| **`theangelsmessage`** | **`kalpa`** | **`2.aff` FTR `11.3`** *(hapus PST/PRS, dummy `0/1.aff`)* | `2` *(Colorless)* | Custom **`theangelsmessage.jpg`** *(dari `message.jpg` zip → upscale `1920×1440`)* | Rename wajib dari `message.jpg` untuk menghindari kolisi dengan `phigros/message`. |
| **`traxxendenza`** | **`takumi3`** | **`2.aff` FTR `11.4`** | `4` *(Lephon Dark)* | `chunithmthird_conflict` | Dummy `0/1.aff`, perpanjang preview `18–20s`. |
| **`xenolith`** | **`paraboot`** | **`2.aff` FTR `9.9`** (`9+`) | `1` *(Conflict)* | `single2_conflict` / `single2_light` | `chartDesigner` dipertahankan **`"【Finding Sexy Jews】"`**. |
| **`wewanttorun`** *(we want to run)* | **`vstasis`** | **`2.aff` FTR `10.9`** | `0` *(Light)* | `aegleseeker_grey` *(tanpa inverse)* | Hapus file sampah `QQ截图...png` & `aegleseeker.jpg` `720p`. |
| **`whatisviyelladreaming`** | **`single`** | **`2.aff` FTR `11.0`** | `1` *(Conflict)* | Custom `absolute_end_viyella.jpg` (`1920×1440`), `track: "pentiment"` | Boost audio (`-13.9 dB`). |
| **`9876734123`** | **`single`** | **`2.aff` FTR `10.3`** | `0` *(Light)* | `prelude_light` / `prelude_conflict` | Pastikan string `"9876734123"`, perpanjang preview. |
| **`marenolfinal`** *(blend Arthas+LP)* | `single` | **`2.aff` FTR `9.7` (`Arthas`, `"legacyftr": "dream"`)** + **`3.aff` BYD `10.5` (`LightPlay`)** | `1` *(Conflict)* | `bg: "tokonagi"`, `track: "tempestissimo"` | `LightPlay`: `max=miss,miss=max` → `noinput`, `anglex/y × 10`, semua arc `color=3` → `,designant` (`3.aff` `audioOverride` jika butuh offset terpisah). |
| **`determination`** | `single` | **`2.aff` FTR `10.7`** | `1` *(Conflict)* | `vs_conflict` / `vs_light` | Dummy `0/1.aff`, `.aff` bersih. |
| **`forsakentale`** | `single` | **`2.aff` FTR `10.9`** | `0` *(Light)* | `chuni-worldvanquisher` | Dummy `0/1.aff`. |
| **`hollow`** *(Hollow)* | `single` | **`2.aff` FTR `11.2`** | `1` *(Conflict)* | `omatsuri_conflict` / `omatsuri_light` | Dummy `0/1.aff`. |
| **`mutation`** *(Mutation)* | `single` | **`2.aff` FTR `10.8`** | `1` *(Conflict)* | `wacca_conflict` / `wacca_light` | Ganti `wacca_conflict_simple`, dummy `0/1.aff`. |
| **`viyellasdestiny`** | `single` | **`2.aff` FTR `11.0`** | `1` *(Conflict)* | `arcanaeden` | Dummy `0/1.aff`. |
| **`viyellasnightmare`** | `single` | **`2.aff` FTR `11.7`** (`11`, `ratingPlus: false`) | `1` *(Conflict)* | `wacca_boss` | Dummy `0/1.aff`. |
| **`viyellasscream`** | `single` | **`2.aff` FTR `11.3`** | `1` *(Conflict)* | `ongeki_conflict` / `ongeki_light` | Dummy `0/1.aff`. |
| **`firebird`** *(FIRE BIRD)* | `single` | **`2.aff` FTR `9.5`** | `1` *(Conflict)* | `vs_conflict` / `vs_light` | Boost audio (`-13.8 dB`), upscale jacket `400px`. |
| **`christmasnante`** | `single` | **`2.aff` FTR `9.4`** | `0` *(Light)* | `musedash_light` / `musedash_conflict` | Jacket PNG→JPG, strip `groupalpha`/`2.sc.json`. |
| **`meme`** *(めめ)* | `single` | **`3.aff` BYD `8.9`** (`8+`, + dummy `0/1/2`) | `0` *(Light)* | Custom `meme.jpg` (`1920×1440`) | Preview puncak RMS `20s`. |
| **`skibiditoilettakeover`** | `single` | **`2.aff` FTR `10.1`** | `1` *(Conflict)* | `observer_conflict` / `observer_light` | Dummy `0/1.aff`, perpanjang preview `20s`. |
| **`hardcoresyndrome`** | `single` | **`2.aff` FTR `10.7`** *(PST/PRS dummy `0`)* | `1` *(Conflict)* | `tanoc_conflict` | Ganti ID dari `battleno2`, hapus entri `tempestissimo`, jacket PNG→JPG. |
| **`codeleviathan`** *(code:Leviathan)* | `single` | **`3.aff` BYD `11.5`** *(+ dummy `0/1/2`)* | `4` *(Lephon Dark)* | Custom `tainted_conflict.png` → `codeleviathan.jpg` | Strip TG non-native, perpanjang `15× zero_arc_at`. |
| **`slimeincident`** *(SLIME INCIDENT)* | `single` | **`3.aff` BYD `11.4`** *(+ dummy `0/1/2`)* | `1` *(Conflict)* | Custom `slime.jpg` (PNG RGBA → `1920×1440` JPG) | Preview `22500–46500` valid. |

---

### B. Ringkasan Siap Eksekusi (Batch 10)
- **Skip (`2`):** `n1d.ethersecond` (identik server), `Kiitsusha.ViyellasMalice` (identik server).
- **Merge ke Lagu Eksisting Server (`4`):**
  - `viyellasmalice`: tambah `2.aff` (`sano` FTR `10.7`) + set `"track": "arcana"`.
  - `ultimateforce`: tambah `3.aff` (`Potato` BYD `11.4`, offset `+14 ms`).
  - `dangeroooous`: tambah `4.aff` (`DevilFairladyZ` ETR `10.8`, `audioOverride: true`).
  - `superemulator`: tambah `3.aff` (zip `superemulator` BYD `11.1`, `chartDesigner: ""`, `audioOverride: true`).
- **Masuk Pack Asal (`11` lagu baru, 2 blend internal):**
  - `lanota`: `ascensiontoheaven` (`FTR 12.0` `Dream`), `immaculate` (`Dream` FTR `10.8` + `Inscribed` BYD `12.1`, `exoplanetarymirage`), `picasso` (`FTR 11.2`).
  - `milthm`: `fragmentofmemories` (`FTR 10.3` `Dream`).
  - `phigros`: `fracturedangel` (`FTR 10.9` + `BYD 10.5`, `finale_light`/`finale_conflict`), `igallta` (`ETR 11.2`), `nonmelodicragez` (`BYD 10.6` gimmick).
  - `kalpa`: `theangelsmessage` (`FTR 11.3`, custom `theangelsmessage.jpg` upscale `1920×1440`).
  - `takumi3`: `traxxendenza` (`FTR 11.4`).
  - `paraboot`: `xenolith` (`FTR 9.9`, pertahankan charter zip).
  - `vstasis`: `wewanttorun` (`FTR 10.9`).
- **Masuk `single` (`17` lagu baru, 1 blend internal):**
  - `marenolfinal` (`Arthas` `FTR 9.7` `Dream` + `LightPlay` `BYD 10.5`, `max=miss`/`miss=max` → `noinput`, `anglex/y × 10`, semua `color=3` → `,designant`, `bg: tokonagi`, `track: tempestissimo`), `whatisviyelladreaming`, `9876734123`, `determination`, `forsakentale`, `hollow`, `mutation`, `viyellasdestiny`, `viyellasnightmare`, `viyellasscream`, `firebird`, `christmasnante`, `meme` (`BYD 8.9`), `skibiditoilettakeover`, `hardcoresyndrome`, `codeleviathan` (`BYD 11.5`), `slimeincident` (`BYD 11.4`).


