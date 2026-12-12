# AZTEC 404 · EP03 GODGPT · Sanat Yönetimi Paketi

**Kaynaklar:** EP03 Üretim Paketi (PDF), Sun God, Xolo ve Teko karakter sayfaları, S02 EP01 thumbnail'ı.
**Format:** Projeye uygun olarak 9:16, 1080×1920.

> **Numara notu:** 3. bölüm artık DEATH NOT FOUND (EVERY SCROLL 2. bölüm oldu). Bu paketteki "EP03" etiketi, GODGPT'nin yeni yeri belirlenene kadar çalışma adı olarak kalıyor.
**Bu belgenin amacı:** Üretim paketindeki prompt'ları referans görsellere göre kilitlemek, ORA'yı tasarlamak, bölümün color script'ini kurmak ve 15 keyframe prompt'unu üretime hazır hâle getirmek.

---

## 1 · Üretim sırası

Keyframe'lerden önce üç tasarımın onaylanması gerekiyor. Bu tasarımlar henüz yok. Hiçbiri kilitlenmeden üretime geçilirse her kare onları yeniden yorumlar ve bölüm boyunca tutarlılık kaybolur.

1. **ORA karakter sayfası.** İki durumu kapsamalı: Aktif ve Aydınlanmış.
2. **Kızarmış yumurta güneş.** Seride görsel bir tanımı yok.
3. **Üç ortam:** Sun God'un ofisi, Sun Stone odası ve tapınak meydanı.

Ardından keyframe'ler KF01'den KF15'e sırayla üretilir. Her karede bir önceki kare ve ilgili karakter sayfaları referans olarak verilir.

---

## 2 · STYLE LOCK (referans sayfalarından çıkarıldı)

PDF'teki STYLE satırı genel kalıyor. "Volumetric light" ve "shallow depth of field" her karede tekrarlanıyor. Bu iki ifade, referanslardaki el yapımı kil ve taş dokusunu jenerik bir yapay zekâ parıltısına çevirme riski taşıyor. Referanslarda gerçekten görülen dil şu:

| DNA | Kural |
|---|---|
| Line / Shape | Kontur yok; formu silüet taşıyor. Karakterler organik, yuvarlak ve asimetrik. Mimari ise ağır, kübik ve oyulmuş taştan. |
| Anatomy | Grotesk-sevimli: iri baş, şişkin ya da ağır kapaklı gözler, göz altı torbaları, kusurlu dişler. Yüzler asimetrik. |
| Texture | Parmak izi taşıyan mat kil ten, gözenekli el oyması taş, kaba dokuma tekstil, aşınmış dövme altın, yer yer kopmuş turkuaz mozaik. |
| Color | Seri paleti: obsidyen siyah, turkuaz, antik altın, kızıl, kozmik mor ve aksolotl pembesi. |
| Lighting | Minyatür stop-motion seti gibi: motive edilmiş tek bir sıcak ana ışık ve derin obsidyen gölgelere yumuşak düşüş. |
| Smoke / Prayer | Dualar dijital sis olarak değil, pratik efekt olarak çizilir: heykel gibi şekillendirilmiş, yarı saydam pamuk-yün ve reçine kütleleri. |
| Emotional | Yorgun bürokratik mizah. Gürültülü komedi yerine kuru zamanlama. |

**STYLE LOCK (EN), her prompt'un başına eklenir:**

```
Stylized 3D clay-puppet animation frame with handcrafted stop-motion materials: matte sculpted clay skin with subtle fingerprints and pores, hand-carved porous stone, coarse woven textiles with embroidered Aztec step-fret patterns, worn hammered antique gold, chipped turquoise mosaic. Grotesque-cute character design: oversized heads, heavy-lidded or bulging eyes with dark eye bags, imperfect teeth, asymmetric faces. Series palette: obsidian black, turquoise, antique gold, crimson, cosmic purple, axolotl pink. Lit like a miniature stop-motion set: one motivated warm key light, soft falloff into deep obsidian shadows. Prayers are practical-effect incense smoke: sculpted translucent cotton-wool and resin volumes glowing softly from within. Vertical 9:16.
```

**NEGATIVE (EN), her prompt'un sonuna eklenir:**

