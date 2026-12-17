# AZTEC 404 · Seri Kuralları (bütün bölümler için bağlayıcı)

Bu belge, her bölümün üretim paketinden önce gelir. Bir bölüm paketi bu kurallarla çelişirse, senaryo bilinçli olarak aksini söylemedikçe bu belge geçerlidir.

---

## 0 · Karakter kanonu

- **XOLO dişi (she/her).** Kullanıcı kararı; önceki "Xolo erkek" kararının yerine geçer. Ses: pes, boğuk, yavaş, düz, sıkılmış yetişkin kadın sesi (alto); ince, çocuksu ya da tatlı ses değil. Prompt kilidi: `XOLO (female, she/her): small chubby pink female axolotl deity ...`. Bütün prompt'larda ve belgelerde güncellendi.
- Teko erkek (genç), Sun God erkek (yaşlı). E03'teki ölüm otomatı erkek anons sesli; bölümlerde Xolo dışında kadın ses kullanılacaksa Xolo'nunkinden belirgin farklı olmalı.

- **Format:** Ana seri 5 dk, 16:9; Shorts 9:16 devam ediyor. Uzun formatta değişen kurallar (dikey dünya yasasının gevşemesi, güvenli alanlar, klip uzunluğu): `docs/S01_5dk_Sezon_Plani.md`, 2. bölüm. SUN LOCK her iki formatta da aynen geçerli.

## 1 · SUN LOCK: Güneş her zaman kızarmış yumurta

**Kural:** Bir sahnede güneş görünüyorsa, **her bölümde ve her planda** kızarmış yumurta şeklindedir. Bu kural B01 THE SUN DIDN'T RISE'tan beri kanon (sezon planı: "Güneş bütün sezon sahanda yumurta olarak kalıyor. Görsel tutarlılık için her sahne promptunda yazılıyor.").

**Tek istisna:** Senaryonun güneşi bilinçli olarak değiştirdiği anlar. Bu anlar aşağıdaki istisna listesine yazılır; listede olmayan hiçbir sahnede güneş başka bir biçimde görünemez.

**Görsel tanım:** B01'deki güneş tasarımı referans alınmalı. B01'den bir kare gelene kadar geçici tanım:

```
THE SUN: the series' sun is a giant clay fried egg hanging in the sky: soft, wobbly cream-white rim with sculpted ripples, a plump glossy antique-gold yolk in the center, slightly off-round and handmade; no face, no rays, no glow halo. It is the only sun in the sky.
```

