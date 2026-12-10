# Animasyon Film Araç Seti

Kodla animasyon film üretmek için hazır kurulmuş araçlar. Hepsi ekransız (headless) sunucuda çalışır.

| Klasör | Araç | Ne için |
|---|---|---|
| `remotion-2d/` | [Remotion](https://remotion.dev) (React) | 2D / motion graphics, yazılar, sahne kurgusu |
| `blender-3d/` | [Blender](https://blender.org) 4.0 (Python `bpy`) | 3D modelleme, karakter, ışık, kamera, render |
| `manim-2d/` | [Manim](https://manim.community) | Şekil/geometri animasyonları, açıklayıcı videolar |
| `.venv` | MoviePy | Python ile klip kesme, birleştirme, ses ekleme |
| sistem | FFmpeg | Kodlama, birleştirme, format dönüştürme |

## Kurulum

```bash
./setup.sh
```

## Örnekleri çalıştırma

```bash
# 2D (Remotion) – önizleme stüdyosu: npx remotion studio
cd remotion-2d && npx remotion render MyComp ../renders/remotion-test.mp4 && cd ..

# 3D (Blender)
blender -b -P blender-3d/demo.py -- "$PWD/renders/blender-test.mp4"

# Manim
.venv/bin/manim -ql manim-2d/demo.py Intro --media_dir renders/manim
```

## Notlar

- Sunucuda GPU yok: Blender'da **Cycles (CPU)** kullanılır, EEVEE çalışmaz.
- Ubuntu'nun Blender paketi OpenImageDenoise içermez; `scene.cycles.use_denoising = False` gerekli.
- Render çıktıları `renders/` klasörüne gider (git'e eklenmez).