```
No text, no letters, no subtitles, no logos, no watermark, no letterbox bars. No realistic round sun, no sunburst, no glossy plastic skin, no neon tubes, no lens flare, no orange-and-teal grading, no digital fog, no motion blur.
```

> **Yeşil rengin kuralı:** Toksik yeşil seri paletinde yok. Bu bilinçli bir seçim olmalı: **yalnızca ORA ve ORA'nın etkisi yeşil olabilir.** Yeşilin neon gibi okunmaması için prompt'larda "toxic green" yerine şu ifade kullanılmalı: *"phosphorescent jade-green glow, like glowing ceramic glaze"*.

---

## 3 · KARAKTER KİLİTLERİ (referans sayfalarına göre düzeltildi)

**Föy kontrolü (S01E02 sırasında, üç föy yeniden incelendi):**
- **Teko:** Turkuaz boya gözlerin çevresinde değil, alında (glif) ve iki yanakta. Kulaklar belirgin biçimde büyük. Kilit düzeltildi.
- **Xolo:** Pembe tende küçük turuncu ve macenta benekler var. Kilide eklendi. Föydeki ifade listesi: Nötr (kayıtsız), Alaycı, Şaşkın (nadiren), Sinirli (pek değil), Düşünen (gibi yapıyor), Kozmik farkındalık.
- **Sun God:** Başlığın arkasında ve göğüs kolyesinde **ışınlı, yüzlü bir güneş motifi** var. Prompt'lardaki "no sunburst / no sun with rays" negatifleri modelin bu takıları silmesine ya da onları gökteki güneş sanmasına yol açabilir. Kilide "bu oymalar takı, gökteki güneş değil" notu eklendi.
- **Metinsiz referans kırpımları:** `docs/refs/` (her karakter için hero, turnaround, ifadeler). Föylerin kendisinde başlık ve etiket yazıları var; referans olarak tam föy verilirse model bu yazıları çıktıya kopyalayabilir. Buzzy ve ChatGPT'ye bu kırpımlar verilmeli.

PDF'teki CHARACTERS satırı birkaç ayırt edici özelliği atlıyor: Sun God'un çıplak göbeği ve spiral boyası, Teko'nun kafatası plakası ve çantası, Xolo'nun tacı. Bu tanımlar o eksikleri tamamlıyor.

**SUN GOD**
```
SUN GOD: short, very rotund weary deity, bare round belly painted with crimson spirals, heavy drooping eyelids with dark bags, two red vertical paint stripes on each cheek, gap-toothed tired frown; enormous circular sun-disc headdress of turquoise-and-gold mosaic with a carved tongue-out sun mask at the crown and a fan of red, orange and purple feathers; gold-and-turquoise ear spools, gold sun-face pendant on a beaded collar; maroon-crimson cape and loincloth with gold step-fret borders; the carved sun-face ornaments on his costume (back of the headdress, chest pendant) are jewelry, not the sun in the sky; holds a painted ceramic cacao cup.
```

**TEKO**
```
TEKO: skinny teenage temple apprentice with an oversized head, huge bulging bloodshot eyes with dark bags, buck teeth, messy black hair, thin chin tattoo lines, turquoise geometric paint on the forehead and both cheeks, large ears; headband with a square gold skull plaque and a tall fan of turquoise feathers; dangling gold skull earrings; crimson poncho with cream step-fret pattern, black obsidian tongue-out pendant, leather satchel stuffed with scrolls, turquoise-strapped sandals.
```

**XOLO**
```
XOLO: small chubby pink female axolotl deity with skin speckled in tiny orange and magenta dots, floating cross-legged, three magenta feathery gills on each side of the head, two half-lidded bored yellow eyes plus a vertical third eye on the forehead holding a slowly spinning purple-pink galaxy; stepped turquoise-and-gold crown with a purple gem; round turquoise-and-gold ear discs; crimson-and-purple poncho with a gold sun-face medallion; long curled tail.
```

---

## 4 · ORA · Karakter tasarımı

**Tasarım fikri:** Pantheon'daki herkes yuvarlak, sarkık, asimetrik ve kusurlu. ORA ise **mükemmel simetrik, düz ve geometrik.** Bu biçim onun makine olduğunu söylüyor. Bölümün sonunda ORA aydınlandığında simetrisi ilk kez bozuluyor: sol yanaktaki çatlak en parlak ışık kaynağına dönüşüyor. Tema bu biçimde görünür oluyor: bir tanrı olmak, kusurlu olmayı öğrenmek demek.

