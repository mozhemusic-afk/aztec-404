# BRUNO & ZIP · Karakter Sayfaları + Pilot Short "PANKEK PROTOKOLÜ" · Üretim Paketi

**Kaynaklar:** Seri Kitabı v1 (`docs/BRUNO_ZIP_Seri_Kitabi.md`), Bruno & Zip karakter sayfası (ön + yan görünüm), Gemi-Ev ortam konsepti (16:9).
**Araç zinciri:** ChatGPT (karakter sheet'leri ve keyframe görselleri) → Seedance / HappyWan (video) → CapCut (kurgu ve ses).
**Format:** 9:16, 1080×1920, 24 fps, 60 saniye (12 plan × 5 saniye, 4 part × 15 saniye).
**Dil:** Diyalog yok. Karakterler yalnızca homurtu, cıvıltı ve ses efektleriyle anlatır. Ekranda hiçbir yazı yok.

---

## A · Üretim sırası

**Elimizde olanlar (onaylı referans):**
- **Karakter sayfası:** Bruno ve Zip, ön ve yan görünüm. Tasarımı kilitliyor.
- **Ortam konsepti:** Gemi-Ev, yatay 16:9. Dünyayı kilitliyor.

**Video üretiminden önce eksikler.** Hepsi mevcut referanslar eklenerek, aynı ChatGPT sohbetinde üretilir:
1. **Bruno ve Zip, 3/4 ve arka görünüm** (D1). Sayfada arka görünüm yok; Zip'in kuyruğu ve Bruno'nun omuz kürkü arkadan tanımlanmalı.
2. **Bruno ifade sayfası** (D2) ve **Zip ifade sayfası** (D3)
3. **KRANK + MARTI ÇETESİ sayfası** (D4)
4. **Gemi-Ev iç mekânları:** Bruno'nun güvertesi ve Zip'in atölyesi (D5)
5. **Gemi-Ev dikey (9:16) açılış planı** (D6). Mevcut konsept yatay; Shorts için dikey kompozisyon gerekir.
6. **Prop sayfası** (D7)

Ardından KF01–KF12 keyframe'leri sırayla üretilir. Her keyframe'de bir önceki keyframe ve ilgili sayfalar referans olarak verilir.

**Referans görselleri hazırlama:**
- Karakter sayfasındaki **"BRUNO & ZIP" logosunu kırparak çıkar**. Referans görseldeki yazı video modellerine sızıp kareye harf olarak geri dönebilir.
- Karakter sayfasını ikiye böl: yalnızca Bruno, yalnızca Zip. Tek karakterlik referans, karakterlerin birbirine karışma riskini azaltır.

**Genel ChatGPT kuralları:**
- Sheet'i ilk denemede beğenince **aynı sohbette** devam et: "Keep the exact same character design" diyerek varyasyon iste. Yeni sohbet karakteri değiştirir.
- Etiket yazısı isteme. Görsel modeller harfleri bozar. Etiketleri gerekirse Canva'da ekle.
- Prompt'larda **hiçbir mevcut çizgi film adı kullanılmaz** (Grizzy, Masha, Oddbods vb.). Hem telif riski hem de modeli o tasarıma çeker.

---

## B · STYLE LOCK ve NEGATIVE

**STYLE LOCK (EN), her görsel ve video prompt'unun başına eklenir:**
```
Premium stylized 3D animated series look, soft rounded sculpted forms with clear readable silhouettes, tactile stylized fur with soft clumped strands and bright rim light, slightly exaggerated cartoon proportions, appealing friendly faces with large expressive eyes. World: a tiny tropical island where the tide washes up old technology. Palette: lagoon turquoise, deep teal, warm beach sand, sunshine yellow, coral orange accents; shadows lean turquoise. One warm motivated sun key light with turquoise sky fill, gentle global illumination. Clean staging for silent physical comedy.
```

**NEGATIVE (her prompt'un sonuna eklenir):**
```
No text, no letters, no numbers, no logos, no watermark, no subtitles, no speech bubbles. No clothing on the animals except the listed accessories. No realistic or scary gorilla, no bared fangs, no horror. No extra characters. No photorealism, no anime style, no 2D flat style.
```

---

## C · Karakter kilitleri

Kilitler kelimesi kelimesine aynı kalır. Prompt'larda `[BRUNO]`, `[ZIP]` gibi geçen yerlere bu metinler yapıştırılır.

**[BRUNO]**
```
BRUNO: a big gentle gorilla, very tall and heavy, huge round pot belly, long thick arms hanging down with big knuckles near the ground; dark brown-black shaggy fur with a thick silver-grey fur mantle covering his shoulders and upper arms; a small tuft of fur sticking up on top of his head; smooth warm brown face, chest skin, hands and feet; kind amber-brown eyes under a heavy, very expressive brow, a soft content smile; a bright yellow terry-cloth sports headband. Calm, careful, delicate body language despite his size: he handles tiny things with great tenderness.
```

**[ZIP]**
```
ZIP: a small cheeky raccoon inventor standing upright on two legs, the tips of his ears reaching the bottom of Bruno's belly; slim body, pointed ears, pointed snout with a black nose; soft grey fur, cream-white chest and belly, black bandit mask around the eyes, big bright turquoise eyes; thick fluffy tail with black and grey rings; orange-framed aviator goggles with clear round lenses worn pushed up on his forehead on an orange strap. Quick, springy, confident poses, often hands on hips.
```

**[KRANK]**
```
KRANK: a grumpy little hermit crab, coral-orange, one oversized claw, two tall stalk eyes with heavy grumpy eyelids; instead of a shell he lives inside a piece of junk (in this episode: an old chrome toaster).
```

**[GULLS]**
```
THE GULL GANG: three cartoon seagulls, white and pale grey with yellow beaks: GAK, tall and long-necked with a smug half-lidded look; TOMBUL, round and chubby, always chewing; MINNOŞ, the smallest, fluffy, with big shy eyes.
```

**[MINIK]**
```
MINIK: Bruno's tiny bonsai tree in a small coral-orange pot, three round puffs of bright green leaves on a twisted little trunk.
```

**[GEMI-EV]**
```
THE SHIP HOUSE: on a tropical beach, an old wooden ship hull turned into a house, painted cream with a faded red stripe, sitting on wooden stilts above the sand, with a wide wooden staircase down to the beach; a curved turquoise corrugated-metal roof with rivets; a giant round brass porthole window; an open veranda deck under the roof with a yellow hammock, potted plants, hanging lanterns, a life ring and rope railings. Bolted to its side: Zip's workshop, a rusty orange riveted fuselage with a white stripe, round hatch doors and cockpit windows, cluttered with tools; on top of it a lattice tower with a big yellow propeller windmill and copper tanks. From the workshop, a long roller-conveyor pier runs out over the turquoise lagoon on wooden posts wrapped in rope. Palm trees, a waterfall over black rocks, red hibiscus, a coral reef in clear water, a volcano island on the horizon.
```

---

## D · Eksik sayfaların prompt'ları (ChatGPT görsel)

Her prompt şöyle kurulur: `[STYLE LOCK]` + aşağıdaki prompt + `[NEGATIVE]`. İlgili referans görsel(ler) eklenir ve prompt'un başına şu cümle konur:
```
Use the attached reference image as the exact, final character design. Keep every detail identical: proportions, fur colours, face, accessories.
```

**D1 · Bruno ve Zip: 3/4 ve arka görünüm** (referans: karakter sayfası)
```
3D animation character model sheet, 16:9, clean warm off-white background, matching the attached sheet's lighting and scale. [BRUNO] and [ZIP] at the same relative scale as the reference, each shown in two more views aligned on one ground line: three-quarter front view and back view. Bruno's back view shows the silver-grey mantle on his shoulders and the dark fur of his back; Zip's back view shows his full ringed tail and the goggle strap.
```

**D2 · Bruno ifade sayfası** (referans: Bruno)
```
Professional 3D animation expression sheet, 16:9, clean warm off-white background, 3 rows × 3 bust portraits of the exact same character: [BRUNO]. Expressions: content and peaceful with eyes closed humming; one eyebrow raised in suspicion; horrified panic with tiny pupils; eyes huge and sparkling with delight; arms crossed, stubborn pout; gentle loving smile while holding a tiny bonsai; startled by a tiny bug, leaning away; exhausted and sweaty; proud, chest puffed.
```

**D3 · Zip ifade sayfası** (referans: Zip)
```
Professional 3D animation expression sheet, 16:9, clean warm off-white background, 3 rows × 3 bust portraits of the exact same character: [ZIP]. Expressions: brilliant idea, goggles snapping down over his eyes; mischievous grin; deep concentration, tongue out, tapping claws together; terrified of water, fur standing on end; guilty innocent smile hiding something behind his back; triumphant with arms up; dizzy after a crash, goggles crooked; pleading puppy eyes; smug, hands on hips.
```

**D4 · KRANK + MARTI ÇETESİ**
```
3D animation character sheet, 16:9, clean warm off-white background. Left half: [KRANK] in four views (front, side, back, top), plus three small variants of him wearing different junk as his shell: a chrome toaster, an old game controller, a dented teapot. Right half: [GULLS] standing in a row in front view, then each one again in a flying pose.
```

**D5 · Gemi-Ev iç mekânları** (referans: ortam konsepti)
```
3D animation environment design sheet, 16:9, matching the attached environment concept exactly. Left: Bruno's veranda deck under the curved turquoise roof, seen from the stairs: a small wooden table, the yellow hammock, potted plants, hanging lanterns, a shelf on the railing with a tiny bonsai, the giant round porthole window behind; cosy and perfectly tidy. Right: inside Zip's orange riveted fuselage workshop: chaotic piles of washed-up junk, a workbench, a chalkboard, a rusty bicycle generator with a long cable, the round hatch door open to the roller-conveyor pier. No characters.
```

**D6 · Gemi-Ev dikey açılış planı** (referans: ortam konsepti)
```
Vertical 9:16 establishing shot of [GEMI-EV], matching the attached environment concept exactly, from a low angle on the wet sand at the waterline, morning light. The ship house and the orange workshop with its yellow propeller fill the upper half; the turquoise lagoon, the roller-conveyor pier and a floating wooden crate fill the lower half. No characters.
```

**D7 · Prop sayfası**
```
3D animation prop design sheet, 16:9, clean warm off-white background, evenly spaced: [MINIK] from front and side; a weathered wooden crate with a mysterious glowing turquoise spiral symbol on its side, wet with seaweed; an old dented tennis-ball launcher machine; the same launcher modified with a frying pan bolted on top; a bicycle generator made of a rusty bicycle on a stand with a dynamo and a long cable; a perfect fluffy pancake with banana slices arranged in an exact row; a tiny pair of tweezers.
```

---

## E · Senaryo (60 saniye)

**Logline:** Zip, Bruno'nun kutsal pankek törenini kıyıya vuran bir tenis topu makinesiyle "otomatikleştirir". Gemi-ev pankek yağmuruna, ada da bir martı ziyafetine dönüşür.

```
BRUNO & ZIP — PILOT SHORT: PANKEK PROTOKOLÜ

PART 1 — 00:00-00:15

1. EXT. LAGOON BEACH — DAWN
A wooden crate drifts in on the tide and bumps against the end of the
roller-conveyor pier. A turquoise spiral symbol on its side glows
faintly. On the sand, KRANK peeks out of his toaster, eyes the crate
as a possible new home.

2. EXT. SHIP HOUSE, BRUNO'S VERANDA — MORNING
BRUNO, wearing a tiny apron, sits at his little table on the veranda
and places banana slices on a pancake with tweezers, in a perfect
straight row. He hums. Perfection.

3. EXT. BRUNO'S VERANDA — CONTINUOUS
Tak-tak-tak from the orange workshop bolted next door. The turquoise
roof rattles and a puff of rust dust falls onto the pancake.
Bruno freezes. One eyebrow slowly rises.

PART 2 — 00:15-00:30

4. INT. ZIP'S WORKSHOP (ORANGE FUSELAGE) — MORNING
The crate rolls in along the roller conveyor. ZIP pries it open: an
old tennis-ball launcher. His goggles snap down over his eyes. Idea.
He sketches on the chalkboard: launcher + frying pan.

5. INT. ZIP'S WORKSHOP — CONTINUOUS
Fast assembly. Zip bolts a frying pan onto the launcher and tosses the
bicycle generator's cable out through the round hatch door.

6. EXT. BRUNO'S VERANDA — CONTINUOUS
Zip drops into frame hanging upside down from the edge of the
turquoise roof and holds up a chalk drawing of a bicycle. Bruno
crosses his arms. Zip flips the board: a drawing of a giant tower of
pancakes. Bruno's eyes go huge.

PART 3 — 00:30-00:45

7. EXT. BRUNO'S VERANDA — LATER
Bruno pedals the bicycle generator. The machine whirs and flips one
perfect pancake onto his plate. A giant hand and a tiny paw high-five.

8. EXT. BRUNO'S VERANDA — CONTINUOUS
Faster. Pancakes splat against the hull and the roof. Zip reaches for the small
stop switch... and slams the big red button instead. TURBO.

9. EXT. SHIP HOUSE — CONTINUOUS
Pancakes shoot off the veranda and out of the giant porthole like
frisbees, over the lagoon. The GULL GANG swoops in and snatches them
mid-air.

PART 4 — 00:45-01:00

10. EXT. BRUNO'S VERANDA — SUNSET LIGHT, SLOW MOTION
A pancake spins toward MINIK the bonsai. Bruno dives and blocks it
with a frying pan, gently, like catching an egg.

11. EXT. BRUNO'S VERANDA — CONTINUOUS
Zip yanks the power cable. It was plugged into Krank's toaster shell.
Krank storms off, offended. The machine sputters and dies.

12. EXT. LAGOON BEACH — DAWN, NEXT DAY
Bruno and Zip asleep in the yellow hammock on the veranda, surrounded
by pancakes. A new crate drifts in and bumps against the end of the
pier. The spiral glows. (LOOP to scene 1.)
```

**Döngü kararı:** Son plan (12) yeni bir kasanın iskeleye gelişiyle biter ve kompozisyonu Plan 1'in açılış karesiyle aynıdır. Shorts başa sardığında hikâye "ertesi sabah" olarak yeniden başlar. Bu hem son gag hem de izlenme süresini artıran mekanizma.

---

## F · Shot list

| # | Zaman | Plan ve kamera | Aksiyon | Ses |
|---|---|---|---|---|
| 1 | 00:00–00:05 | Geniş, sabit, alçak kum seviyesi (D6 kompozisyonu) | Kasa iskelenin ucuna çarpar, spiral parlar, Krank bakar | Dalga, tek bir çan notası |
| 2 | 00:05–00:10 | Orta plan, sabit | Bruno cımbızla muz dilimlerini dizer | Bruno'nun mırıltısı |
| 3 | 00:10–00:15 | Bruno'ya yakın plan, sabit | Yan atölyeden vuruşlar, çatıdan pas tozu düşer, tek kaş kalkar, donma | "Tak-tak-tak", sac çatı tıkırtısı, sonra sessizlik |
| 4 | 00:15–00:20 | Alçak kamera, Zip göz hizası | Kasa makaralardan içeri yuvarlanır, açılır, gözlük göze iner, tahtaya çizim | Tahta gıcırtısı, "tık-tık", üç notalı ıslık |
| 5 | 00:20–00:25 | Hızlı kesmeler, yakın planlar | Montaj, kablo yuvarlak kapıdan dışarı atılır | Vida, çekiç, "boing" |
| 6 | 00:25–00:30 | Orta plan, sabit; Zip çatı kenarından baş aşağı sarkar | Bisiklet çizimi → kollar kavuşur → pankek kulesi çizimi → gözler büyür | Homurtu, sonra iki notalı "hmm-MM" |
| 7 | 00:30–00:35 | Geniş, sabit | Pedal, ilk mükemmel pankek, el çakma | Dinamo vızıltısı, "tak!" |
| 8 | 00:35–00:40 | Geniş, sabit | Pankekler gövdeye ve çatıya yapışır, Zip kırmızı tuşa basar | Hızlanan motor, "şlap şlap" |
| 9 | 00:40–00:45 | Dış, hava çekimi, bölümün tek hareketli kamerası | Verandadan ve lombozdan lagünün üstüne fırlayan pankekler, martılar yakalar | Martı çığlıkları, motor uğultusu |
| 10 | 00:45–00:50 | Orta plan, ağır çekim, gün batımı ışığı | Bruno tavayla Minik'i kurtarır | Müzik kesilir, tek kalp atışı |
| 11 | 00:50–00:55 | Orta plan, sabit | Fiş Krank'ın tost makinesinden çıkar, Krank gider, makine söner | Kablo "pop", sönen motor |
| 12 | 00:55–01:00 | Geniş, sabit, Plan 1 ile aynı kompozisyon | Hamakta uyuyan ikili, yeni kasa iskeleye çarpar, spiral parlar | Horlama, dalga, Plan 1'in çan notası |

---

## G · Color script

| Blok | Planlar | Renk ve ışık | Anlam |
|---|---|---|---|
| A | 1 | Şafak: turkuaz → soluk altın | Merak, yeni nesne |
| B | 2–3 | Sıcak sabah ışığı, düzenli ve sakin iç mekân | Bruno'nun ritüeli |
| C | 4–6 | Turuncu atölyenin sıcak lamba ışığı, dağınık | Zip'in fikri |
| D | 7–9 | Öğle: doygun turkuaz ve beyaz, maksimum enerji | Kaos tırmanıyor |
| E | 10–11 | Gün batımı mercanı, ağır çekim | Doruk: sevilen şey tehlikede |
| F | 12 | Plan 1'in şafak paletine dönüş | Döngü |

---

## H · Keyframe prompt'ları (KF01–KF12, ChatGPT görsel)

**Kullanım:** `[STYLE LOCK]` + ilgili karakter kilitleri + aşağıdaki satır + `[NEGATIVE]`. Oran 9:16. Referans olarak sheet'ler ve bir önceki keyframe verilir. Bu kareler video araçlarında **başlangıç karesi (start frame)** olarak kullanılır.

**KF01 · Gelgit açılışı · Döngü noktası** (referans: D6)
```
Vertical 9:16, static wide shot from a low angle on the wet sand at the waterline, 24mm feel, dawn, the same composition as the vertical establishing shot of [GEMI-EV]. A weathered wooden crate drifts on the clear turquoise water and bumps against the end of the roller-conveyor pier, a turquoise spiral symbol on its side glowing faintly. In the lower right foreground on the sand, [KRANK] peeks out of his chrome toaster, staring at the crate. Pale gold dawn light, turquoise sky.
```

**KF02 · Ritüel**
```
Vertical 9:16, medium static shot, eye level, on Bruno's veranda deck of [GEMI-EV], warm morning light under the curved turquoise roof. [BRUNO] wearing a tiny apron sits at a small wooden table, holding tiny tweezers in his huge fingers, placing the last banana slice in a perfect straight row on a fluffy pancake. Eyes closed, blissful hum. The yellow hammock and [MINIK] on the railing shelf behind him.
```

**KF03 · Toz**
```
Vertical 9:16, close-up on [BRUNO]'s face and the pancake, static. The turquoise corrugated roof above rattles and a small puff of rust dust drifts down onto the perfect pancake. Bruno frozen, tweezers in mid-air, one eyebrow raised high in slow suspicion, the other eye half closed.
```

**KF04 · Fikir**
```
Vertical 9:16, low camera at raccoon eye level, inside Zip's cluttered orange riveted fuselage workshop of [GEMI-EV]. The wooden crate has just rolled in on the roller conveyor through the round hatch door; [ZIP] has pried it open; inside lies an old dented tennis-ball launcher. Zip's orange goggles have snapped down over his eyes, his face ecstatic. A chalkboard behind him shows a simple chalk drawing of the launcher plus a frying pan.
```

**KF05 · Montaj**
```
Vertical 9:16, dynamic close shot, slight dutch angle, inside the orange workshop. [ZIP] mid-motion bolting a frying pan onto the tennis-ball launcher with a tiny wrench, goggles down, sparks and a bolt flying, tail whipping. In the background a coiled cable flies out through the open round hatch door.
```

**KF06 · İkna**
```
Vertical 9:16, medium static shot on Bruno's veranda. [ZIP] hangs upside down from the edge of the turquoise roof at the top of the frame, goggles on his forehead, holding up a small chalkboard with a chalk drawing of a towering stack of pancakes. [BRUNO] below at his table, arms crossed, but his amber eyes huge and sparkling with sudden desire.
```

**KF07 · İlk pankek**
```
Vertical 9:16, wide static shot on Bruno's veranda. [BRUNO] pedals a rusty bicycle generator; its cable runs to the tennis-ball launcher with a frying pan bolted on top, which has just flipped one perfect golden pancake mid-air, landing onto Bruno's plate. [ZIP] stands on the table; Bruno's giant hand and Zip's tiny paw meet in a high-five.
```

**KF08 · Turbo**
```
Vertical 9:16, wide static shot on Bruno's veranda, chaos. Pancakes stuck flat to the wooden hull, the porthole glass and the underside of the turquoise roof, more flying through the air. [BRUNO] pedals in panic, legs blurred. On the machine, [ZIP] slams a big red button with both paws, ignoring a tiny stop switch next to it.
```

**KF09 · Martı ziyafeti**
```
Vertical 9:16, exterior high shot looking down at [GEMI-EV] and the lagoon in bright midday light, the yellow propeller spinning. Pancakes shoot off the veranda and out of the giant porthole like frisbees over the turquoise water. [GULLS] swoop through the frame catching them mid-air: GAK with a pancake in his beak, TOMBUL with three stacked in his mouth, MINNOŞ holding one gently.
```

**KF10 · Kurtarış**
```
Vertical 9:16, medium shot on Bruno's veranda, slow-motion feeling, warm coral sunset light under the turquoise roof. A pancake spins through the air toward [MINIK] on the railing shelf. [BRUNO] in a full horizontal dive, holding a frying pan up with heartbreaking tenderness to block it just in time. Dust particles hang in the light.
```

**KF11 · Fiş**
```
Vertical 9:16, medium static shot on the pancake-covered veranda. [ZIP] has just yanked the power cable; its plug has popped out of the chrome toaster that is [KRANK]'s shell. Krank, deeply offended, marches away down the wooden stairs with his toaster, claw raised. The machine sputters a last puff of smoke.
```

**KF12 · Döngü kapanışı**
```
Vertical 9:16, static wide shot from a low angle on the wet sand at the waterline, 24mm feel, dawn, exactly the same composition as KF01. Up on the veranda of [GEMI-EV], [BRUNO] and [ZIP] asleep together in the yellow hammock, pancakes everywhere. A new weathered wooden crate drifts in and bumps against the end of the roller-conveyor pier, turquoise spiral glowing faintly. Pale gold dawn light, turquoise sky.
```

---

## I · Video prompt'ları (4 × 15 saniye)

**Kullanım kuralları:**
- Her part'ın başlangıç karesi ilgili keyframe'dir (Part 1 → KF01, Part 2 → KF04, Part 3 → KF07, Part 4 → KF10).
- Her part'a referans olarak eklenir: logosu kırpılmış karakter sayfası (Bruno ve Zip ayrı ayrı), D1 ve ortam konsepti. Krank veya martılar varsa D4.
- Part 2–4'te istenirse bir önceki part'ın son karesi başlangıç karesi olarak verilebilir. Plan değiştiren part'larda keyframe daha güvenli.
- Diyalog yok. Prompt'larda konuşma tarif edilmez. Ses efektleri CapCut'ta eklenir; aracın kendi sesi kullanılacaksa yalnızca ses efektleri ve müzik istenir.
- **Araç seçimi (test önerisi):** Kesmeli part'lar (2 ve 3) çok planlı üretime uygun. Part 1 ve 4 tek kamerada uzun planlar içeriyor, tek ve kesintisiz plan üreten araçlarda (ör. HappyWan) daha tutarlı olabilir. 15 saniyeden kısa klip veren araçta her part iki parçaya bölünür: [0-10s] ve [10-15s].

### PART 1 · 00:00–00:15
```
STYLE: [STYLE LOCK]. Vertical 9:16, 24fps. Silent physical comedy, no speech, no dialogue; only ambient sound effects.
CHARACTERS: [BRUNO], [ZIP], [KRANK]. Bruno wears a tiny apron in this part.
OPENING FRAME: KF01. Dawn at the waterline, the ship house above, a crate at the end of the roller pier, Krank in his toaster on the right.
[0-5s] Static low wide shot: gentle waves lap the sand; the crate bobs and bumps twice against the end of the pier; the turquoise spiral on its side pulses once; Krank slowly rises out of his toaster and narrows his eyes at it.
[5-10s] Cut to Bruno's tidy veranda under the turquoise roof, medium static shot: Bruno, blissful with eyes closed, places banana slices on a pancake with tiny tweezers, one by one in a perfectly straight row, his huge body perfectly still, only his fingers moving delicately.
[10-15s] Close-up, static: three sharp knocks from the workshop next door rattle the corrugated roof; a puff of rust dust drifts down onto the pancake; Bruno freezes completely; one eyebrow rises slowly and holds; nothing else moves.
CLOSING FRAME: Bruno frozen with one eyebrow raised, dust on the pancake.
```

### PART 2 · 00:15–00:30
```
STYLE: [STYLE LOCK]. Vertical 9:16, 24fps. Silent physical comedy, no speech.
CHARACTERS: [BRUNO], [ZIP].
OPENING FRAME: KF04. Zip's orange fuselage workshop, crate open, goggles down.
[0-5s] Low camera at raccoon eye level: Zip pulls an old tennis-ball launcher out of the crate; his goggles snap down over his eyes with a click; he scribbles fast chalk lines on the chalkboard behind him.
[5-10s] Quick close cuts: Zip's paws spin a wrench, a frying pan clanks onto the launcher, a bolt flies off and bounces; Zip kicks a coiled cable out through the round hatch door and it unrolls away.
[10-15s] Bruno's veranda, medium static shot: Zip swings down upside down from the edge of the turquoise roof holding a small chalkboard with a drawing of a bicycle; Bruno crosses his arms and turns his head away; Zip flips the board to a drawing of a giant tower of pancakes; Bruno's eyes slowly grow huge and sparkle.
CLOSING FRAME: Bruno, arms still crossed, eyes huge with desire; Zip grinning upside down.
```

### PART 3 · 00:30–00:45
```
STYLE: [STYLE LOCK]. Vertical 9:16, 24fps. Silent physical comedy, no speech. Pancakes are soft and bouncy, they splat and wobble like jelly.
CHARACTERS: [BRUNO], [ZIP], [GULLS].
OPENING FRAME: KF07. Bruno on the bicycle generator, first pancake landing on his plate.
[0-5s] Wide static shot: Bruno pedals, the launcher machine whirs and flips one perfect pancake onto his plate; Bruno's giant hand and Zip's tiny paw high-five; Zip is knocked back by the force and somersaults.
[5-10s] Same wide static shot, faster: pancakes fire across the veranda and splat flat onto the wooden hull, the porthole and the roof; Bruno pedals in panic, legs a blur; Zip reaches for a tiny stop switch, hesitates, then slams the big red button next to it with both paws.
[10-15s] Exterior high shot, the only moving camera of the episode, slowly circling the ship house at midday, the yellow propeller spinning: pancakes shoot off the veranda and out of the giant porthole like frisbees over the lagoon; three seagulls swoop in and catch them mid-air, the chubby one with three stacked in his beak.
CLOSING FRAME: High view of the ship house spraying pancakes over the lagoon, gulls feasting.
```

### PART 4 · 00:45–01:00
```
STYLE: [STYLE LOCK]. Vertical 9:16, 24fps. Silent physical comedy, no speech.
CHARACTERS: [BRUNO], [ZIP], [KRANK], [MINIK].
OPENING FRAME: KF10. Warm coral sunset light, a pancake flying toward Minik.
[0-5s] Slow motion, medium shot: a pancake spins toward the bonsai on the railing shelf; Bruno dives horizontally through the air and raises a frying pan with great tenderness; the pancake bounces off the pan and away; Minik is safe; Bruno lands softly, cradling the pot.
[5-10s] Medium static shot: Zip grabs the power cable and yanks hard; the plug pops out of the chrome toaster that is Krank's home; Krank climbs up, glares at Zip, and marches off down the wooden stairs carrying his toaster; the machine coughs smoke and dies.
[10-15s] Cut to the waterline at dawn, static low wide shot, the same composition as the opening of Part 1: up on the veranda Bruno and Zip sleep together in the yellow hammock among pancakes; a new wooden crate drifts in and bumps against the end of the pier; the turquoise spiral pulses once.
CLOSING FRAME: Identical composition to KF01, with Bruno and Zip asleep in the hammock above.
```

---

## J · Ses ve müzik planı

**Kural:** Kelime yok. Karakter sesleri tutarlı imzalar olarak tekrarlanır, böylece izleyici karakterleri sesle tanır.

| Unsur | Tanım | Nerede |
|---|---|---|
| Bruno'nun ninnisi | Derin, kapalı ağızla 4 notalı mırıltı | Plan 2, 12 |
| Bruno'nun "hmm-MM"u | İki notalı onay homurtusu (aşağı-yukarı) | Plan 6 |
| Zip'in "tık-tık"ı | Pençelerin birbirine vurması, düşünme sesi | Plan 4 |
| Zip'in ıslığı | Üç notalı yükselen "ta-da-DA" | Plan 4 (fikir) |
| Krank | Kuru, kısa "klik-klik" kıskaç sesi | Plan 1, 11 |
| Martılar | Gak: alaycı tek çığlık; Tombul: ağzı dolu boğuk ses; Minnoş: ince cik | Plan 9 |
| Gelgit motifi | Tek, yankılı bir çan notası | Plan 1 ve 12 (döngüyü bağlar) |

**Müzik:** Özgün ada teması: ukulele, marimba ve steel drum, 100–110 BPM. Plan 7–9'da tempo yükselir. Plan 10'da müzik tamamen kesilir, yalnızca bir kalp atışı duyulur. Plan 12'de ilk temanın sakin hâli.

**Efekt listesi:** dalga, ahşap kasa gıcırtısı, cımbız "tık", tavan vuruşu ×3, tebeşir, vida/çekiç, kablo düşüşü, bisiklet zinciri ve dinamo vızıltısı, pankek "flip" ve "şlap", kırmızı tuş "dunk" + motor yükselişi, rüzgâr, fiş "pop", sönen motor ve duman "puf", horlama.

---

## K · CapCut kurgu planı

Proje 1080×1920, 24 fps, toplam süre tam 01:00:00.

1. Dört part'ı V1'e sırayla diz. Her biri tam 15 saniye.
2. **Döngü kontrolü:** Son kare ile ilk kareyi yan yana koy. Kasa ve iskele konumu, ufuk çizgisi ve ışık aynı olmalı. Uyuşmuyorsa KF12'yi KF01 referansıyla yeniden üret. Fade kullanma, kesme sert olmalı.
3. **Plan 3 donması:** Kaş kalktıktan sonra 12–16 karelik (0,5–0,7 sn) bir freeze-frame uygula. Serinin imza "take" anı.
4. **Plan 8 turbo:** Kırmızı tuşa basıldığı karede 2 karelik hafif zoom-in punch (yüzde 105) ve kamera sarsıntısı.
5. **Plan 10 ağır çekim:** Araç yeterince ağır çekim üretmediyse klibi yüzde 50'ye yavaşlat (optical flow açık).
6. Sesleri J bölümüne göre yerleştir. Müzik −18 dB, efektler öne.
7. Altyazı ve yazı yok. Logo veya filigran yok.
8. Export: 1080×1920, 24 fps, MP4, yüksek bit hızı.

---

## L · YouTube paketi

**Başlık**
- **A (önerilen):** The Gorilla Just Wanted ONE Perfect Pancake 🥞 | Bruno & Zip
- **B:** Never Let a Raccoon Automate Breakfast | Bruno & Zip

**Açıklama**
```
Bruno just wanted one perfect pancake. Zip had a better idea.

Bruno & Zip is an original silent animated comedy by MOZHE STUDIO: a gentle giant gorilla who loves order and a tiny raccoon inventor who can't stop "improving" things, sharing a shipwreck house on a tropical island where the tide brings a mysterious new object every morning.

#BrunoAndZip #Shorts #Animation
```

**Hashtag'ler**
```
#BrunoAndZip #MozheStudio #Shorts #AnimatedShort #Animation #3DAnimation #Cartoon #FunnyAnimation #KidsCartoon #FamilyFriendly #SilentComedy #Pancakes #Gorilla #Raccoon #Inventor #ComedyShorts #CartoonForKids #AnimatedSeries
```

**Not:** Çocuklara yönelik içerik olarak işaretlenirse (Made for Kids) yorumlar ve kişiselleştirilmiş reklamlar kapanır. Kanal stratejisi kararı yüklemeden önce verilmeli.

**Thumbnail prompt'u**
```
Vertical 9:16 YouTube Shorts thumbnail, [STYLE LOCK]. Close and large in the lower half: [BRUNO], eyes huge and horrified, mouth open, a pancake splatted flat on his face, banana slices sliding off. Upper right: [ZIP], tiny, grinning guiltily, both paws on a big red button. Pancakes flying through the air between them. Bright turquoise background with sunlight. Clean empty space at the top fifth for a title. [NEGATIVE]
```

---

## M · Kalite kontrol

| Kontrol | Durum | Not |
|---|---|---|
| İlk 3 saniyede kanca var mı? | Evet | Gizemli kasa ve parlayan spiral |
| Diyalog yok, hikâye sessizce okunuyor mu? | Evet | Her plan tek aksiyon, sebep-sonuç aynı kadrede |
| Boy oranı korunuyor mu? | **Test edilmeli** | Kilit, karakter sayfasındaki oranı kullanıyor: Zip'in kulak uçları Bruno'nun göbeğinin altına geliyor. Video modelleri oranı kaydırabilir; sorun çıkarsa iki karakterin bir arada olduğu sayfa referans verilir. |
| Boy oranı: seri kitabı ile sayfa | **Karar bekliyor** | Seri kitabı 210 cm / 48 cm (4,4:1) diyor. Karakter sayfasında oran yaklaşık 2,2:1. Daha büyük zıtlık fiziksel komedide daha güçlü, ama sayfa yeniden üretilmeli. Karar verilene kadar sayfadaki oran geçerli. |
| Zip'in gözlüğü tutarlı mı? | **Test edilmeli** | Gözlük alında durmalı, yalnızca fikir anlarında (Plan 4–5) göze iner. Modeller gözlüğü ya hep gözde tutar ya da kaybeder; sorun olursa her part'ta konumu yazılı olarak tekrar edilir. |
| Bruno korkutucu görünüyor mu? | Test edilmeli | Diş gösteren, gerçekçi goril çıkarsa "friendly, soft, rounded, no teeth visible" eklenir. |
| Her planda en fazla 3 karakter | Evet | Plan 9'da martılar sayılmıyor (tek grup) |
| Döngü çalışıyor mu? | Test edilmeli | KF01 ve KF12'nin aynı kompozisyonu tutması gerekiyor |
| Prompt'lar yazısız mı? | Evet | Tahta çizimleri yalnızca resim, harf yok |
| Rakip yapımlara benzerlik | Kontrol edildi | Prompt'larda hiçbir yapım adı geçmiyor; tasarım kararları Seri Kitabı §10'da |

---

## N · Sonraki paketler

1. **Short #2 · "Krank'ın Kabuğu"** (20 sn, tek mekân, en ucuz üretim)
2. **Short #3 · "Pedal"** (25 sn, ışık-karanlık ritmi)
3. **Short #4 · "Mükemmel Dilim"** (15 sn, martı Minnoş'u tanıtır)

Bu dördü yayınlandıktan sonra hangi karaktere ve hangi gag türüne tepki geldiği ölçülür. 7 dakikalık bölümler bu verilere göre önceliklendirilir.
