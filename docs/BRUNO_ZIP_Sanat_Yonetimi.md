# BRUNO & ZIP · Sanat Yönetimi Paketi

**Kaynaklar:** Bruno & Zip karakter sayfası (ön + yan görünüm), Gemi-Ev ortam konsepti (16:9), Seri Kitabı v1.
**Format:** 9:16, 1080×1920, 24 fps.
**Bu belgenin amacı:** Bütün bölümlerin ortak kullandığı STYLE LOCK, NEGATIVE ve karakter kilitlerini tek bir yerde tutmak. Bölüm üretim paketleri bu kilitlere `[STYLE LOCK]`, `[BRUNO]` gibi etiketlerle atıf yapar. Bir kilit değişirse yalnızca burada güncellenir.

---

## 1 · Üretim sırası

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

Ardından her bölümün KF01–KF15 keyframe'leri sırayla üretilir. Her keyframe'de bir önceki keyframe ve ilgili sayfalar referans olarak verilir.

**Referans görselleri hazırlama:**
- Karakter sayfasındaki **"BRUNO & ZIP" logosunu kırparak çıkar**. Referans görseldeki yazı video modellerine sızıp kareye harf olarak geri dönebilir.
- Karakter sayfasını ikiye böl: yalnızca Bruno, yalnızca Zip. Tek karakterlik referans, karakterlerin birbirine karışma riskini azaltır.

**Genel ChatGPT kuralları:**
- Sheet'i ilk denemede beğenince **aynı sohbette** devam et: "Keep the exact same character design" diyerek varyasyon iste. Yeni sohbet karakteri değiştirir.
- Etiket yazısı isteme. Görsel modeller harfleri bozar. Etiketleri gerekirse Canva'da ekle.
- Prompt'larda **hiçbir mevcut çizgi film adı kullanılmaz** (Grizzy, Masha, Oddbods vb.). Hem telif riski hem de modeli o tasarıma çeker.

---

## 2 · STYLE LOCK ve NEGATIVE

**STYLE LOCK (EN), her görsel ve video prompt'unun başına eklenir:**
```
Premium stylized 3D animated series look, soft rounded sculpted forms with clear readable silhouettes, tactile stylized fur with soft clumped strands and bright rim light, slightly exaggerated cartoon proportions, appealing friendly faces with large expressive eyes. World: a tiny tropical island where the tide washes up old technology. Palette: lagoon turquoise, deep teal, warm beach sand, sunshine yellow, coral orange accents; shadows lean turquoise. One warm motivated sun key light with turquoise sky fill, gentle global illumination. Clean staging for silent physical comedy.
```

**NEGATIVE (her prompt'un sonuna eklenir):**
```
No text, no letters, no numbers, no logos, no watermark, no subtitles, no speech bubbles. No clothing on the animals except the listed accessories. No realistic or scary gorilla, no bared fangs, no horror. No extra characters. No photorealism, no anime style, no 2D flat style.
```

---

## 3 · KARAKTER KİLİTLERİ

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

## 4 · Eksik sayfaların prompt'ları (ChatGPT görsel)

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

## 5 · Seri renk ve ışık kuralları

| Kural | Açıklama |
|---|---|
| Ana palet | Lagün turkuazı, derin teal, sıcak kum, güneş sarısı, mercan turuncusu. Gölgeler turkuaza kayar. |
| Spiral rengi | Spiral parçaların parıltısı **turkuaz** ve yalnızca güç kullanıldığında görünür. Başka hiçbir efekt bu tonda parlamaz; izleyici turkuaz parıltıyı "sihir" olarak okumalı. Prompt'ta: *"a soft turquoise glow from the brass spiral, like light through seawater"*. |
| Bruno'nun dünyası | Sıcak ve düzenli: veranda, hamak, saksılar, asma fenerler. Dengeli ve simetrik kompozisyon. |
| Zip'in dünyası | Turuncu, dağınık, metal: perçinli gövde, aletler, yığınlar. Eğik ve asimetrik kompozisyon. |
| Günün saati = duygu | Şafak: merak. Öğle: enerji, kaos. Gün batımı: doruk, duygusal anlar. Gece: gizem. |
| Kamera | Kilitli kamera varsayılan; bölüm başına en fazla bir hareketli kamera. Fiziksel gag'lerde sebep ve sonuç aynı kadrede. |

---

## 6 · Video prompt notları

- **Ses:** Diyalog yok. Prompt'larda konuşma tarif edilmez. Araç ses üretiyorsa yalnızca ambiyans ve efekt istenir; karakter sesleri (homurtu, mırıltı, cıvıltı) CapCut'ta eklenir. Model karakterleri konuşturursa prompt'a *"no talking, mouths closed except for humming"* eklenir.
- **Gözlük:** Zip'in gözlüğü alnında durur, yalnızca fikir anlarında iner. Modeller gözlüğü ya hep gözde tutuyor ya da kaybediyor; her part prompt'unda konumu yazılmalı.
- **Boy oranı:** Bruno ve Zip'in bir arada olduğu her planda karakter sayfası referans verilir. Model Zip'i büyütürse prompt'a *"Zip is small, the tips of his ears reach only the bottom of Bruno's belly"* tekrar eklenir.
- **Referanslar:** Karakter sayfasındaki logo kırpılır. Yazılı referans görsel kullanılmaz.
- **Krank ve martılar:** Küçük karakterler arka planda kaybolur. Sahneye önemleri varsa ön plana yazılır.