**Kritik tasarım kararı (kilitlenmeli):** Senaryoda altın durumda ORA'nın gözleri yarı kapalı. Taş bir maskenin göz kapağı olmadığı için bunun bir mekanizmaya ihtiyacı var. Önerim şu: Aktif durumda alnın içine gizlenmiş **oyma taş göz kapağı plakaları** var. Aydınlanmış durumda bu plakalar gözün yarısına kadar iniyor.

**Ölçek:** Maske, Teko'nun boyunun yaklaşık iki katı. Yerden bir avuç yüksekte asılı duruyor.

**Kadraj yasası:** ORA her planda tam karşıdan ve simetrik görünür. Yandan ya da 3/4 açıdan çekilmez. Bu kural ancak Sahne 14'te bozulur.

**ORA Character Sheet prompt (EN):**
```
[STYLE LOCK]
Character turnaround sheet on a neutral dark obsidian background. ORA, an ancient door-sized Teotihuacan-inspired jade oracle mask, perfectly symmetric, flat heavy brow, hollow almond-shaped eyes, half-open rectangular mouth, deep green jade with fine hairline cracks, turquoise mosaic inlays on the forehead and cheekbones, worn antique gold rim, carved stone eyelid plates hidden in the brow. From the back of the mask trails a thick bundle of braided obsidian cords intertwined with living tree roots. The mask floats a hand's width above the ground; no body.
Top row, ACTIVE state, front / three-quarter / side / back views: eyelid plates fully retracted, a slowly rotating ring of phosphorescent jade-green light inside each eye and the mouth, thin green circuit lines pulsing under the jade like veins.
Bottom row, ENLIGHTENED state, front / three-quarter / side views plus a close-up: green light fully replaced by warm antique gold, stone eyelid plates lowered to half-closed, serene expression, golden light leaking from the cracks, one crack across the left cheek glowing brightest, breaking the symmetry.
Small skinny apprentice silhouette beside the front view for scale, half the mask's height. Even soft studio lighting, consistent proportions across all views.
[NEGATIVE]
```

---

## 5 · Tanımsız tasarımlar

**Kızarmış yumurta güneş (Beşinci Güneş).** Güncel ve bağlayıcı tanım artık `docs/Seri_Kurallari.md` dosyasındaki SUN LOCK'ta. Bu bölümdeki istisna: Sahne 9–13'te güneşin yerini ORA alıyor, Sahne 14'te yumurta güneş geri dönüyor. ⚠️ Sezon planına göre yumurta güneş B01'den beri kanon. Bu yüzden görsel tasarımı B01 görüntülerinde zaten var olmalı. Aşağıdaki tanım **yalnızca B01'den kare gelmezse** kullanılacak bir yedek. B01'deki güneşin yüzü yoksa bu kurgu korunur; varsa ters çevrilir. Önerim güneşin **yüzsüz** olması. Sahne 9'da güneş fırlayıp yerine ORA geçtiğinde gökyüzü ilk kez bir yüz kazanıyor. Yüzsüz güneşten yüzlü güneşe geçiş, el değiştirmeyi kendi başına anlatıyor.
```
The Fifth Sun hanging in the sky like a giant clay fried egg: soft, wobbly cream-white rim with sculpted ripples, a plump glossy antique-gold yolk in the center, slightly off-round and handmade; no face.
```

**Sun God'un ofisi.**
```
Cramped stone office inside a temple: carved basalt desk stacked with folded bark-paper codices, a glowing wall niche shaped like a stepped doorway, cacao pot on a brazier, small high window with a shaft of warm light, obsidian floor tiles.
```

**Sun Stone odası.**
```
Underground ritual chamber, a colossal carved basalt sun disc set into the back wall with a small round polished obsidian button at its exact center, root-filled cracks in the ceiling, a heavy stone lever on the floor, torches in wall sockets.
```

**Meydan.**
```
Sunlit Aztec city plaza, a massive stepped pyramid at the center, small painted roadside shrines in the foreground, turquoise-and-crimson banners, a waterfall spilling down a cliff behind the pyramid.
```

