# Cenas em 3D (Blender)

Código que modela e renderiza as cenas de `haim/noach3d/`.
Precisa de Python 3.13 com `bpy numpy scipy scikit-image pillow OpenEXR`.

- `lib.py`: modelagem, pelos e materiais. `chars.py`: personagens e animais. `world3d.py`: arca, terreno, céu e mar.
- `scenes.py NOME saida.png [pv]`: renderiza uma cena (`pv` = prévia rápida).
- `proc.py NOME...`: converte para as imagens do site. `export_ark.py`: arca da tempestade ao vivo.
- O texto da página é gerado por `node src/noach3d.js`.
