# AZTEC 404 · S01E02 EVERY SCROLL · Sanat Yönetimi Paketi

**Kaynaklar:** S01E02 Üretim Paketi (v3), Seri Kuralları (SUN LOCK), EP03 Sanat Yönetimi Paketi (Style Lock ve karakter kilitleri), Sun God, Xolo ve Teko karakter sayfaları, Buzzy test turu 1 (3 klip) ve sizin kare notlarınız.
**Format:** 9:16, 1080×1920, 24 fps, on twos.
**Üretim aracı:** Buzzy (6 sn klipler ya da Wan ile 45 sn'ye kadar).

**Bu belgenin amacı:** Bölümün asıl karakteri olan camı ve tek kil olmayan nesne olan başparmağı tasarlamak, tek mekânı (piramit tepesi) kilitlemek, 9:16 kompozisyon yasalarını ve sahneler arası devamlılığı tanımlamak, 15 keyframe'i araca doğrudan yapıştırılabilecek hâle getirmek.

---

## 1 · Üretim sırası

Keyframe ve video üretiminden önce dört şeyin kilitlenmesi gerekiyor. Bunlar kilitlenmeden üretilen her kare onları yeniden yorumlar; test turu 1'deki hataların çoğu buradan çıktı.

1. **Piramit tepesi ortamı** (bölüm tamamen burada geçiyor). Bir ortam plakası üretilip her klipte referans verilir. → 5. bölüm
2. **Cam föyü:** Camın dört hâli tek sayfada. → 3. bölüm
3. **Başparmak föyü:** Gerçek başparmak ve kile dönüşmüş başparmak. → 4. bölüm
4. **Yumurta güneş referansı:** B01'den bir kare. Gelmezse Seri Kuralları'ndaki yedek tanımla bir plaka üretilir ve her dış mekân klibinde referans verilir.

Ardından keyframe'ler KF01'den KF15'e sırayla üretilir (9. bölüm). Her karede bir önceki kare, ortam plakası ve ilgili karakter sayfaları referans olarak verilir. Videolar keyframe'lerden image-to-video ile ya da Üretim Paketi J bölümündeki prompt'larla üretilir.

---

## 2 · Stil

**STYLE LOCK ve NEGATIVE:** EP03 Sanat Yönetimi Paketi'yle aynı (bölüm 2). Buzzy test turu 1'de kil dokusu, kaba dokuma tekstil ve aşınmış altın doğru çıktı; stilde değişiklik gerekmiyor.

**Bu bölüme özgü ek:** İki ışık, iki dünya.

| Dünya | Işık | Malzeme |
|---|---|---|
| İçerisi (karakterler) | Tek, sıcak, motive edilmiş ana ışık; kil ve taşta yumuşak düşüş | Mat kil, taş, dokuma |
| Dışarısı (izleyici) | Soğuk mavi-beyaz ekran ışığı, alttan ve önden | Gerçek deri (yalnızca başparmak) |
| Cam | Kendi ışığı yok; yalnızca dokunulduğu yerde ışığı kırar | Buğu, leke, kömür, çatlak |

İki ışık Sahne 6'ya kadar hiç karşılaşmaz. Sahne 6'da ilk kez yan yana gelir, Sahne 11'de cam kırılınca fiziksel olarak karışır. Bu yüzden Sahne 1–5'te hiçbir karede soğuk mavi ışık olmamalı.

**Bu bölümde jenerik yapay zekâ riski taşıyan üç şey:**
- **Buğu.** Model "fog" kelimesini sahneye yayılan dijital sis olarak yorumlayabilir. Buğu her zaman *camın düz yüzeyine yapışık* yazılır.
- **Kırık cam.** Model parlak, mavi, sinematik cam patlaması üretmeye eğilimli. Bizim camımız el yapımı bir minyatür seti gibi: çatlaklar beyaz ve kalın, kırıklar kalın kenarlı reçine parçaları.
- **Ekran ışığı.** "Phone screen glow" neon maviye kayabilir. Ton soluk, gri-mavi bir beyaz olmalı; doygun mavi değil.

---

## 3 · Cam (THE GLASS) · Bölümün asıl karakteri

**Tasarım fikri:** Cam görünmez. Yalnızca bir şey ona dokunduğunda var olur. Her dokunuş bir iz bırakır ve izler silinmez (Sahne 9'daki siyah hariç). Bölüm ilerledikçe cam kirlenir, yorulur ve sonunda kırılır. Camın durumu, izleyiciyle karakterler arasındaki ilişkinin durumunu gösterir.

**Konum yasası:** Cam her zaman **kameranın hemen önünde, karakterlerle kamera arasında** durur. Prompt'larda asla "behind them" ya da "on the wall" yazılmaz; her zaman *"on the invisible glass pane between them and the camera"* yazılır. (KF08 hatası buradan çıktı.)

**Dört hâl:**

| Hâl | Sahne | Tasarım |
|---|---|---|
| Buğu | 1–2 | Yuvarlak, kenarları yumuşak nefes lekeleri; poncho ile silinmiş geniş bir yay, kenarlarında nem damlacıkları ve kumaş dokusunun izi. Sahne 2'de Teko düşünce camda buğulu bir yüz izi kalır. |
| Dokunma | 3, 6 | Tıklatma: ışığı yakalayan üç eş merkezli halka, 1 saniyede sönüyor. Kömür: kalın, düzensiz, el çizimi bir halka; içeriden çizildiği için izleyici tarafından ayna simetrisinde. |
| Ayna | 9 | Tam siyah (#000000). Görüntü yok, iz yok. |
| Kırık | 10–15 | Teko'nun avuçlarından kırağı gibi yayılan kalın beyaz çatlaklar; sonra ortada pürüzlü bir delik. Delik kalıcı (S01E03'te de görünüyor). |

**İzlerin devamlılığı:** Bkz. 7. bölüm.

**Cam föyü prompt'u (EN):**
```
Stylized 3D clay-puppet stop-motion materials, design reference sheet on a neutral warm grey background, vertical panels. An invisible pane of glass is shown in four states, each panel lit by one warm key light, with a soft dark clay backdrop behind the glass so the marks read clearly. Panel 1, FOG: round soft-edged breath fog patches clinging to the flat glass, one wide arc wiped clear by a woven cloth, the streak edges beaded with condensation and printed with cloth texture. Panel 2, TOUCH: three concentric ripple rings spreading from a knuckle tap, catching the light; a thick, uneven hand-drawn charcoal circle, mirrored, smudged at one edge. Panel 3, MIRROR: pure black. Panel 4, BROKEN: thick white handmade cracks radiating like frost from two small palm prints, and a jagged hole in the center with thick resin-like shard edges, a few shards suspended in the air. No text, no labels, no numbers, no neon, no blue cinematic glass explosion, no lens flare, no digital fog.
```

---

## 4 · Başparmak (THE THUMB)

**Tasarım fikri:** Serideki tek kil olmayan nesne. Her şey yuvarlak, sıcak ve el yapımıyken başparmak gerçek, soğuk ve kusursuz biçimde fotoğrafik. Bu karşıtlık, izleyicinin "bu benim parmağım" hissini kuruyor.

**Kilitler:**
- Her zaman **alt kenardan** girer; yalnızca başparmak ve elin üst kısmı görünür, kol yok.
- Nötr bir ten; yüzük, oje, dövme ya da belirgin bir kimlik işareti yok (her izleyici kendini görebilmeli).
- Kısa, temiz tırnak; parmak izi çizgileri camda düzleşiyor.
- Işık: soluk gri-mavi bir beyaz, alttan.
- Ölçek: Teko'nun bütün gövdesinden büyük.

**Sahne 12 dönüşümü:** Temas noktasından başlayarak keskin ve düzensiz bir sınır başparmaktan aşağı yürür. Sınırın bir yanı gerçek deri, öbür yanı mat kil; parmak izi oyma oluklara dönüşür, kil kısma kızıl bir basamaklı desen yayılır. Sınır yumuşak bir geçiş değil, **kil bir kabuğun deriyi kaplaması** gibi görünmeli.

**Başparmak föyü prompt'u (EN):**
```
Design reference sheet on a neutral warm grey background, two vertical panels side by side. Left panel: a giant photorealistic human thumb and the top of the hand, no arm, entering from the bottom of the panel, neutral skin tone, short clean nail, no rings, no nail polish, no tattoos, fingerprint ridges flattened against a pane of glass, lit from below by a pale grey-blue phone-screen light. Right panel: the same thumb halfway transformed: a sharp, irregular boundary across the thumb, real skin below, matte sculpted clay above like a clay shell covering the skin, the fingerprint turned into carved grooves, a crimson Aztec step-fret pattern spreading over the clay part, lit by one warm key light. No text, no labels, no neon, no glossy plastic.
```

---

## 5 · Ortam: piramit tepesi

**Tek mekân.** Bütün bölüm piramidin tepesindeki düz taş platformda geçiyor. Kamera platformun bir kenarında, cam kameranın hemen önünde.

**Kilitler:**
- Platform düz, büyük taş bloklardan; kenarında basamaklı, oymalı bir taş korkuluk.
- **Piramidin tepesinde hiçbir süs yok.** Test turu 1'de piramidin tepesindeki altın, dikenli bir süs ikinci güneş gibi okundu.
- Arka planda alçak yeşil tepeler ve açık mavi gökyüzü; uzakta, flu, ikinci bir basamaklı piramit olabilir.
- Gökyüzü göründüğünde yumurta güneş **her zaman sağ üstte**. Kamera yalnızca dikey hareket ettiği için güneşin yatay konumu bölüm boyunca değişmez.
- Sun God kadrajdaysa yumurta güneş onun başlığından **ayrı** durmalı (başlık zaten büyük, altın bir güneş diski). Sun God kadrajın soluna, güneş sağ üste yerleştirilir.
- Sunak, masa, tabak, yemek yok. Test turu 1'de model yumurta güneşi sunağa yemek olarak koydu.

**Ortam plakası prompt'u (EN):**
```
Stylized 3D clay-puppet stop-motion set, vertical 9:16 portrait frame, empty environment plate, no characters. The flat top platform of a stepped Aztec pyramid, made of large hand-carved porous stone blocks, a low carved step-fret stone parapet along its edge, no ornaments, no altar, no table, no objects on the platform. Behind it, soft and out of focus: low green hills, a small distant stepped pyramid, clear pale blue sky with a few soft clouds. High in the upper right of the sky, far away, the only sun: a giant clay fried egg, cream-white wobbly rim with sculpted ripples, plump glossy antique-gold yolk, slightly off-round and handmade, no face, no rays, no glow. One warm motivated key light from the upper right, soft falloff into deep shadows. No second sun, no sunburst, no golden disc on the pyramid, no fried egg on any surface, no text, no neon, no lens flare, no orange-and-teal grading.
```

---

## 6 · 9:16 kompozisyon yasaları

**Dikey dünya:** Sağ ve sol yok. Yan kenarlar görünmez cam duvarlar. Kimse kadraja sağdan ya da soldan girmez ya da çıkmaz; giriş ve çıkış yalnızca alt ve üst kenardan. Kamera yalnızca dikey hareket eder (tilt, vinç). Sahne 7'deki eğilme kameranın değil, dünyanın hareketi.

**Güvenli alan (tahmin; telefonda önizlenmeli):** Üstten %12, alttan %25, sağdan %15 boşluk. Yüzler ve konuşan ağızlar bu alanın içinde, kadrajın üst yarısında. Bilinçli istisna: Sahne 13'te Teko başlık alanının arkasına düşüyor.

**Plan boyları:**

| Plan | 9:16'da tanım | Sahneler |
|---|---|---|
| ECU | Yüz kadrajın genişliğini dolduruyor; gözler üstten üçte birde | 1, 15 |
| Yakın | Göğüsten yukarı; yüz üst yarıda | 3, 6, 10 |
| Orta | Belden yukarı; iki karakter üst üste ya da omuz omuza | 2, 4, 8, 9, 14 |
| Geniş-orta | Tam boy; platformun bir kısmı görünüyor | 5, 7 |
| Geniş | Dünya kadrajda küçük; dikey hareket | 13 |
| Makro / zorlanmış perspektif | Başparmak ya da el lense doğru | 11, 12 |

**Xolo'nun yeri:** Xolo, Teko'yla aynı kadrajdaysa kadrajın **sağ üst üçte birinde** süzülür. Sağdaki Shorts butonları alt yarıda olduğu için Xolo onların altında kalmaz; Teko'nun cama dokunduğu orta alana da girmez.

**Xolo'nun ifadesi (kilit):** Ağır üst göz kapakları sarı gözlerinin yarısını örtüyor, ağız düz, kaşlar gevşek. **Bu bölümde Xolo hiçbir anda şaşırmıyor.** Galaksi gözü her karede görünür biçimde dönüyor: sarmal kollar dönüşle kıvrılmış, yıldızlar kayıyor. Video modeli galaksiyi döndürmezse CapCut'ta göze küçük, yavaş dönen bir maske eklenir.

---

## 7 · Devamlılık tablosu

Camdaki izler ve sahnedeki kalıcı değişiklikler sahne sahne:

| Sahne | Camda görünen | Sahnede kalıcı |
|---|---|---|
| 1 | Buğu, poncho ile silinmiş yay | — |
| 2 | Buğu kalıntısı; Teko düşünce buğulu yüz izi | — |
| 3 | Yüz izi soluk; tıklatma halkaları (geçici) | — |
| 4–5 | Soluk yüz izi | Sahne 5'ten itibaren Sun God'un sandaletlerinde kakao lekesi |
| 6 | Kömür halka, ortada; başparmak izi | Kakao lekesi |
| 7 | Kömür halka (dünya kayıyor, cam kaymıyor: halka yerinde kalır) | Kakao lekesi; dağılmış taşlar ve tüyler |
| 8 | Kömür halka, birkaç leke | Kakao lekesi; taşlar ve tüyler yerde |
| 9 | Tam siyah | — |
| 10 | Kömür halka soluk; çatlaklar Teko'nun avuçlarından yayılıyor | Kakao lekesi |
| 11–12 | Ortada delik; kenarlarda çatlaklar | Kil tozu havada |
| 13 | Delik; cam parçaları uçuşuyor | — |
| 14–15 | Delik ve çatlaklar; kömür halkanın kalıntısı | Platformda toz ve cam parçaları; Sun God'un ayaklarında kakao |

**Döngü kararı:** Sahne 1'de cam sağlam, Sahne 15'te delikli. Döngü bir zaman döngüsü gibi okunuyor: video başa sardığında her şey yeniden başlıyor. Sahne 15'in son 4 karesindeki küçük el, döngüyü bozan tek ipucu. Bu bilinçli bir karar; Sahne 1'e delik eklenmez. S01E03'te ise delik kalıcı (Teko'nun geri dönüşü).

**Kalıcı karakter ayrıntıları:**
- Teko'nun tüyü Sahne 1'de cama bükülüyor; Sahne 2'den itibaren yine dik.
- Küçük kil el (Sahne 15) turkuaz bilezikli; S01E03'ün açılışında aynı el.

---

## 8 · Color script

| Blok | Sahneler | Renk ve ışık | Anlam |
|---|---|---|---|
| Cam | 1–5 | Sıcak sabah ışığı, açık mavi gökyüzü; buğu hafif soğuk gri. Soğuk mavi ışık yok | Karakterler camı keşfediyor |
| Oyun | 6–8 | Seri paletinin en doygun hâli; başparmağın soluk gri-mavi ışığı ilk kez sıcak sahnenin yanında | İki dünya temas ediyor |
| Ayna | 9 | Önce ışık kenarlardan merkeze doğru çekiliyor, sonra tam siyah | İzleyicinin kendi yansıması |
| Çatlak | 10 | Geri gelen ışık sert ve beyaz, doygunluk düşük; çatlaklar ışığı kırıyor | Gerilim |
| Kırılma | 11–13 | Delikten giren soğuk ışık şeridi sıcak sahneyi ikiye bölüyor; dışarı süzülen sıcak toz | İki dünya karışıyor |
| Sonrası | 14–15 | Soluk, tozlu, sessiz; yumurta güneş puslu; delikten tek bir soğuk ışık şeridi | Bir şey eksik |

**Renk kuralları:**
- Sıcak ve soğuk ışık hiçbir zaman turuncu-camgöbeği (orange-teal) karşıtlığına dönmez. Soğuk ışık doygun değil, soluk.
- Sahne 9'daki siyah gerçekten siyah (#000000). Xolo'nun galaksi gözü bile görünmez.
- Sahne 14–15'te doygunluk Sahne 1–5'e göre belirgin biçimde düşük. Bölümün başı ile sonu arasındaki fark, Teko'nun yokluğunu renkle anlatıyor.

---

## 9 · Keyframe prompt'ları (yer tutucusuz, kopyala-yapıştır)

Her prompt kendi başına eksiksiz: stil, karedeki karakterlerin kilitleri, kare, negatif. Görsel araçta oran 9:16 seçilir. Kompozisyon ilkesi her başlıkta yazılı.

**KF01 · Açılış ve döngü noktası · Camın içinden bakan yüz**
Kompozisyon: yüz camı dolduruyor, gözler üstten üçte birde; cam teması kareyi taşıyor.
```
Stylized 3D clay-puppet stop-motion animation frame, vertical 9:16 portrait. Matte sculpted clay skin with subtle fingerprints and pores, hand-carved porous stone, coarse woven textiles with embroidered Aztec step-fret patterns, worn hammered antique gold, chipped turquoise mosaic. Grotesque-cute character design. Lit like a miniature stop-motion set: one motivated warm key light, soft falloff into deep shadows.
TEKO: skinny teenage temple apprentice with an oversized head, huge bulging bloodshot eyes with dark bags, buck teeth, messy black hair, thin chin tattoo lines, turquoise geometric paint on the forehead and both cheeks, large ears; headband with a square gold skull plaque and a tall fan of turquoise feathers; dangling gold skull earrings; crimson poncho with cream step-fret pattern, black obsidian tongue-out pendant, leather satchel stuffed with scrolls, turquoise-strapped sandals.
THE GLASS: an invisible glass pane directly in front of the camera, between the characters and the camera; visible only where touched.
Vertical 9:16, extreme close-up, eye level. TEKO's face pressed flat against the glass from inside, nose and one cheek squashed, one turquoise headdress feather bent flat against the glass, its tip squashed sideways. Round patches of breath fog cling to the glass; he has just wiped one wide arc clear with a corner of his crimson poncho, the streak's edges still beaded with condensation and printed with the woven texture of the cloth, and his huge bulging bloodshot eyes stare straight into the lens. The Aztec pyramid top soft behind him in bright daylight, the clay fried-egg sun in the sky above. His face sits in the upper-middle of the frame; his mouth stays above the lower quarter of the frame. The Aztec pyramid top has no ornaments.
High in the upper right of the sky, far away, the only sun: a giant clay fried egg, cream-white wobbly rim with sculpted ripples, plump glossy antique-gold yolk, slightly off-round and handmade, no face, no rays, no glow.
No second sun, no sunburst, no golden disc on the pyramid, no fried egg on any surface. No text, no letters, no subtitles, no logos, no watermark, no letterbox bars. No glossy plastic skin, no neon tubes, no lens flare, no orange-and-teal grading, no digital fog, no motion blur.
```

**KF02 · Kayıtsız tanık**
Kompozisyon: dikey ikilik; Xolo merkezde sabit, Teko alttan kadraj dışına akıyor.
```
Stylized 3D clay-puppet stop-motion animation frame, vertical 9:16 portrait. Matte sculpted clay skin with subtle fingerprints and pores, hand-carved porous stone, coarse woven textiles with embroidered Aztec step-fret patterns, worn hammered antique gold, chipped turquoise mosaic. Grotesque-cute character design. Lit like a miniature stop-motion set: one motivated warm key light, soft falloff into deep shadows.
TEKO: skinny teenage temple apprentice with an oversized head, huge bulging bloodshot eyes with dark bags, buck teeth, messy black hair, thin chin tattoo lines, turquoise geometric paint on the forehead and both cheeks, large ears; headband with a square gold skull plaque and a tall fan of turquoise feathers; dangling gold skull earrings; crimson poncho with cream step-fret pattern, black obsidian tongue-out pendant, leather satchel stuffed with scrolls, turquoise-strapped sandals.
XOLO: small chubby pink female axolotl deity with skin speckled in tiny orange and magenta dots, floating cross-legged, three magenta feathery gills on each side of the head, two half-lidded bored yellow eyes plus a vertical third eye on the forehead holding a slowly spinning purple-pink galaxy; stepped turquoise-and-gold crown with a purple gem; round turquoise-and-gold ear discs; crimson-and-purple poncho with a gold sun-face medallion; long curled tail.
THE GLASS: an invisible glass pane directly in front of the camera, between the characters and the camera; visible only where touched.
Vertical 9:16, medium shot. XOLO floats in the center of the frame, looking into the camera, deeply bored and unimpressed: heavy upper eyelids covering half of her yellow eyes, flat straight mouth, relaxed brows, not surprised; the galaxy in his third eye in visible swirling motion, spiral arms curved by rotation. Below him, TEKO is falling out of the bottom of the frame, arms up, a fogged face-print left on the glass where he was. The world is caught mid-jolt, slightly smeared upward. The clay fried-egg sun high in the upper right of the sky, the only sun.
High in the upper right of the sky, far away, the only sun: a giant clay fried egg, cream-white wobbly rim with sculpted ripples, plump glossy antique-gold yolk, slightly off-round and handmade, no face, no rays, no glow.
No surprised expression on Xolo, no wide-open eyes, no static galaxy. No second sun, no sunburst, no golden disc on the pyramid, no fried egg on any surface. No text, no letters, no subtitles, no logos, no watermark, no letterbox bars. No glossy plastic skin, no neon tubes, no lens flare, no orange-and-teal grading, no digital fog, no motion blur.
```

**KF03 · Knock knock · Camdaki titreşim**
Kompozisyon: ön planda yumruk ve halkalar, arka planda flu Xolo; iki katman derinlik.
```
Stylized 3D clay-puppet stop-motion animation frame, vertical 9:16 portrait. Matte sculpted clay skin with subtle fingerprints and pores, hand-carved porous stone, coarse woven textiles with embroidered Aztec step-fret patterns, worn hammered antique gold, chipped turquoise mosaic. Grotesque-cute character design. Lit like a miniature stop-motion set: one motivated warm key light, soft falloff into deep shadows.
TEKO: skinny teenage temple apprentice with an oversized head, huge bulging bloodshot eyes with dark bags, buck teeth, messy black hair, thin chin tattoo lines, turquoise geometric paint on the forehead and both cheeks, large ears; headband with a square gold skull plaque and a tall fan of turquoise feathers; dangling gold skull earrings; crimson poncho with cream step-fret pattern, black obsidian tongue-out pendant, leather satchel stuffed with scrolls, turquoise-strapped sandals.
XOLO: small chubby pink female axolotl deity with skin speckled in tiny orange and magenta dots, floating cross-legged, three magenta feathery gills on each side of the head, two half-lidded bored yellow eyes plus a vertical third eye on the forehead holding a slowly spinning purple-pink galaxy; stepped turquoise-and-gold crown with a purple gem; round turquoise-and-gold ear discs; crimson-and-purple poncho with a gold sun-face medallion; long curled tail.
THE GLASS: an invisible glass pane directly in front of the camera, between the characters and the camera; visible only where touched.
Vertical 9:16, close-up. TEKO's knuckles rap on the glass from inside; three circular ripple rings spread across the invisible glass, catching the light. His face behind his fist, eyebrows up, waiting for an answer. XOLO clearly present but out of focus, a soft pink shape with magenta gills floating just behind Teko's shoulder in the upper right third of the frame, shallow depth of field. Sun out of frame.
Xolo never leaves the frame. No sun anywhere in the image. No text, no letters, no subtitles, no logos, no watermark, no letterbox bars. No glossy plastic skin, no neon tubes, no lens flare, no orange-and-teal grading, no digital fog, no motion blur.
```

**KF04 · Donma · Planlı duraklama**
Kompozisyon: donmuş tablo; her öğe bir hareketin ortasında asılı.
```
Stylized 3D clay-puppet stop-motion animation frame, vertical 9:16 portrait. Matte sculpted clay skin with subtle fingerprints and pores, hand-carved porous stone, coarse woven textiles with embroidered Aztec step-fret patterns, worn hammered antique gold, chipped turquoise mosaic. Grotesque-cute character design. Lit like a miniature stop-motion set: one motivated warm key light, soft falloff into deep shadows.
TEKO: skinny teenage temple apprentice with an oversized head, huge bulging bloodshot eyes with dark bags, buck teeth, messy black hair, thin chin tattoo lines, turquoise geometric paint on the forehead and both cheeks, large ears; headband with a square gold skull plaque and a tall fan of turquoise feathers; dangling gold skull earrings; crimson poncho with cream step-fret pattern, black obsidian tongue-out pendant, leather satchel stuffed with scrolls, turquoise-strapped sandals.
XOLO: small chubby pink female axolotl deity with skin speckled in tiny orange and magenta dots, floating cross-legged, three magenta feathery gills on each side of the head, two half-lidded bored yellow eyes plus a vertical third eye on the forehead holding a slowly spinning purple-pink galaxy; stepped turquoise-and-gold crown with a purple gem; round turquoise-and-gold ear discs; crimson-and-purple poncho with a gold sun-face medallion; long curled tail.
SUN GOD: short, very rotund weary deity, bare round belly painted with crimson spirals, heavy drooping eyelids with dark bags, two red vertical paint stripes on each cheek, gap-toothed tired frown; enormous circular sun-disc headdress of turquoise-and-gold mosaic with a carved tongue-out sun mask at the crown and a fan of red, orange and purple feathers; gold-and-turquoise ear spools, gold sun-face pendant on a beaded collar; maroon-crimson cape and loincloth with gold step-fret borders; the carved sun-face ornaments on his costume (back of the headdress, chest pendant) are jewelry, not the sun in the sky; holds a painted ceramic cacao cup.
Vertical 9:16, medium shot. TEKO holds one finger up toward the camera, eyes wide, mid-request. Behind him everything is frozen: a bird stopped mid-flap, a feather suspended in the air, XOLO caught mid-blink with one eye half shut. In the background SUN GOD pours cacao from a painted jug toward his cup, the brown stream frozen mid-air. The clay fried-egg sun high in the upper right of the sky. A perfectly still, slightly absurd tableau.
High in the upper right of the sky, far away, the only sun: a giant clay fried egg, cream-white wobbly rim with sculpted ripples, plump glossy antique-gold yolk, slightly off-round and handmade, no face, no rays, no glow.
No second sun, no sunburst, no golden disc on the pyramid, no fried egg on any surface. No text, no letters, no subtitles, no logos, no watermark, no letterbox bars. No glossy plastic skin, no neon tubes, no lens flare, no orange-and-teal grading, no digital fog, no motion blur.
```

**KF05 · Sun God girer · Gecikmeli kakao**
Kompozisyon: ön plan Teko (sevinç), arka plan Sun God (öfke); tepki karşıtlığı.
```
Stylized 3D clay-puppet stop-motion animation frame, vertical 9:16 portrait. Matte sculpted clay skin with subtle fingerprints and pores, hand-carved porous stone, coarse woven textiles with embroidered Aztec step-fret patterns, worn hammered antique gold, chipped turquoise mosaic. Grotesque-cute character design. Lit like a miniature stop-motion set: one motivated warm key light, soft falloff into deep shadows.
TEKO: skinny teenage temple apprentice with an oversized head, huge bulging bloodshot eyes with dark bags, buck teeth, messy black hair, thin chin tattoo lines, turquoise geometric paint on the forehead and both cheeks, large ears; headband with a square gold skull plaque and a tall fan of turquoise feathers; dangling gold skull earrings; crimson poncho with cream step-fret pattern, black obsidian tongue-out pendant, leather satchel stuffed with scrolls, turquoise-strapped sandals.
SUN GOD: short, very rotund weary deity, bare round belly painted with crimson spirals, heavy drooping eyelids with dark bags, two red vertical paint stripes on each cheek, gap-toothed tired frown; enormous circular sun-disc headdress of turquoise-and-gold mosaic with a carved tongue-out sun mask at the crown and a fan of red, orange and purple feathers; gold-and-turquoise ear spools, gold sun-face pendant on a beaded collar; maroon-crimson cape and loincloth with gold step-fret borders; the carved sun-face ornaments on his costume (back of the headdress, chest pendant) are jewelry, not the sun in the sky; holds a painted ceramic cacao cup.
Vertical 9:16, medium-wide. SUN GOD at the edge of the pyramid top, a painted jug in one hand and his empty cacao cup in the other; the stream of cacao has missed the cup and just splashed down onto his sandals, brown droplets mid-air. He glares straight at the camera, unimpressed. TEKO in the foreground, pointing at the lens, delighted. The clay fried-egg sun high in the upper right of the sky.
High in the upper right of the sky, far away, the only sun: a giant clay fried egg, cream-white wobbly rim with sculpted ripples, plump glossy antique-gold yolk, slightly off-round and handmade, no face, no rays, no glow.
No second sun, no sunburst, no golden disc on the pyramid, no fried egg on any surface. No text, no letters, no subtitles, no logos, no watermark, no letterbox bars. No glossy plastic skin, no neon tubes, no lens flare, no orange-and-teal grading, no digital fog, no motion blur.
```

**KF06 · Temas · Camın iki yüzü**
Kompozisyon: tam merkez, simetrik temas; camın iki yanında iki ışık.
```
Stylized 3D clay-puppet stop-motion animation frame, vertical 9:16 portrait. Matte sculpted clay skin with subtle fingerprints and pores, hand-carved porous stone, coarse woven textiles with embroidered Aztec step-fret patterns, worn hammered antique gold, chipped turquoise mosaic. Grotesque-cute character design. Lit like a miniature stop-motion set: one motivated warm key light, soft falloff into deep shadows.
TEKO: skinny teenage temple apprentice with an oversized head, huge bulging bloodshot eyes with dark bags, buck teeth, messy black hair, thin chin tattoo lines, turquoise geometric paint on the forehead and both cheeks, large ears; headband with a square gold skull plaque and a tall fan of turquoise feathers; dangling gold skull earrings; crimson poncho with cream step-fret pattern, black obsidian tongue-out pendant, leather satchel stuffed with scrolls, turquoise-strapped sandals.
THE THUMB: a giant photorealistic human thumb and the top of the hand, no arm, entering from the bottom edge, neutral skin tone, short clean nail, no rings, no polish, no tattoos, fingerprint ridges, lit by a pale grey-blue phone-screen light; the only non-clay object in the image.
THE GLASS: an invisible glass pane directly in front of the camera, between the characters and the camera; visible only where touched.
Vertical 9:16, close-up, eye level, center of the frame. A charcoal circle drawn on the inside of the glass, slightly mirrored and smudged. From outside, a giant photorealistic human thumb presses into the circle, fingerprint ridges flattened against the glass, cold blue light. From inside, TEKO presses his small clay palm against the same spot, his face tiny and amazed beside it. Warm daylight on one side of the glass (sun out of frame), cold light on the other.
No sun anywhere in the image. No text, no letters, no subtitles, no logos, no watermark, no letterbox bars. No glossy plastic skin, no neon tubes, no lens flare, no orange-and-teal grading, no digital fog, no motion blur.
```

**KF07 · Eğilme · Kutudaki misketler**
Kompozisyon: ağırlık sol alt köşede, boşluk sağ üstte; Xolo boşlukta sakin.
```
Stylized 3D clay-puppet stop-motion animation frame, vertical 9:16 portrait. Matte sculpted clay skin with subtle fingerprints and pores, hand-carved porous stone, coarse woven textiles with embroidered Aztec step-fret patterns, worn hammered antique gold, chipped turquoise mosaic. Grotesque-cute character design. Lit like a miniature stop-motion set: one motivated warm key light, soft falloff into deep shadows.
TEKO: skinny teenage temple apprentice with an oversized head, huge bulging bloodshot eyes with dark bags, buck teeth, messy black hair, thin chin tattoo lines, turquoise geometric paint on the forehead and both cheeks, large ears; headband with a square gold skull plaque and a tall fan of turquoise feathers; dangling gold skull earrings; crimson poncho with cream step-fret pattern, black obsidian tongue-out pendant, leather satchel stuffed with scrolls, turquoise-strapped sandals.
XOLO: small chubby pink female axolotl deity with skin speckled in tiny orange and magenta dots, floating cross-legged, three magenta feathery gills on each side of the head, two half-lidded bored yellow eyes plus a vertical third eye on the forehead holding a slowly spinning purple-pink galaxy; stepped turquoise-and-gold crown with a purple gem; round turquoise-and-gold ear discs; crimson-and-purple poncho with a gold sun-face medallion; long curled tail.
SUN GOD: short, very rotund weary deity, bare round belly painted with crimson spirals, heavy drooping eyelids with dark bags, two red vertical paint stripes on each cheek, gap-toothed tired frown; enormous circular sun-disc headdress of turquoise-and-gold mosaic with a carved tongue-out sun mask at the crown and a fan of red, orange and purple feathers; gold-and-turquoise ear spools, gold sun-face pendant on a beaded collar; maroon-crimson cape and loincloth with gold step-fret borders; the carved sun-face ornaments on his costume (back of the headdress, chest pendant) are jewelry, not the sun in the sky; holds a painted ceramic cacao cup.
Vertical 9:16, the whole world tilted about 15 degrees. Everything has slid into the bottom-left corner and piled against the invisible left wall: TEKO squashed under the SUN GOD's belly, loose stones, feathers and a cacao cup heaped together. XOLO floats calmly in the empty upper part of the frame, untouched, gills drifting. The clay fried-egg sun high in the upper right of the sky, the only sun.
High in the upper right of the sky, far away, the only sun: a giant clay fried egg, cream-white wobbly rim with sculpted ripples, plump glossy antique-gold yolk, slightly off-round and handmade, no face, no rays, no glow.
No second sun, no sunburst, no golden disc on the pyramid, no fried egg on any surface. No text, no letters, no subtitles, no logos, no watermark, no letterbox bars. No glossy plastic skin, no neon tubes, no lens flare, no orange-and-teal grading, no digital fog, no motion blur.
```

**KF08 · Kuşku · Yeni tanrı**
Kompozisyon: Sun God solda, Xolo sağda; cam izleri ön planda flu.
```
Stylized 3D clay-puppet stop-motion animation frame, vertical 9:16 portrait. Matte sculpted clay skin with subtle fingerprints and pores, hand-carved porous stone, coarse woven textiles with embroidered Aztec step-fret patterns, worn hammered antique gold, chipped turquoise mosaic. Grotesque-cute character design. Lit like a miniature stop-motion set: one motivated warm key light, soft falloff into deep shadows.
XOLO: small chubby pink female axolotl deity with skin speckled in tiny orange and magenta dots, floating cross-legged, three magenta feathery gills on each side of the head, two half-lidded bored yellow eyes plus a vertical third eye on the forehead holding a slowly spinning purple-pink galaxy; stepped turquoise-and-gold crown with a purple gem; round turquoise-and-gold ear discs; crimson-and-purple poncho with a gold sun-face medallion; long curled tail.
SUN GOD: short, very rotund weary deity, bare round belly painted with crimson spirals, heavy drooping eyelids with dark bags, two red vertical paint stripes on each cheek, gap-toothed tired frown; enormous circular sun-disc headdress of turquoise-and-gold mosaic with a carved tongue-out sun mask at the crown and a fan of red, orange and purple feathers; gold-and-turquoise ear spools, gold sun-face pendant on a beaded collar; maroon-crimson cape and loincloth with gold step-fret borders; the carved sun-face ornaments on his costume (back of the headdress, chest pendant) are jewelry, not the sun in the sky; holds a painted ceramic cacao cup.
THE GLASS: an invisible glass pane directly in front of the camera, between the characters and the camera; visible only where touched.
Vertical 9:16, medium shot. SUN GOD stands left of center, rubbing his lower back with one hand, squinting suspiciously at the camera, head tilted. XOLO floats on the right, arms crossed, flat expression. In the foreground, on the invisible glass pane between them and the camera, a faint mirrored charcoal circle and a few smudges remain from earlier, slightly out of focus and not covering their faces. The clay fried-egg sun high in the upper right of the sky above Xolo, clearly separate from the Sun God's headdress, the only sun.
High in the upper right of the sky, far away, the only sun: a giant clay fried egg, cream-white wobbly rim with sculpted ripples, plump glossy antique-gold yolk, slightly off-round and handmade, no face, no rays, no glow.
No charcoal marks on the pyramid or background. No second sun, no sunburst, no golden disc on the pyramid, no fried egg on any surface. No text, no letters, no subtitles, no logos, no watermark, no letterbox bars. No glossy plastic skin, no neon tubes, no lens flare, no orange-and-teal grading, no digital fog, no motion blur.
```

**KF09 · Ayna öncesi · Parmak şıklatma**
Kompozisyon: ışık kenarlardan merkeze çekiliyor; karanlıktan bir kare önce.
```
Stylized 3D clay-puppet stop-motion animation frame, vertical 9:16 portrait. Matte sculpted clay skin with subtle fingerprints and pores, hand-carved porous stone, coarse woven textiles with embroidered Aztec step-fret patterns, worn hammered antique gold, chipped turquoise mosaic. Grotesque-cute character design. Lit like a miniature stop-motion set: one motivated warm key light, soft falloff into deep shadows.
TEKO: skinny teenage temple apprentice with an oversized head, huge bulging bloodshot eyes with dark bags, buck teeth, messy black hair, thin chin tattoo lines, turquoise geometric paint on the forehead and both cheeks, large ears; headband with a square gold skull plaque and a tall fan of turquoise feathers; dangling gold skull earrings; crimson poncho with cream step-fret pattern, black obsidian tongue-out pendant, leather satchel stuffed with scrolls, turquoise-strapped sandals.
XOLO: small chubby pink female axolotl deity with skin speckled in tiny orange and magenta dots, floating cross-legged, three magenta feathery gills on each side of the head, two half-lidded bored yellow eyes plus a vertical third eye on the forehead holding a slowly spinning purple-pink galaxy; stepped turquoise-and-gold crown with a purple gem; round turquoise-and-gold ear discs; crimson-and-purple poncho with a gold sun-face medallion; long curled tail.
THE GLASS: an invisible glass pane directly in front of the camera, between the characters and the camera; visible only where touched.
Vertical 9:16, medium shot. XOLO mid-snap, two fingers just clicked, a tiny puff of dust at her fingertips. The light in the world is already half-gone, draining from the edges toward the center; TEKO leans close to the glass, eyes wide, ready to see. One frame before total darkness. The clay fried-egg sun in the upper right of the sky is dimming like a lamp being switched off.
High in the upper right of the sky, far away, the only sun: a giant clay fried egg, cream-white wobbly rim with sculpted ripples, plump glossy antique-gold yolk, slightly off-round and handmade, no face, no rays, no glow.
No second sun, no sunburst, no golden disc on the pyramid, no fried egg on any surface. No text, no letters, no subtitles, no logos, no watermark, no letterbox bars. No glossy plastic skin, no neon tubes, no lens flare, no orange-and-teal grading, no digital fog, no motion blur.
```

**KF10 · Çatlak · Dışarı çıkma isteği**
Kompozisyon: iki avuç kareyi çerçeveliyor, yüz aralarında; çatlaklar dışa doğru.
```
Stylized 3D clay-puppet stop-motion animation frame, vertical 9:16 portrait. Matte sculpted clay skin with subtle fingerprints and pores, hand-carved porous stone, coarse woven textiles with embroidered Aztec step-fret patterns, worn hammered antique gold, chipped turquoise mosaic. Grotesque-cute character design. Lit like a miniature stop-motion set: one motivated warm key light, soft falloff into deep shadows.
TEKO: skinny teenage temple apprentice with an oversized head, huge bulging bloodshot eyes with dark bags, buck teeth, messy black hair, thin chin tattoo lines, turquoise geometric paint on the forehead and both cheeks, large ears; headband with a square gold skull plaque and a tall fan of turquoise feathers; dangling gold skull earrings; crimson poncho with cream step-fret pattern, black obsidian tongue-out pendant, leather satchel stuffed with scrolls, turquoise-strapped sandals.
THE THUMB: a giant photorealistic human thumb and the top of the hand, no arm, entering from the bottom edge, neutral skin tone, short clean nail, no rings, no polish, no tattoos, fingerprint ridges, lit by a pale grey-blue phone-screen light; the only non-clay object in the image.
THE GLASS: an invisible glass pane directly in front of the camera, between the characters and the camera; visible only where touched.
Vertical 9:16, close-up. TEKO's two clay palms flat against the glass, fingers spread; white cracks spread outward from under his hands like frost. His face between his hands, determined, jaw set. The world behind him is smeared upward as the thumb drags. Harsh white light from the fried-egg sun, sun out of frame.
No sun anywhere in the image. No text, no letters, no subtitles, no logos, no watermark, no letterbox bars. No glossy plastic skin, no neon tubes, no lens flare, no orange-and-teal grading, no digital fog, no motion blur.
```

**KF11 · Kırılma · Lense uzanan el**
Kompozisyon: zorlanmış perspektif; el ön planda dev, yüz arkada küçük.
```
Stylized 3D clay-puppet stop-motion animation frame, vertical 9:16 portrait. Matte sculpted clay skin with subtle fingerprints and pores, hand-carved porous stone, coarse woven textiles with embroidered Aztec step-fret patterns, worn hammered antique gold, chipped turquoise mosaic. Grotesque-cute character design. Lit like a miniature stop-motion set: one motivated warm key light, soft falloff into deep shadows.
TEKO: skinny teenage temple apprentice with an oversized head, huge bulging bloodshot eyes with dark bags, buck teeth, messy black hair, thin chin tattoo lines, turquoise geometric paint on the forehead and both cheeks, large ears; headband with a square gold skull plaque and a tall fan of turquoise feathers; dangling gold skull earrings; crimson poncho with cream step-fret pattern, black obsidian tongue-out pendant, leather satchel stuffed with scrolls, turquoise-strapped sandals.
THE GLASS: an invisible glass pane directly in front of the camera, between the characters and the camera; visible only where touched.
Vertical 9:16, forced perspective toward the lens. The glass has shattered in the center into a jagged hole. TEKO's clay arm pushes through the hole straight at the camera, his open hand huge in the foreground, his face small and pleading behind it. Cold blue-white light pours in through the hole across the warm clay scene; warm clay dust drifts out toward the viewer. Glass shards suspended in the air. Sun out of frame.
No sun anywhere in the image. No text, no letters, no subtitles, no logos, no watermark, no letterbox bars. No glossy plastic skin, no neon tubes, no lens flare, no orange-and-teal grading, no digital fog, no motion blur.
```

**KF12 · Dönüşüm · Kile dönen başparmak**
Kompozisyon: makro; dönüşüm sınırı karenin tam ortasında.
```
Stylized 3D clay-puppet stop-motion animation frame, vertical 9:16 portrait. Matte sculpted clay skin with subtle fingerprints and pores, hand-carved porous stone, coarse woven textiles with embroidered Aztec step-fret patterns, worn hammered antique gold, chipped turquoise mosaic. Grotesque-cute character design. Lit like a miniature stop-motion set: one motivated warm key light, soft falloff into deep shadows.
TEKO: skinny teenage temple apprentice with an oversized head, huge bulging bloodshot eyes with dark bags, buck teeth, messy black hair, thin chin tattoo lines, turquoise geometric paint on the forehead and both cheeks, large ears; headband with a square gold skull plaque and a tall fan of turquoise feathers; dangling gold skull earrings; crimson poncho with cream step-fret pattern, black obsidian tongue-out pendant, leather satchel stuffed with scrolls, turquoise-strapped sandals.
THE THUMB: a giant photorealistic human thumb and the top of the hand, no arm, entering from the bottom edge, neutral skin tone, short clean nail, no rings, no polish, no tattoos, fingerprint ridges, lit by a pale grey-blue phone-screen light; the only non-clay object in the image.
Vertical 9:16, macro. A real photorealistic human thumb touches the tip of TEKO's clay finger. Starting at the point of contact, the thumb is turning into clay: a sharp, irregular boundary moves down the thumb, real skin on one side, matte sculpted clay on the other; the fingerprint becomes carved grooves and a crimson step-fret pattern creeps across the clay part. Sun out of frame.
No clay below the boundary line. No sun anywhere in the image. No text, no letters, no subtitles, no logos, no watermark, no letterbox bars. No glossy plastic skin, no neon tubes, no lens flare, no orange-and-teal grading, no digital fog, no motion blur.
```

**KF13 · Düşüş · Akışa kayboluş**
Kompozisyon: dikey hız; dünya yukarı, Teko aşağı.
```
Stylized 3D clay-puppet stop-motion animation frame, vertical 9:16 portrait. Matte sculpted clay skin with subtle fingerprints and pores, hand-carved porous stone, coarse woven textiles with embroidered Aztec step-fret patterns, worn hammered antique gold, chipped turquoise mosaic. Grotesque-cute character design. Lit like a miniature stop-motion set: one motivated warm key light, soft falloff into deep shadows.
TEKO: skinny teenage temple apprentice with an oversized head, huge bulging bloodshot eyes with dark bags, buck teeth, messy black hair, thin chin tattoo lines, turquoise geometric paint on the forehead and both cheeks, large ears; headband with a square gold skull plaque and a tall fan of turquoise feathers; dangling gold skull earrings; crimson poncho with cream step-fret pattern, black obsidian tongue-out pendant, leather satchel stuffed with scrolls, turquoise-strapped sandals.
XOLO: small chubby pink female axolotl deity with skin speckled in tiny orange and magenta dots, floating cross-legged, three magenta feathery gills on each side of the head, two half-lidded bored yellow eyes plus a vertical third eye on the forehead holding a slowly spinning purple-pink galaxy; stepped turquoise-and-gold crown with a purple gem; round turquoise-and-gold ear discs; crimson-and-purple poncho with a gold sun-face medallion; long curled tail.
SUN GOD: short, very rotund weary deity, bare round belly painted with crimson spirals, heavy drooping eyelids with dark bags, two red vertical paint stripes on each cheek, gap-toothed tired frown; enormous circular sun-disc headdress of turquoise-and-gold mosaic with a carved tongue-out sun mask at the crown and a fan of red, orange and purple feathers; gold-and-turquoise ear spools, gold sun-face pendant on a beaded collar; maroon-crimson cape and loincloth with gold step-fret borders; the carved sun-face ornaments on his costume (back of the headdress, chest pendant) are jewelry, not the sun in the sky; holds a painted ceramic cacao cup.
THE THUMB: a giant photorealistic human thumb and the top of the hand, no arm, entering from the bottom edge, neutral skin tone, short clean nail, no rings, no polish, no tattoos, fingerprint ridges, lit by a pale grey-blue phone-screen light; the only non-clay object in the image.
THE GLASS: an invisible glass pane directly in front of the camera, between the characters and the camera; visible only where touched.
Vertical 9:16, wide. The whole world smeared upward in a fast stroke. TEKO, both hands clutching the half-clay thumb, is yanked out through the hole and falls past the bottom edge of the frame, legs kicking, mouth wide. Shards of glass and feathers spin around him. XOLO and SUN GOD small above, watching. Sun out of frame.
No sun anywhere in the image. No text, no letters, no subtitles, no logos, no watermark, no letterbox bars. No glossy plastic skin, no neon tubes, no lens flare, no orange-and-teal grading, no digital fog, no motion blur.
```

**KF14 · Sonrası · Eksik biri**
Kompozisyon: merkezde delik ve ışık şeridi; iki karakter aşağı bakıyor, boşluk Teko'nun yeri.
```
Stylized 3D clay-puppet stop-motion animation frame, vertical 9:16 portrait. Matte sculpted clay skin with subtle fingerprints and pores, hand-carved porous stone, coarse woven textiles with embroidered Aztec step-fret patterns, worn hammered antique gold, chipped turquoise mosaic. Grotesque-cute character design. Lit like a miniature stop-motion set: one motivated warm key light, soft falloff into deep shadows.
XOLO: small chubby pink female axolotl deity with skin speckled in tiny orange and magenta dots, floating cross-legged, three magenta feathery gills on each side of the head, two half-lidded bored yellow eyes plus a vertical third eye on the forehead holding a slowly spinning purple-pink galaxy; stepped turquoise-and-gold crown with a purple gem; round turquoise-and-gold ear discs; crimson-and-purple poncho with a gold sun-face medallion; long curled tail.
SUN GOD: short, very rotund weary deity, bare round belly painted with crimson spirals, heavy drooping eyelids with dark bags, two red vertical paint stripes on each cheek, gap-toothed tired frown; enormous circular sun-disc headdress of turquoise-and-gold mosaic with a carved tongue-out sun mask at the crown and a fan of red, orange and purple feathers; gold-and-turquoise ear spools, gold sun-face pendant on a beaded collar; maroon-crimson cape and loincloth with gold step-fret borders; the carved sun-face ornaments on his costume (back of the headdress, chest pendant) are jewelry, not the sun in the sky; holds a painted ceramic cacao cup.
THE GLASS: an invisible glass pane directly in front of the camera, between the characters and the camera; visible only where touched.
Vertical 9:16, medium shot, eye level. A jagged hole in the glass in the center of the frame, a thin shaft of cold blue light falling through it onto the dusty pyramid top. XOLO and SUN GOD side by side, both looking down toward the bottom edge of the frame. Dust settling, a single turquoise feather drifting down. Quiet. The clay fried-egg sun hazy in the upper right of the sky.
High in the upper right of the sky, far away, the only sun: a giant clay fried egg, cream-white wobbly rim with sculpted ripples, plump glossy antique-gold yolk, slightly off-round and handmade, no face, no rays, no glow.
No second sun, no sunburst, no golden disc on the pyramid, no fried egg on any surface. No text, no letters, no subtitles, no logos, no watermark, no letterbox bars. No glossy plastic skin, no neon tubes, no lens flare, no orange-and-teal grading, no digital fog, no motion blur.
```

**KF15 · Son espri · Döngüden önce**
Kompozisyon: ECU; yüz üst ortada, alt kenarda küçük el, döngü ipucu.
```
Stylized 3D clay-puppet stop-motion animation frame, vertical 9:16 portrait. Matte sculpted clay skin with subtle fingerprints and pores, hand-carved porous stone, coarse woven textiles with embroidered Aztec step-fret patterns, worn hammered antique gold, chipped turquoise mosaic. Grotesque-cute character design. Lit like a miniature stop-motion set: one motivated warm key light, soft falloff into deep shadows.
XOLO: small chubby pink female axolotl deity with skin speckled in tiny orange and magenta dots, floating cross-legged, three magenta feathery gills on each side of the head, two half-lidded bored yellow eyes plus a vertical third eye on the forehead holding a slowly spinning purple-pink galaxy; stepped turquoise-and-gold crown with a purple gem; round turquoise-and-gold ear discs; crimson-and-purple poncho with a gold sun-face medallion; long curled tail.
THE GLASS: an invisible glass pane directly in front of the camera, between the characters and the camera; visible only where touched.
Vertical 9:16, extreme close-up. XOLO floats right up to the cracked glass, face in the upper-middle of the frame, half-lidded flat eyes looking straight into the lens. At the very bottom edge of the frame, a tiny clay hand with turquoise bracelets grips the edge. Sun out of frame.
No sun anywhere in the image. No text, no letters, no subtitles, no logos, no watermark, no letterbox bars. No glossy plastic skin, no neon tubes, no lens flare, no orange-and-teal grading, no digital fog, no motion blur.
```

---

## 10 · Görsel kalite kontrol (her kare ve klip için)

Buzzy test turu 1'den ve kare notlarınızdan çıkarıldı:

1. **Oran:** Çıktı dikey (720×1280 ya da 1080×1920). Yatay çıkan her şey silinir.
2. **Güneş:** Gökyüzü görünüyorsa sağ üstte tek bir yumurta güneş. Piramit süsü, Sun God'un başlığıyla karışma, yemek olarak yumurta yok.
3. **Cam:** İzler kameranın önünde, karakterlerin arkasında değil.
4. **Giriş ve çıkış:** Yalnızca alt ve üst kenardan.
5. **Yüzler:** Konuşan ağız üst yarıda, alt %25'te değil.
6. **Xolo:** Sıkılmış, yarı kapalı gözler; şaşkın değil. Galaksi dönüyor. Teko'yla aynı kadrajdaysa sağ üstte ve kadrajdan çıkmıyor.
7. **Teko'nun cam teması (Sahne 1):** Tüy cama bükülü, poncho izi seçiliyor.
8. **Başparmak:** Gerçek deri, kol yok, kimlik işareti yok; Sahne 12'ye kadar asla kil değil.
9. **Işık:** Sahne 1–5'te soğuk mavi ışık yok.
10. **Ses:** Diyaloglar Buzzy'de prompt'tan üretilir. Replik doğru mu, ses tipi karaktere uyuyor mu, Teko'nun sesi önceki klipteki sesle aynı mı? Ses tutmazsa klibin sesi kapatılıp kayıt bindirilir.