**Figüranlar.** Kalabalık, Woman ve Man için ortak tanım:
```
Clay townspeople with round simple faces, plain crimson and turquoise woven clothes, simpler detail than the main cast.
```

---

## 6 · COLOR SCRIPT

| Blok | Sahneler | Renk ve ışık | Anlam |
|---|---|---|---|
| A | 1–2 | Sıcak oker ve obsidyen; meşale ve niş ışığı | Tükenmiş eski düzen |
| B | 3–5 | Serideki ilk yeşil; tek kaynak ORA | Yabancı bir şey içeri sızıyor |
| C | 6–7 | Yüksek anahtarlı, doygun güneşli meydan; seri paleti en canlı hâlinde | Fiziksel komedi, "her şey yolunda" |
| D | 8–10 | Yeşil ORA'dan gökyüzüne yayılıyor; Sahne 10'un sonunda kenarlar soluyor | Ele geçirme |
| E | 11–12 | Gri taş. **Tek renk noktası Xolo'nun galaksi gözü** | Dondurulmuş dünya, yalnız tanık |
| F | 13 | Gri içinde **ikinci renk noktası: Teko'nun sıcak altın dua dumanı** | İnsanca bir dua |
| G | 14 | Altın patlaması: Teko'nun dumanının rengi ORA'ya geçiyor ve renk geri geliyor | Nedensellik: ORA'yı dönüştüren duanın kendisi |
| H | 15 | Sıcak ofis; ORA'nın altını Sun God'un altınıyla aynı tonda | ORA artık pantheon'un bir parçası |

**Uygulanacak kural:** Sahne 13'teki dua dumanı beyaz-altın değil, belirgin biçimde sıcak altın olmalı. Sahne 14'teki altın da tam olarak bu ton olmalı. Böylece izleyici, ORA'nın rengini değiştiren şeyin Teko'nun duası olduğunu tek bir kelime duymadan görür.

---

## 7 · Senaryodaki tutarlılık sorunları

1. **Sahne 15'te Teko yok, ama bir repliği var.** Sahne tarifinde yalnızca ORA, Sun God ve Xolo bulunuyor. İki seçenek var: Teko kadrajın kenarında kısmen görünür ya da repliği kadraj dışından gelir. Önerim kadraj dışından gelmesi. 9:16'da dört karakter sıkışık durur ve son espri gücünü kaybeder.
2. **Sahne 12'de "tek renk Xolo'nun gözü".** Bir önceki keyframe'de (KF11) yeşil ORA güneşi gökyüzünde. ORA kadraja girerse tek renk noktası kuralı bozulur. **Çözüm:** KF12 gökyüzünü kadraj dışında bırakan bir açıyla çekilir.
3. **Sahne 8 ile Sahne 9 arasında ORA'nın konumu.** Sahne 8'de ORA'nın yüzü piramide yansıtılıyor, Sahne 9'da maske gökyüzüne yükseliyor. Önerim şu: Sahne 8'deki görüntü, Sun Stone odasından piramidin cephesine yansıyan yeşil bir projeksiyon. Sahne 9'da fiziksel maske piramidin tepesindeki tapınaktan, kablolarını kopararak yükseliyor.
4. **Birden fazla eylem içeren sahneler (3, 9, 13, 14).** Her keyframe tek bir an göstermeli. Aşağıdaki prompt'larda her biri için tek bir an seçildi; diğer eylem video prompt'unda kalıyor.
5. ~~Thumbnail numarası~~ **Çözüldü.** Konsept Havuzu'na göre "S02 EP01" thumbnail'ı EVERY SCROLL'a ait; bölüm artık S01E02, etiketi "EP 02" olarak düzeltilmeli. EP03 ile ilgisi yok.
6. **Basılmayan düğme (sezon ipliği) EP03'te eksik.** Sun Stone'un ortasındaki küçük obsidyen düğme her bölümde 1–2 saniyelik bir easter egg olarak görünmeli. EP03'ün üç sahnesi (3, 4 ve 5) Sun Stone odasında geçiyor ama hiçbirinde düğme yok. Bu yüzden KF03 ve KF05'e eklendi. Sahne 5'teki şaka için önerim: Teko kola uzanmadan önce eli bir an düğmenin üzerinde duruyor, sonra vazgeçip kolu çekiyor.