**Negatif (güneşin göründüğü her prompt'a eklenir):**
```
No realistic round sun, no sunburst, no lens flare, no glowing disc, no sun with rays.
```

---

## 2 · Prompt'ta güneş nasıl yazılır?

Video ve görsel modelleri "sunny", "sunlight" ya da "sky" kelimelerini gördüğünde varsayılan olarak gerçek, yuvarlak ve parlayan bir güneş çizer. Bu yüzden:

1. **Gökyüzü kadrajdaysa, güneş adıyla yazılır.** "Sunny plaza" yerine: *"the plaza in bright daylight, the clay fried-egg sun high in the sky"*.
2. **Güneş kadraj dışındaysa bu da açıkça yazılır.** Yalnızca ışığı gerekiyorsa: *"warm daylight from the fried-egg sun, sun out of frame"*. Bu, modelin kendi güneşini eklemesini önler.
3. **THE SUN tanımı, gökyüzünün göründüğü her prompt'un CHARACTERS satırının yanına eklenir**, karakter kilitleri gibi.
4. **Video prompt'larında her parçanın STYLE satırına** şu eklenir: *"Whenever the sky is visible, the only sun is THE SUN: a giant clay fried egg hanging high in the sky, far away; never a fried egg as a food prop on any surface."* Kısaltma ("THE SUN (clay fried egg)") kullanılmaz: Buzzy testinde yumurtayı sunağa yemek olarak koydu.
5. **Kontrol:** Üretilen her klipte güneş kontrol edilir. Normal bir güneş belirirse klip yeniden üretilir ya da CapCut'ta yumurta güneş plakasıyla değiştirilir.

---

## 3 · İstisna listesi (senaryonun güneşi değiştirdiği anlar)

Bölüm numaraları 15 bölümlük listeye göre (`S01_15_Bolum_Plani.md`).

| Bölüm | Sahne | Güneşe ne oluyor | Kural |
|---|---|---|---|
| E01 THE SUN DIDN'T RISE (5 dk) | C04, C13 · C01–C11 | Güneş henüz doğmamış: gökte güneş yok. C04 ve C13'te Sun God'un tabağında kahvaltı olarak küçük bir kil sahanda yumurta var; C13'te pencereden yükseliyor, C14'te güneş oluyor (5 dk kanonu) | "Yüzeyde yumurta yok" negatifinin tek istisnası; C14'ten sonra normal SUN LOCK |
| E02 EVERY SCROLL | Sahne 9 | Xolo güneşi söndürüyor, ekran tamamen kararıyor | Söndükten sonra görüntü yok; sönmeden önceki kare yumurta |
| E04 NEW FIRE UPDATE (5 dk) | C07–C17 | Yumurtanın çevresinde küçük kare turkuaz kil karolardan bir halka; tek karo eksik (%99). Yumurta değişmiyor | C17'de halka toz olup dağılıyor; gökte kalıcı bir şey kalmıyor |
| E07 SWIPE OF THE GODS (5 dk) | C08–C15 | Tutulma: soluk gümüş seramik ay diski yumurtanın önünde; yalnızca yumurtanın krem-beyaz kenarı ince bir hilal | C16'da ay çekiliyor; gökte ay kalmıyor |
| E09 GODGPT (5 dk) | C10–C15 | Yumurta güneş mantar gibi fırlıyor, yerine yeşil ORA geçiyor; C15'te ORA altına dönüyor | C16'da yumurta yerine dönüyor |
| E10 ROLLBACK (5 dk) | C04–C13 | Dört önceki güneş, her biri sağ üstte ve tek: su damlası (C04–C05), damlayan kor topu (C06–C07), pamuk sarmal (C08–C09), kıvrılmış jaguar topu (C10–C12); C13'te hızlı kesmelerle ileri sarma | C13 yumurtada bitiyor; C14'ten sonra normal SUN LOCK |
| E12 CLEAR CACHE (5 dk) | C05, C10 (anılar) | C05: Sun God yumurtayı elleriyle göğe fırlatıyor; C10: tabaktaki yumurta pencereden yükseliyor (E01 C13–C14'ün yeniden kullanımı tercih) | Anı görünümünde; şimdiki zamanda normal SUN LOCK. Plaza duvarındaki kabartmanın dairesi boyasız gri taş, güneş sayılmaz |
| E13 OUT OF OFFICE (5 dk) | C05–C18 | Tam olarak üç yumurta güneş, sağ üstten ortaya doğru bir sırada; C08'de öğlen birlikte batıyor, C15'te gün batımında birlikte batıyor, C16–C18 şafakta birlikte doğuyor | C19'da ikisi Sun God'un tabağına dönüyor; gökte tek yumurta |
| E14 XOLO.EXE HAS STOPPED (5 dk) | C08, C11 | C08: yumurta biraz sarkık ve titrek ama yerinde ve tek. C11: dört eski güneş yalnızca Xolo'nun gözünün içinde, küçük ışıklar olarak | Gökte başka güneş yok; C17'de yumurta yerine oturuyor |
| E15 END OF SUPPORT (5 dk) | C02–C16 | SOL-6 sol üstte, yumurtadan küçük: pürüzsüz beyaz-krom küre, ince soğuk beyaz ışık halkası (dünyadaki tek soğuk ışık). C11'de yumurtaya doğru yükseliyor, yumurta sönükleşiyor | C16'da SOL-6 çekiliyor; yumurta tam renge dönüyor. SOL-6 güneş değil, ayrı bir karakter |

Yeni bir bölüm güneşi değiştirecekse önce bu listeye eklenir.

---

## 4 · Açık konu

**B01'den güneşin göründüğü bir kare gerekiyor.** Yukarıdaki görsel tanım geçici. Özellikle iki şeyin doğrulanması lazım: güneşin bir yüzü var mı, ve yumurta bir tabağın (sahanın) içinde mi duruyor yoksa doğrudan gökyüzünde mi? Sezon planı "dev bir sahanda yumurta" diyor; tanım buna göre güncellenebilir.
