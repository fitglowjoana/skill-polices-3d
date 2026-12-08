# Enlève le fond clair uni d'un titre 3D généré par IA (PNG transparent, rogné).
# python3 scripts/detourer-titre.py entree.jpg sortie.png [--garder-sol pour le chrome et les matières grises]  (besoin : numpy, scipy, pillow)
# Animation (images d'un GIF) : --sans-rognage, pour que toutes les images gardent le même cadre.
# Marche mal sur les matières blanches (marbre, perle) : les générer sur fond vert foncé.
import sys, numpy as np
from PIL import Image
from scipy import ndimage as nd
src, out = sys.argv[1], sys.argv[2]
args = [x for x in sys.argv[3:] if not x.startswith("--")]
t0, t1 = (float(args[0]), float(args[1])) if len(args) > 1 else (14, 48)
im = np.asarray(Image.open(src).convert('RGB')).astype(np.float32)
H,W,_ = im.shape
b = np.concatenate([im[:8].reshape(-1,3), im[-8:].reshape(-1,3), im[:,:8].reshape(-1,3), im[:,-8:].reshape(-1,3)])
med = np.median(b,0)
fg = np.linalg.norm(im-med,axis=2) > 28
for _ in range(2):
    bgm = (~nd.binary_dilation(fg, iterations=12)).astype(np.float32)
    s = max(H,W)/12
    num = np.stack([nd.gaussian_filter(im[...,c]*bgm, s) for c in range(3)],2)
    den = nd.gaussian_filter(bgm, s)[...,None] + 1e-4
    bg = num/den
    d = np.linalg.norm(im-bg,axis=2)
    fg = d > 28
a = np.clip((d - t0)/(t1 - t0), 0, 1)
# remplir l'intérieur des lettres (zones fermées)
# On ne bouche que les petits trous (reflets blancs dans la matière), jamais les creux des lettres (O, A, D…).
plein = a > 0.5
trous = nd.binary_fill_holes(plein) & ~plein
lab_t, n_t = nd.label(trous)
if n_t:
    t_tailles = nd.sum(np.ones_like(a), lab_t, range(1, n_t + 1))
    petits = np.isin(lab_t, 1 + np.where(t_tailles < H * W * 0.00015)[0])
    a = np.maximum(a, petits.astype(np.float32))
# garder seulement les gros morceaux
lab, n = nd.label(a > 0.3)
if n:
    tailles = nd.sum(np.ones_like(a), lab, range(1, n+1))
    garde = np.isin(lab, 1 + np.where(tailles > H*W*0.0004)[0])
    a = a * nd.binary_dilation(garde, iterations=3)
# Le « sol » clair sous les lettres (ombre de contact, reflet) : on l'efface dans le bas du titre.
ys0, _ = np.where(a > 0.3)
if len(ys0) and "--garder-sol" not in sys.argv:
    bas = int(ys0.max() - (ys0.max() - ys0.min()) * 0.14)
    zone = np.zeros_like(a, bool); zone[bas:] = True
    mx, mn = im.max(2), im.min(2)
    gris_clair = (mx > 150) & ((mx - mn) / np.maximum(mx, 1) < 0.10)
    a = np.where(zone & gris_clair, 0, a)
    lab2, n2 = nd.label(a > 0.3)
    if n2:
        t2 = nd.sum(np.ones_like(a), lab2, range(1, n2 + 1))
        a = a * nd.binary_dilation(np.isin(lab2, 1 + np.where(t2 > H * W * 0.0004)[0]), iterations=3)
a = nd.gaussian_filter(a, 0.8)
# décontamination : retirer le fond des pixels semi-transparents
rgb = np.where(a[...,None] > 0.02, (im - bg*(1-a[...,None])) / np.maximum(a[...,None], 0.02), im)
rgb = np.clip(rgb, 0, 255)
ys, xs = np.where(a > 0.05)
y0,y1,x0,x1 = ys.min(), ys.max()+1, xs.min(), xs.max()+1
if "--sans-rognage" in sys.argv: y0, y1, x0, x1 = 0, H, 0, W  # images d'une animation : même cadre partout
o = np.dstack([rgb, a*255]).astype(np.uint8)[y0:y1, x0:x1]
Image.fromarray(o, 'RGBA').save(out)
print(out, o.shape)