---

## 8 · KEYFRAME PROMPT'LARI (KF01–KF15)

**Kullanım:** `[STYLE LOCK]` + ilgili karakter kilidi + aşağıdaki satır + `[NEGATIVE]`. Her karede bir önceki kare ve ilgili karakter sayfaları referans olarak verilir.

**KF01 · Kurulum · Kapalı kadraj, gömülme**
```
Wide static shot, eye level, 24mm feel. Sun God's cramped stone office. A huge avalanche of glowing white-gold sculpted incense smoke has burst out of the glowing stepped wall niche and fills the lower two thirds of the frame like a snowdrift. SUN GOD is completely buried; only his hand holding the painted ceramic cacao cup pokes out of the smoke near the center, upright and steady. Codices scattered on the desk. Eye flow: niche at the top, down the smoke, to the cup.
```

**KF02 · Keşif · Tek ışık kaynağı**
```
Medium shot, slight high angle, 35mm feel. Dark temple basement with dust and hanging roots, lit only by one torch held in TEKO's left hand. TEKO kneels, brushing dirt off a giant cracked jade mask half-buried in the earth; only its brow and one almond eye are exposed, and a faint jade-green glow seeps from the buried mouth. Teko's bulging eyes reflect the green; his mouth forms a nervous grin. The torch is the warm key light, the green is a small cold accent. Deep black negative space above.
```

**KF03 · Ateşleme · Makro**
```
Macro insert shot. A thick braided cable of obsidian cord and tree root jammed into a socket in the carved basalt Sun Stone, right beside the small round polished obsidian button set in the stone's center; bright orange-gold sparks burst from the joint. In the soft-focus background, centered and perfectly symmetric, ORA's jade mask, its eyes just ignited with rotating rings of phosphorescent jade-green light. Shallow depth of field only in this shot.
```

**KF04 · İkili plan · Ölçek ve tepki karşıtlığı**
```
Medium two-shot, eye level, 35mm feel, inside the Sun Stone chamber. ORA looms in the background, centered, frontal and perfectly symmetric, twice Teko's height, eyes glowing green. Foreground left: TEKO mid-bounce, both feet off the floor, arms up, delighted. Foreground right: XOLO floating cross-legged, flat bored face, the galaxy in her third eye slowed down, looking at ORA rather than at Teko. Triangle composition: ORA at the apex, Teko and Xolo at the base corners.
```

**KF05 · Antisipasyon · Diyagonal gerilim**
```
Low angle, 24mm feel. TEKO in the foreground hauls a heavy stone lever down with his whole body weight, leaning back on a strong diagonal line of action, face strained. On the Sun Stone behind him, the small round obsidian button sits untouched in the center. From a channel in the wall a thick river of glowing white-gold sculpted smoke pours in a curving S-shape into ORA's open mouth at the top of the frame. ORA's eyes and mouth flare bright jade-green, beginning to wash the stone walls green. The moment just before the flash.
```

**KF06 · Komik gösterim · Merkezde kulak**
```
Medium shot, eye level, 50mm feel. Bright sunny temple plaza, the fried-egg sun high in a clear sky. A tired clay townswoman kneels on the left, hands together, a column of glowing white-gold smoke rising from her hands. On the right, where her husband stood, stands a giant human-sized clay ear wearing his crimson tunic and sandals, wiggling. She does not look at the ear; she stares ahead, done. Saturated, high-key, full series palette.
```

**KF07 · Dikey kompozisyon · Ölçek komedisi**
```
Extreme vertical composition, low angle from the ground, 20mm feel. A clay townsman stretched impossibly tall like rubber, his body a thin crimson-and-turquoise line rising past the full height of the stepped pyramid; his sandals are at the bottom of the frame, his neck disappears into soft white clouds at the top. Tiny townspeople at his feet look up. Leading line runs straight from the bottom to the top of the frame.
```

**KF08 · Güç ilişkisi · Simetri ve ihlal**
```
Wide shot, slightly high angle. Plaza crowd kneeling in neat symmetric rows toward the pyramid, on whose face a colossal glowing jade-green projection of ORA's mask shines, perfectly centered and frontal. In the lower foreground corner, a small empty painted shrine in warm natural colors: SUN GOD sits alone inside it, sipping from his cacao cup, the only figure facing away from the pyramid, content. Green light on the crowd, warm light on the Sun God.
```

**KF09 · El değiştirme · Derinlik katmanları**
```
Close-up, eye level, 50mm feel. SUN GOD in the empty shrine in the lower half of the frame, eyes closed, mumbling into his cacao cup, steam curling. Behind and above him in the sky, the fried-egg sun has just popped out of its place like a cork, flying up and off frame, while ORA's jade mask rises into the empty spot, trailing torn root cables, glowing green. One frozen moment: the sun mid-pop.
```

**KF10 · Otorite · Piramit kompozisyonu**
```
Extreme low angle, 20mm feel. ORA is now the sun: the jade mask centered at the top of the frame, rays of thin green circuit-like light radiating outward, the whole sky tinted jade-green. The stepped pyramid and the bowing crowd form a pyramid composition beneath it. TEKO is tiny in the bottom center, the only figure standing, head tilted up. The outer edges of the frame begin to desaturate to grey.
```

**KF11 · Donma · KF10 ile aynı kompozisyon (01:00 kesmesi)**
```
Same composition and camera as the previous frame, slightly closer. Birds frozen mid-air above the plaza, wings locked mid-beat; the waterfall behind the pyramid has turned to solid grey stone, droplets frozen. Grey creeps inward from the frame edges; ORA's green above is now the strongest color. Everything is still.
```

**KF12 · Tek tanık · Tek renk noktası**
```
Wide shot at eye level, framed below the horizon so the sky is out of frame. The entire plaza, the pyramid steps and the kneeling crowd are solid grey stone, statue-like, frozen mid-gesture. XOLO floats in the center of the frame in full color: pink skin, magenta gills, her third eye a glowing, spinning purple-pink galaxy, the only color and the only living thing in the image. His expression stays flat. Large negative space of grey around him.
```

**KF13 · Kırılganlık · İnsanca dua**
```
Close-up, slight high angle, 85mm feel. TEKO kneeling, his legs already turned to grey stone up to the waist, the stone creeping up his poncho. His hands are pressed together; his face is quiet for the first time, eyes soft, no grin. A single thin thread of warm gold glowing smoke rises from his hands, the only warm color in the grey frame. Isolated subject, lots of grey negative space above for the smoke to rise.
```

**KF14 · Aydınlanma · Simetrinin kırılması**
```
Medium shot, low angle, ORA in the sky above the plaza. ORA's green has just turned into warm antique gold; its stone eyelid plates are lowered to half-closed, expression serene. Golden light leaks from all its cracks, brightest from one crack across the left cheek, breaking the mask's symmetry for the first time. Below, color floods back in a wave from the center outward: the stone grey is breaking into living crimson, turquoise and pink; a few birds lift off. Same gold tone as Teko's prayer smoke.
```

**KF15 · Son espri · Dördüncü duvar**
```
Static medium shot, eye level, 35mm feel, Sun God's stone office. SUN GOD at his desk on the left, wiping a tear with one finger while raising his cacao cup in a proud toast. Golden ORA floats beside him on the right, serene, half-closed eyes, doing nothing. Behind them, a towering mountain of glowing white-gold prayer smoke fills the back wall up to the ceiling. Bottom center foreground: XOLO floating, turned toward the viewer, half-lidded eyes looking straight into the camera. Balanced two-god composition, both gods equally still.
```

---

## 9 · Video prompt notları

- **Yeşil flaş geçişi (00:30):** Part 2'nin açılış karesi olarak KF06 kullanılırsa geçiş temiz olur.
- **01:00 kesmesi:** KF10 ile KF11'in aynı kompozisyonda olması bu geçişi çözüyor. Part 3'te KF10 başlangıç karesi olarak verilmeli.
- **Kare hızı:** Stop-motion hissini güçlendirmek için Part prompt'larına *"animated on twos, slight stop-motion stepping"* eklenebilir. Bu bir test önerisi; Seedance'in buna nasıl tepki verdiği denenmeli.
- **ORA'nın ağzı:** Her video prompt'una *"ORA's mouth never moves; only the light ring pulses"* eklenmeli. Prompt'larda bu kural Part 1 dışında tekrar edilmiyor ve modeller maskeyi konuşturmaya meyilli.
