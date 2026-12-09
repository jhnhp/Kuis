"""Aset PPT Fisika AAS Kelas VII: latar bergaya poster sains + diagram ilmiah yang akurat."""
import os, math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import (FancyBboxPatch, Rectangle, Circle, Polygon, FancyArrowPatch,
                                RegularPolygon, Ellipse, Arc, Wedge)

OUT = os.path.dirname(os.path.abspath(__file__)) + "/"
os.makedirs(OUT, exist_ok=True)

NAVY, HIJAU, MERAH, ORANYE = "#1E4D6B", "#3E9B6E", "#C0392B", "#E8772E"
BIRU, TEKS, ABU = "#2F80C9", "#1E293B", "#64748B"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.weight": "bold", "svg.fonttype": "path"})


def kanvas(w, h, dpi=100):
    fig = plt.figure(figsize=(w / dpi, h / dpi), dpi=dpi)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, w); ax.set_ylim(0, h); ax.axis("off")
    return fig, ax


def simpan(fig, nama, transparan=True, dpi=200):
    for ext in ("png", "svg"):
        fig.savefig(OUT + f"{nama}.{ext}", dpi=dpi, transparent=transparan)
    plt.close(fig)
    print("  ", nama)


def gradasi(ax, w, h, c1, c2):
    g = np.linspace(0, 1, 256)[None, :]
    from matplotlib.colors import LinearSegmentedColormap
    cm = LinearSegmentedColormap.from_list("g", [c1, c2])
    ax.imshow(g, extent=[0, w, 0, h], cmap=cm, aspect="auto", zorder=0)


def heksagon(ax, x, y, r, a=0.35):
    ax.add_patch(RegularPolygon((x, y), 6, radius=r, fill=False, ec="#8FB3C1", lw=1.2, alpha=a, zorder=2))


def molekul(ax, x, y, s, a=0.35):
    pts = [(0, 0), (1, .6), (2, 0), (2, -1.1), (1, -1.7), (0, -1.1)]
    pts = [(x + px * s, y + py * s) for px, py in pts]
    ax.add_patch(Polygon(pts, closed=True, fill=False, ec="#8FB3C1", lw=1.2, alpha=a, zorder=2))
    ax.plot([pts[1][0], pts[1][0] + .9 * s], [pts[1][1], pts[1][1] + .7 * s], color="#8FB3C1", lw=1.2, alpha=a)
    ax.add_patch(Circle((pts[1][0] + .9 * s, pts[1][1] + .7 * s), .18 * s, fill=False, ec="#8FB3C1", lw=1.2, alpha=a))


def ikon_garis(ax, x, y, s, jenis, a=0.4):
    c = dict(fill=False, ec="#8FB3C1", lw=1.4, alpha=a, zorder=2)
    if jenis == "atom":
        for ang in (0, 60, 120):
            ax.add_patch(Ellipse((x, y), 2.4 * s, .8 * s, angle=ang, **c))
        ax.add_patch(Circle((x, y), .15 * s, **c))
    elif jenis == "termometer":
        ax.add_patch(FancyBboxPatch((x - .18 * s, y), .36 * s, 2 * s, boxstyle=f"round,pad=0,rounding_size={.18*s}", **c))
        ax.add_patch(Circle((x, y), .35 * s, **c))
    elif jenis == "penggaris":
        ax.add_patch(Rectangle((x, y), 3 * s, .55 * s, angle=-20, **c))


def bar_tiga_warna(ax, w, y=0, t=14):
    for i, c in enumerate((NAVY, HIJAU, MERAH)):
        ax.add_patch(Rectangle((i * w / 3, y), w / 3, t, color=c, zorder=5))


def ornamen(ax, w, h, cx, cy):
    for r in np.arange(120, 1300, 34):
        ax.add_patch(Circle((cx, cy), r, fill=False, ec=NAVY, lw=.8, alpha=.07, zorder=1))
    for (x, y, r) in [(300, 980, 22), (360, 945, 16), (880, 820, 18), (930, 300, 14), (1500, 990, 20),
                      (1840, 860, 18), (120, 120, 20), (1700, 150, 16), (820, 120, 14)]:
        heksagon(ax, x, y, r)
    molekul(ax, 60, 980, 28); molekul(ax, 1750, 260, 24)
    ikon_garis(ax, 150, 700, 40, "atom"); ikon_garis(ax, 1830, 600, 30, "termometer")
    ikon_garis(ax, 80, 330, 40, "penggaris")


# ---------------- latar ----------------
def latar_sampul():
    w, h = 1920, 1080
    fig, ax = kanvas(w, h)
    gradasi(ax, w, h, "#F4F9F7", "#E0EDF2")
    cx, cy = 1400, 560
    ornamen(ax, w, h, cx, cy)
    # piring bundar tempat ilustrasi utama
    ax.add_patch(Circle((cx + 10, cy - 14), 330, color="#B9CED6", alpha=.35, zorder=3))
    ax.add_patch(Circle((cx, cy), 330, color="#FFFFFF", zorder=4))
    ax.add_patch(Circle((cx, cy), 300, fill=False, ec="#CFE3DA", lw=3, zorder=5))
    ax.add_patch(Circle((cx, cy), 372, fill=False, ec="#9DBFB0", lw=2, ls=(0, (2, 6)), zorder=4))
    # piring kecil satelit
    ax.add_patch(Circle((1060, 330), 70, color="#FFFFFF", zorder=4, ec="#CFE3DA", lw=3))
    bar_tiga_warna(ax, w)
    simpan(fig, "latar-sampul", transparan=False, dpi=100)


def latar_penutup():
    w, h = 1920, 1080
    fig, ax = kanvas(w, h)
    gradasi(ax, w, h, "#F4F9F7", "#E0EDF2")
    ornamen(ax, w, h, 960, 560)
    bar_tiga_warna(ax, w)
    simpan(fig, "latar-penutup", transparan=False, dpi=100)


def latar_isi():
    w, h = 1920, 1080
    fig, ax = kanvas(w, h)
    ax.add_patch(Rectangle((0, 0), w, h, color="#E8F1F4", zorder=0))
    # bingkai luar
    ax.add_patch(FancyBboxPatch((34, 30), w - 68, h - 60, boxstyle="round,pad=0,rounding_size=34",
                                fc="#F8FBFC", ec=NAVY, lw=3, zorder=1))
    # pita judul
    ax.add_patch(FancyBboxPatch((36, h - 170), w - 72, 138, boxstyle="round,pad=0,rounding_size=32",
                                fc="#D3E6EE", ec="none", zorder=2))
    ax.add_patch(Rectangle((36, h - 170), w - 72, 40, color="#D3E6EE", zorder=2))
    ax.plot([36, w - 36], [h - 170, h - 170], color=NAVY, lw=2, zorder=3)
    # panel isi
    ax.add_patch(FancyBboxPatch((78, 66), w - 156, h - 262, boxstyle="round,pad=0,rounding_size=14",
                                fc="#FFFFFF", ec=NAVY, lw=1.6, zorder=2))
    simpan(fig, "latar-isi", transparan=False, dpi=100)


# ---------------- diagram ----------------
def jangka_sorong():
    fig, ax = plt.subplots(figsize=(12, 4.6)); ax.axis("off")
    x0, x1 = 37, 53  # mm
    ax.set_xlim(35.5, 54.5); ax.set_ylim(-5.2, 4.6)
    # batang skala utama
    ax.add_patch(FancyBboxPatch((x0 - .5, 0), x1 - x0 + 1, 3.2, boxstyle="round,pad=0,rounding_size=.25",
                                fc="#E5EAF0", ec="#7B8794", lw=1.5))
    for m in range(x0, x1 + 1):
        L = 1.6 if m % 10 == 0 else (1.15 if m % 5 == 0 else .75)
        ax.plot([m, m], [0, L], color=TEKS, lw=2 if m % 10 == 0 else 1.2)
        if m % 10 == 0:
            ax.text(m, 1.95, str(m // 10), ha="center", va="bottom", fontsize=22, color=TEKS)
    ax.text(x1 + .2, 2.0, "cm", fontsize=16, color=ABU, va="bottom")
    ax.text(x0 - .3, 2.7, "SKALA UTAMA", fontsize=13, color=NAVY)
    # pelat nonius
    z = 42.7
    ax.add_patch(FancyBboxPatch((z - 1, -3.1), 11, 3.05, boxstyle="round,pad=0,rounding_size=.25",
                                fc="#FFF4E8", ec=ORANYE, lw=1.5))
    for k in range(11):
        xk = z + .9 * k
        hijau = k == 7
        ax.plot([xk, xk], [0, -1.05 if k in (0, 5, 10) else -.75], color=HIJAU if hijau else TEKS, lw=3.2 if hijau else 1.3)
        ax.text(xk, -1.25, str(k), ha="center", va="top", fontsize=13, color=HIJAU if hijau else TEKS)
    ax.text(z - .8, -2.75, "SKALA NONIUS", fontsize=13, color=ORANYE)
    # sorotan garis ke-7 yang berimpit dengan 4,9 cm
    ax.add_patch(Ellipse((49, .1), .9, 1.9, fill=False, ec=HIJAU, lw=2.5))
    ax.annotate("garis nonius ke-7\nberimpit", xy=(49.35, -.6), xytext=(52.0, -4.4), fontsize=14, color=HIJAU,
                ha="center", arrowprops=dict(arrowstyle="-|>", color=HIJAU, lw=2))
    # nol nonius
    ax.annotate("angka 0 nonius lewat sedikit\ndari 4,2 cm → skala utama = 4,2 cm", xy=(z, -.2), xytext=(38.6, -4.3),
                fontsize=14, color=ORANYE, ha="center", arrowprops=dict(arrowstyle="-|>", color=ORANYE, lw=2))
    simpan(fig, "jangka-sorong-skala")


def jangka_sorong_utuh():
    fig, ax = plt.subplots(figsize=(10, 4)); ax.axis("off"); ax.set_xlim(0, 20); ax.set_ylim(-1, 8); ax.set_aspect("equal")
    ax.add_patch(Rectangle((2, 4), 17, 1.4, fc="#DDE3EA", ec="#6B7785", lw=1.5))      # batang utama
    ax.add_patch(Polygon([(2, 5.4), (3.3, 5.4), (3.3, 7.2), (2.8, 7.2), (2.8, 5.4)], fc="#DDE3EA", ec="#6B7785"))  # rahang atas tetap
    ax.add_patch(Polygon([(2, 4), (3.3, 4), (3.3, 0.2), (2.4, 1.4), (2, 1.4)], fc="#DDE3EA", ec="#6B7785"))      # rahang bawah tetap
    ax.add_patch(Rectangle((5, 3.2), 4.6, 3.0, fc="#FFE9D2", ec=ORANYE, lw=1.5))       # peluncur nonius
    ax.add_patch(Polygon([(5, 6.2), (5.5, 6.2), (5.5, 7.2), (5, 7.2)], fc="#FFE9D2", ec=ORANYE))
    ax.add_patch(Polygon([(5, 3.2), (5.9, 3.2), (5.9, 1.4), (5.5, 0.2), (5, 3.2)], fc="#FFE9D2", ec=ORANYE))
    ax.add_patch(Rectangle((9.6, 4.45), 9.4, .5, fc="#C8D0D9", ec="#6B7785"))         # batang kedalaman
    for i in range(30):
        x = 3.6 + i * .5
        ax.plot([x, x], [5.4, 5.4 - (.5 if i % 2 == 0 else .3)], color=TEKS, lw=.8)
    lab = dict(fontsize=12, color=NAVY, ha="center")
    ax.annotate("rahang dalam\n(diameter dalam)", xy=(3, 7), xytext=(1.2, 7.9), arrowprops=dict(arrowstyle="-", color=NAVY), **lab)
    ax.annotate("rahang luar\n(diameter luar/tebal)", xy=(3, 1), xytext=(10.5, .3), arrowprops=dict(arrowstyle="-", color=NAVY), **lab)
    ax.annotate("skala nonius", xy=(7.3, 3.3), xytext=(7.8, 2.0), arrowprops=dict(arrowstyle="-", color=ORANYE), fontsize=12, color=ORANYE)
    ax.annotate("pengukur kedalaman", xy=(18.5, 4.7), xytext=(16.5, 2.5), arrowprops=dict(arrowstyle="-", color=NAVY), **lab)
    ax.text(12, 6.0, "skala utama", fontsize=12, color=NAVY, ha="center")
    simpan(fig, "jangka-sorong-utuh")


def mikrometer():
    fig, ax = plt.subplots(figsize=(11, 5)); ax.axis("off"); ax.set_aspect("equal")
    ax.set_xlim(-1.2, 11.5); ax.set_ylim(-3.4, 3.6)
    baca = 5.78
    ax.add_patch(Rectangle((-0.6, -1.2), baca + .6, 2.4, fc="#E5EAF0", ec="#7B8794", lw=1.5))  # selubung
    ax.plot([-.6, baca], [0, 0], color=TEKS, lw=1.6)
    for m in range(0, 6):
        ax.plot([m, m], [0, .75], color=TEKS, lw=1.6)
        if m in (0, 5):
            ax.text(m, .95, str(m), ha="center", fontsize=20, color=TEKS)
    for m in np.arange(.5, 6, 1):
        if m < baca:
            ax.plot([m, m], [0, -.6], color=HIJAU if m == 5.5 else TEKS, lw=3 if m == 5.5 else 1.4)
    ax.text(-.6, 1.55, "mm", fontsize=13, color=ABU)
    # timbel (skala putar)
    ax.add_patch(FancyBboxPatch((baca, -2.6), 4.6, 5.2, boxstyle="round,pad=0,rounding_size=.35", fc="#FFF4E8", ec=ORANYE, lw=1.8))
    s = .22
    for v in range(19, 38):
        y = (v - 28) * s
        if abs(y) > 2.45: continue
        L = .7 if v % 5 == 0 else .42
        warna = HIJAU if v == 28 else TEKS
        ax.plot([baca - (.25 if v == 28 else 0), baca + L], [y, y], color=warna, lw=3 if v == 28 else 1.3)
        if v % 5 == 0:
            ax.text(baca + .85, y, str(v), va="center", fontsize=14, color=TEKS)
    for i in range(7):
        ax.plot([baca + 2.6 + i * .25] * 2, [-2.5, 2.5], color="#F5C9A1", lw=1)  # gerigi
    ax.annotate("skala utama terakhir\nyang terlihat: 5,5 mm", xy=(5.5, -.65), xytext=(2.4, -2.7), fontsize=14, color=HIJAU,
                ha="center", arrowprops=dict(arrowstyle="-|>", color=HIJAU, lw=2))
    ax.annotate("skala putar segaris\ngaris tengah: 28", xy=(baca + 1.9, 0), xytext=(9.0, 2.95), fontsize=14, color=HIJAU,
                ha="center", arrowprops=dict(arrowstyle="-|>", color=HIJAU, lw=2))
    ax.text(1.5, 2.6, "garis atas = 1 mm · garis bawah = 0,5 mm", fontsize=12, color=NAVY, ha="center")
    simpan(fig, "mikrometer-skala")


def mikrometer_utuh():
    fig, ax = plt.subplots(figsize=(10, 4.4)); ax.axis("off"); ax.set_aspect("equal"); ax.set_xlim(-1, 21); ax.set_ylim(-1, 9)
    ax.add_patch(Arc((5, 5), 9, 9, theta1=180, theta2=360, lw=22, color="#4F6D8A"))    # bingkai U
    ax.add_patch(Rectangle((.2, 5), 1.0, 1.2, fc="#9AA9B8", ec="#4F6D8A"))              # landasan/rahang tetap
    ax.add_patch(Rectangle((1.9, 5.15), 3.6, .9, fc="#C8D0D9", ec="#6B7785"))           # poros geser
    ax.add_patch(Rectangle((9.3, 4.7), 3.6, 1.8, fc="#E5EAF0", ec="#7B8794"))           # selubung
    ax.add_patch(Rectangle((5.5, 4.95), 3.8, 1.3, fc="#C8D0D9", ec="#6B7785"))
    ax.add_patch(FancyBboxPatch((12.9, 4.3), 4.2, 2.6, boxstyle="round,pad=0,rounding_size=.3", fc="#FFE9D2", ec=ORANYE))  # timbel
    ax.add_patch(FancyBboxPatch((17.1, 4.8), 1.8, 1.6, boxstyle="round,pad=0,rounding_size=.2", fc="#F6C08F", ec=ORANYE))  # ratchet
    lab = dict(fontsize=12, color=NAVY, ha="center", arrowprops=dict(arrowstyle="-", color=NAVY))
    ax.annotate("rahang tetap", xy=(.7, 6.2), xytext=(.7, 8.2), **lab)
    ax.annotate("poros geser", xy=(3.5, 6.0), xytext=(4.5, 8.2), **lab)
    ax.annotate("selubung\n(skala utama)", xy=(11, 6.5), xytext=(10.5, 8.1), **lab)
    ax.annotate("timbel\n(skala putar)", xy=(15, 4.3), xytext=(14.5, 1.9), **lab)
    ax.annotate("pemutar halus\n(ratchet)", xy=(18, 4.8), xytext=(19.0, 2.4), **lab)
    ax.annotate("bingkai", xy=(5, .6), xytext=(9.5, .3), **lab)
    simpan(fig, "mikrometer-utuh")


def partikel():
    fig, ax = plt.subplots(figsize=(13, 5)); ax.axis("off"); ax.set_aspect("equal"); ax.set_xlim(0, 39); ax.set_ylim(-2.6, 12)
    r = .55
    def wadah(x):
        ax.add_patch(FancyBboxPatch((x, 0), 10, 10.5, boxstyle="round,pad=0,rounding_size=.8", fc="#F5FAFD", ec=NAVY, lw=2.5))
        ax.add_patch(Rectangle((x - .1, 10.2), 10.2, .6, color="#FFFFFF", zorder=3))   # mulut wadah terbuka
    def bola(x, y, c=BIRU):
        ax.add_patch(Circle((x, y), r, fc=c, ec="#1C4E80", lw=1.2, zorder=4))
        ax.add_patch(Circle((x - .17, y + .17), .16, fc="white", alpha=.7, zorder=5))
    # padat: kisi 4x4 rapat dan teratur
    wadah(1)
    for i in range(4):
        for j in range(4):
            x, y = 3.35 + i * 1.1, .75 + j * 1.1
            bola(x, y)
    for (x, y) in [(2.55, 2.4), (8.55, 2.4)]:
        ax.add_patch(Arc((x, y), .6, 1.2, theta1=120, theta2=240, color=ORANYE, lw=1.8))
    ax.text(6, -1.4, "PADAT", ha="center", fontsize=22, color=NAVY)
    ax.text(6, -2.4, "rapat · teratur · bergetar", ha="center", fontsize=12, color=ABU)
    # cair: rapat tidak teratur di bagian bawah, permukaan datar
    wadah(14.5)
    ax.add_patch(Rectangle((14.6, .1), 9.8, 4.9, color="#D7ECFA", zorder=2))
    ax.plot([14.6, 24.4], [5.0, 5.0], color=BIRU, lw=2, zorder=3)
    rng = np.random.default_rng(7)
    pos = []
    for j in range(4):
        for i in range(8):
            x = 15.4 + i * 1.12 + (0.5 if j % 2 else 0) + rng.uniform(-.12, .12)
            y = .72 + j * 1.05 + rng.uniform(-.1, .1)
            if x < 23.75 and y < 4.45 and rng.random() > .12:
                pos.append((x, y))
    for p in pos: bola(*p)
    ax.text(19.5, -1.4, "CAIR", ha="center", fontsize=22, color=NAVY)
    ax.text(19.5, -2.4, "agak renggang · berpindah", ha="center", fontsize=12, color=ABU)
    # gas: jarang, tersebar, bergerak bebas
    wadah(28)
    gas = [(29.6, 8.6), (33.2, 9.0), (36.4, 7.6), (30.6, 5.2), (34.6, 4.6), (37.0, 2.3), (29.8, 1.6), (33.0, 1.4)]
    arah = [(1, -.5), (-.8, -.6), (-.6, .8), (.9, .5), (-.7, .7), (-.9, .4), (.9, .6), (.5, .9)]
    for (x, y), (dx, dy) in zip(gas, arah):
        bola(x, y)
        ax.add_patch(FancyArrowPatch((x + dx * .7, y + dy * .7), (x + dx * 1.7, y + dy * 1.7), arrowstyle="-|>",
                                     mutation_scale=14, color=ORANYE, lw=1.8, zorder=4))
    ax.text(33, -1.4, "GAS", ha="center", fontsize=22, color=NAVY)
    ax.text(33, -2.4, "sangat renggang · bebas", ha="center", fontsize=12, color=ABU)
    simpan(fig, "partikel-wujud-zat")


def segitiga_wujud():
    fig, ax = plt.subplots(figsize=(12, 8.2)); ax.axis("off"); ax.set_aspect("equal"); ax.set_xlim(-7.4, 7.4); ax.set_ylim(-4.9, 6.6)
    V = {"CAIR": (0, 5.0), "PADAT": (-5.2, -1.6), "GAS": (5.2, -1.6)}
    warna = {"CAIR": BIRU, "PADAT": ORANYE, "GAS": MERAH}
    for k, (x, y) in V.items():
        ax.add_patch(FancyBboxPatch((x - 1.3, y - .55), 2.6, 1.1, boxstyle="round,pad=0,rounding_size=.3", fc=warna[k], ec="none", zorder=5))
        ax.text(x, y, k, ha="center", va="center", fontsize=22, color="white", zorder=6)
    pasang = [("PADAT", "CAIR", "mencair", "membeku"), ("CAIR", "GAS", "menguap", "mengembun"), ("PADAT", "GAS", "menyublim", "mengkristal")]
    G = np.array([0, 5.0 + -1.6 * 2]) / 3  # pusat segitiga
    for a, b, serap, lepas in pasang:
        A, B = np.array(V[a]), np.array(V[b])
        d = (B - A) / np.linalg.norm(B - A)
        n = np.array([-d[1], d[0]])
        M = (A + B) / 2
        if np.dot(M - G, n) < 0: n = -n                      # n menunjuk ke luar segitiga
        for arah, nama, c, off in ((1, serap, MERAH, .32), (-1, lepas, BIRU, -.32)):
            P, Q = (A, B) if arah == 1 else (B, A)
            ax.add_patch(FancyArrowPatch(tuple(P + n * off + d * arah * 1.55 * (1 if arah == 1 else 1)),
                                         tuple(Q + n * off - d * arah * 1.55), arrowstyle="-|>", mutation_scale=26,
                                         color=c, lw=3.2, zorder=3, shrinkA=0, shrinkB=0))
            t = M + n * (off + (1.0 if off > 0 else -1.0))
            ax.text(t[0], t[1], nama, ha="center", va="center", fontsize=17, color=c,
                    bbox=dict(boxstyle="round,pad=.25", fc="white", ec="none"), zorder=6)
    ax.add_patch(FancyBboxPatch((-6.9, -4.75), 13.8, .9, boxstyle="round,pad=0,rounding_size=.3", fc="#F1F5F9", ec="none"))
    ax.text(-3.4, -4.3, "■ merah = menyerap kalor", color=MERAH, fontsize=15, ha="center", va="center")
    ax.text(3.4, -4.3, "■ biru = melepas kalor", color=BIRU, fontsize=15, ha="center", va="center")
    simpan(fig, "segitiga-perubahan-wujud")


def termometer():
    fig, ax = plt.subplots(figsize=(12, 7)); ax.axis("off"); ax.set_xlim(-3.2, 14.6); ax.set_ylim(-2.6, 13.4)
    skala = [("°C", 0, 100, "40"), ("°R", 0, 80, "32"), ("°F", 32, 212, "104"), ("K", 273, 373, "313")]
    for y, lab in ((0, "titik beku air"), (10, "titik didih air")):
        ax.plot([-3.0, 14.4], [y, y], color=ABU, ls=(0, (5, 5)), lw=1.4)
        ax.text(-3.0, y + .3, lab, fontsize=13, color=ABU, ha="left")
    ax.plot([-3.0, 14.4], [4, 4], color=MERAH, ls=(0, (2, 4)), lw=1.6)
    for i, (sat, lo, hi, v) in enumerate(skala):
        x = i * 3.6 + .4
        ax.add_patch(FancyBboxPatch((x - .38, -.6), .76, 11.8, boxstyle="round,pad=0,rounding_size=.38", fc="white", ec=NAVY, lw=2.2, zorder=2))
        ax.add_patch(Circle((x, -1.25), .78, fc=MERAH, ec=NAVY, lw=2.2, zorder=3))
        ax.add_patch(Rectangle((x - .17, -.9), .34, 4.9, color=MERAH, zorder=4))
        for t in np.arange(0, 10.01, 1):
            ax.plot([x + .38, x + .62], [t, t], color=NAVY, lw=1.2)
        ax.text(x + .8, 10, str(hi), va="center", fontsize=16, color=TEKS)
        ax.text(x + .8, 0, str(lo), va="center", fontsize=16, color=TEKS)
        ax.text(x + .8, 4, v, va="center", fontsize=16, color=MERAH, bbox=dict(boxstyle="round,pad=.15", fc="white", ec="none"))
        ax.text(x, 12.3, sat, ha="center", fontsize=24, color=NAVY)
    simpan(fig, "termometer-empat-skala")


def grafik_kalor():
    fig, ax = plt.subplots(figsize=(11, 6.4))
    X = [0, 1.2, 3.6, 7.2, 12.6, 13.8]; Y = [-20, 0, 0, 100, 100, 120]
    seg = [("es naik suhu\nQ = m·c·ΔT", MERAH), ("es melebur (0 °C)\nQ = m·L", ORANYE), ("air naik suhu\nQ = m·c·ΔT", MERAH),
           ("air mendidih/menguap (100 °C)\nQ = m·L", ORANYE), ("uap naik suhu", MERAH)]
    for i, (lab, c) in enumerate(seg):
        ax.plot(X[i:i + 2], Y[i:i + 2], color=c, lw=5, solid_capstyle="round")
    off = [(-.75, 26, "left"), (0, -26, "center"), (-.4, 4, "right"), (0, 12, "center"), (1.3, 20, "right")]
    for i, ((lab, c), (dx, dy, ha)) in enumerate(zip(seg, off)):
        mx, my = (X[i] + X[i + 1]) / 2, (Y[i] + Y[i + 1]) / 2
        ax.text(mx + dx, my + dy, lab, color=c, fontsize=13, ha=ha, va="center")
    ax.axhline(0, color=ABU, ls=(0, (4, 4)), lw=1); ax.axhline(100, color=ABU, ls=(0, (4, 4)), lw=1)
    ax.set_yticks([0, 100]); ax.set_yticklabels(["0", "100"], fontsize=15); ax.set_xticks([])
    ax.set_ylabel("Suhu (°C)", fontsize=16, color=NAVY); ax.set_xlabel("Kalor yang diserap (J) →", fontsize=16, color=NAVY)
    ax.set_xlim(-.3, 14.6); ax.set_ylim(-35, 140)
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    for s in ("left", "bottom"): ax.spines[s].set_linewidth(2); ax.spines[s].set_color(NAVY)
    fig.tight_layout()
    simpan(fig, "grafik-kalor-es-air-uap")


def akuarium():
    fig, ax = plt.subplots(figsize=(10, 6.6)); ax.axis("off"); ax.set_aspect("equal"); ax.set_xlim(-.6, 15.6); ax.set_ylim(-.8, 10.2)
    ax.add_patch(Rectangle((0, 0), 10, 7.2, color="#CFE8F7", zorder=1))
    xs = np.linspace(0, 10, 200); ax.plot(xs, 7.2 + .08 * np.sin(xs * 4), color=BIRU, lw=2.5, zorder=3)
    ax.plot([0, 0, 10, 10], [9.4, 0, 0, 9.4], color=NAVY, lw=3.5, zorder=4)
    # P terapung: 60% tercelup
    ax.add_patch(Rectangle((1.0, 7.2 - 1.2), 2.0, 2.0, fc=ORANYE, ec="#9A4A12", lw=1.5, zorder=2))
    # Q melayang
    ax.add_patch(Rectangle((4.2, 3.4), 2.0, 2.0, fc=HIJAU, ec="#245E43", lw=1.5, zorder=2))
    # R tenggelam
    ax.add_patch(Rectangle((7.3, .05), 2.0, 2.0, fc=MERAH, ec="#7A2017", lw=1.5, zorder=2))
    for (x, y, t, c) in [(2.0, 7.0, "P", "white"), (5.2, 4.4, "Q", "white"), (8.3, 1.05, "R", "white")]:
        ax.text(x, y, t, ha="center", va="center", fontsize=22, color=c, zorder=5)
    lab = [(9.3, "P · 0,6 g/cm³ → terapung", ORANYE, 3.0, 7.7), (5.9, "Q · 1,0 g/cm³ → melayang", HIJAU, 6.2, 4.4),
           (1.1, "R · 2,5 g/cm³ → tenggelam", MERAH, 9.3, 1.05)]
    for y, t, c, xa, ya in lab:
        ax.annotate(t, xy=(xa, ya), xytext=(10.6, y), fontsize=14, color=c, va="center",
                    arrowprops=dict(arrowstyle="-", color=c, lw=1.5))
    ax.text(6.6, 7.5, "permukaan air", fontsize=12, color=BIRU)
    simpan(fig, "akuarium-terapung-melayang-tenggelam")


def tabung_lapisan():
    fig, ax = plt.subplots(figsize=(5.4, 7)); ax.axis("off"); ax.set_aspect("equal"); ax.set_xlim(-1, 9); ax.set_ylim(-1.5, 11.5)
    lap = [(0, 3, "#B9C2CC", "raksa · 13,6 g/cm³"), (3, 6.6, "#CFE8F7", "air · 1,0 g/cm³"), (6.6, 9.4, "#F7D774", "minyak · 0,8 g/cm³")]
    for y0, y1, c, t in lap:
        ax.add_patch(Rectangle((0, y0), 3, y1 - y0, color=c))
        ax.text(3.4, (y0 + y1) / 2, t, va="center", fontsize=13, color=TEKS)
    ax.add_patch(Arc((1.5, 0), 3, 2.4, theta1=180, theta2=360, color=NAVY, lw=3))
    ax.add_patch(Wedge((1.5, 0), 1.5, 180, 360, color="#B9C2CC"))
    ax.plot([0, 0], [0, 10.6], color=NAVY, lw=3); ax.plot([3, 3], [0, 10.6], color=NAVY, lw=3)
    ax.text(1.5, 11.0, "atas: massa jenis terkecil", ha="center", fontsize=11, color=ABU)
    simpan(fig, "tabung-lapisan-zat-cair")


def api(ax, x, y, s):
    ax.add_patch(Polygon([(x - .5 * s, y), (x, y + 1.6 * s), (x + .5 * s, y)], closed=True, fc=ORANYE, ec="none"))
    ax.add_patch(Polygon([(x - .25 * s, y), (x, y + .9 * s), (x + .25 * s, y)], closed=True, fc="#FFD166", ec="none"))


def pemuaian_batang():
    fig, ax = plt.subplots(figsize=(11, 4.4)); ax.axis("off"); ax.set_xlim(-1.5, 14.5); ax.set_ylim(-1.6, 6)
    ax.add_patch(Rectangle((0, 3.6), 10, .9, fc="#B7C3CF", ec="#5E6B78", lw=1.5))
    ax.text(-.2, 4.05, "30 °C", ha="right", va="center", fontsize=15, color=BIRU)
    ax.add_patch(Rectangle((0, .8), 10, .9, fc="#B7C3CF", ec="#5E6B78", lw=1.5))
    ax.add_patch(Rectangle((10, .8), 1.4, .9, fc=ORANYE, ec="#9A4A12", lw=1.5))
    ax.text(-.2, 1.25, "80 °C", ha="right", va="center", fontsize=15, color=MERAH)
    for x in (2.5, 5, 7.5): api(ax, x, -1.3, 1.1)
    ax.plot([10, 10], [-.2, 5.2], color=ABU, ls=(0, (4, 4)), lw=1.3)
    ax.annotate("", xy=(0, 5.2), xytext=(10, 5.2), arrowprops=dict(arrowstyle="<->", color=NAVY, lw=2))
    ax.text(5, 5.45, "L₀ = 2 m", ha="center", fontsize=15, color=NAVY)
    ax.annotate("", xy=(10, 2.2), xytext=(11.4, 2.2), arrowprops=dict(arrowstyle="<->", color=ORANYE, lw=2))
    ax.text(10.7, 2.5, "ΔL", ha="center", fontsize=16, color=ORANYE)
    ax.text(11.8, 1.25, "L = L₀ + ΔL", va="center", fontsize=14, color=TEKS)
    simpan(fig, "pemuaian-batang")


def bimetal():
    fig, ax = plt.subplots(figsize=(12, 4.6)); ax.axis("off"); ax.set_aspect("equal"); ax.set_xlim(-.5, 23.5); ax.set_ylim(-3.2, 5.6)
    # sebelum dipanaskan
    ax.add_patch(Rectangle((0, 2.2), 8, .55, fc="#D9824B", ec="#8A4B22"))
    ax.add_patch(Rectangle((0, 1.65), 8, .55, fc="#9AA5B1", ec="#56616D"))
    ax.text(8.3, 2.47, "tembaga", va="center", fontsize=13, color="#8A4B22")
    ax.text(8.3, 1.92, "besi", va="center", fontsize=13, color="#56616D")
    ax.text(4, 4.0, "sebelum dipanaskan: lurus", ha="center", fontsize=15, color=NAVY)
    ax.annotate("", xy=(13.2, 2.1), xytext=(11.2, 2.1), arrowprops=dict(arrowstyle="-|>", color=MERAH, lw=3))
    api(ax, 12.2, -.4, 1.0)
    # sesudah: melengkung ke arah besi (besi di sisi cekung/dalam)
    cx, cy, R = 18.5, -6.5, 9.0
    t = np.linspace(np.radians(66), np.radians(114), 100)
    for r0, r1, fc, ec in ((R + .55, R + 1.1, "#D9824B", "#8A4B22"), (R, R + .55, "#9AA5B1", "#56616D")):
        xo, yo = cx + r1 * np.cos(t), cy + r1 * np.sin(t)
        xi, yi = cx + r0 * np.cos(t[::-1]), cy + r0 * np.sin(t[::-1])
        ax.add_patch(Polygon(np.c_[np.r_[xo, xi], np.r_[yo, yi]], fc=fc, ec=ec))
    ax.text(18.5, 4.6, "sesudah dipanaskan", ha="center", fontsize=15, color=NAVY)
    ax.text(18.5, -1.6, "melengkung ke arah BESI\n(koefisien muai lebih kecil)", ha="center", fontsize=13, color=MERAH)
    simpan(fig, "bimetal")


def angin():
    fig, axs = plt.subplots(1, 2, figsize=(13, 4.8))
    for ax, siang in zip(axs, (True, False)):
        ax.axis("off"); ax.set_aspect("equal"); ax.set_xlim(0, 12); ax.set_ylim(-.6, 7.4)
        ax.add_patch(Rectangle((0, 0), 6, 1.4, color="#C9A26B"))     # darat
        ax.add_patch(Rectangle((6, 0), 6, 1.1, color="#7FC3E8"))     # laut
        ax.text(3, .5, "DARAT", ha="center", fontsize=13, color="white"); ax.text(9, .45, "LAUT", ha="center", fontsize=13, color="white")
        if siang:
            ax.add_patch(Circle((1.2, 6.3), .6, color="#F9C846"))
            panas, dingin = 3, 9
            judul, ket = "SIANG · angin laut", "darat lebih cepat panas → angin bertiup dari laut ke darat"
        else:
            ax.add_patch(Circle((1.2, 6.3), .55, color="#CBD5E1")); ax.add_patch(Circle((1.45, 6.45), .5, color="white"))
            panas, dingin = 9, 3
            judul, ket = "MALAM · angin darat", "darat lebih cepat dingin → angin bertiup dari darat ke laut"
        kw = dict(arrowstyle="-|>", mutation_scale=22, lw=3)
        ax.add_patch(FancyArrowPatch((panas, 2.0), (panas, 4.8), color=MERAH, **kw))                       # naik di tempat panas
        rad = -.15 if panas < dingin else .15
        ax.add_patch(FancyArrowPatch((panas, 5.2), (dingin, 5.2), color=MERAH, connectionstyle=f"arc3,rad={rad}", **kw))
        ax.add_patch(FancyArrowPatch((dingin, 4.8), (dingin, 2.2), color=BIRU, **kw))                      # turun di tempat dingin
        ax.add_patch(FancyArrowPatch((dingin, 1.9), (panas, 1.9), color=BIRU, connectionstyle=f"arc3,rad={rad}", **kw))
        ax.text(6, 7.0, judul, ha="center", fontsize=17, color=NAVY)
        ax.text(6, -.5, ket, ha="center", fontsize=11, color=TEKS)
    fig.tight_layout()
    simpan(fig, "angin-laut-angin-darat")


def tangga_satuan():
    fig, ax = plt.subplots(figsize=(9, 6.4)); ax.axis("off"); ax.set_aspect("equal"); ax.set_xlim(-.5, 15.5); ax.set_ylim(-1, 10.8)
    sat = ["km", "hm", "dam", "m", "dm", "cm", "mm"]
    for i, s in enumerate(sat):
        x, y = i * 2.1, (6 - i) * 1.45
        utama = s == "m"
        ax.add_patch(FancyBboxPatch((x, y), 1.9, 1.15, boxstyle="round,pad=0,rounding_size=.25",
                                    fc=NAVY if utama else "#DCEAF2", ec=NAVY, lw=1.5))
        ax.text(x + .95, y + .57, s, ha="center", va="center", fontsize=20, color="white" if utama else NAVY)
        if i < 6:
            ax.add_patch(FancyArrowPatch((x + 1.95, y + .85), (x + 2.3, y - .15), arrowstyle="-|>", mutation_scale=16,
                                         color=ORANYE, lw=2, connectionstyle="arc3,rad=-.4"))
            ax.add_patch(FancyArrowPatch((x + 2.0, y - .35), (x - .1, y + .3), arrowstyle="-|>", mutation_scale=16,
                                         color=BIRU, lw=2, connectionstyle="arc3,rad=-.4"))
    ax.text(10.6, 8.6, "turun 1 anak tangga: × 10", fontsize=15, color=ORANYE, ha="center")
    ax.text(10.6, 7.7, "naik 1 anak tangga: : 10", fontsize=15, color=BIRU, ha="center")
    simpan(fig, "tangga-satuan-panjang")


# ---------- ikon kecil (kotak 600x600) ----------
GELAS = dict(fc="#EAF4FB", ec=NAVY, lw=4)


def ikon_kanvas():
    fig, ax = kanvas(600, 600)
    ax.set_aspect("equal")
    return fig, ax


def gelas_kimia(ax, x, y, w, h, isi=None, tinggi=.45):
    ax.add_patch(Rectangle((x, y), w, h, **GELAS, zorder=3))
    if isi:
        ax.add_patch(Rectangle((x + 4, y + 4), w - 8, h * tinggi, fc=isi, ec="none", zorder=4))
    ax.plot([x, x + w], [y + h, y + h], color=NAVY, lw=6, zorder=5)


def ikon_filtrasi():
    fig, ax = ikon_kanvas()
    ax.add_patch(Polygon([(170, 470), (430, 470), (320, 300), (280, 300)], fc="#EAF4FB", ec=NAVY, lw=4, zorder=3))
    ax.add_patch(Polygon([(190, 460), (410, 460), (300, 320)], fc="white", ec="#B9A27A", lw=3, zorder=4))
    ax.add_patch(Polygon([(215, 445), (385, 445), (345, 395), (255, 395)], fc="#8B6B3E", ec="none", zorder=5))
    for i in range(14):
        ax.add_patch(Circle((235 + (i * 37) % 140, 410 + (i * 13) % 30), 7, fc="#5A4426", ec="none", zorder=6))
    ax.add_patch(Rectangle((285, 200), 30, 100, fc="#EAF4FB", ec=NAVY, lw=4, zorder=3))
    ax.add_patch(Circle((300, 180), 9, fc="#7CC3EA", ec="none", zorder=4))
    gelas_kimia(ax, 190, 40, 220, 150, "#9ED3F0", .5)
    simpan(fig, "ikon-filtrasi")


def ikon_evaporasi():
    fig, ax = ikon_kanvas()
    ax.add_patch(Circle((470, 480), 55, fc="#F7C548", ec="none"))
    for k in range(8):
        a = k * math.pi / 4
        ax.plot([470 + 70 * math.cos(a), 470 + 95 * math.cos(a)], [480 + 70 * math.sin(a), 480 + 95 * math.sin(a)], color="#F7C548", lw=6)
    mangkuk = Wedge((300, 250), 170, 180, 360, fc="#EAF4FB", ec=NAVY, lw=4, zorder=3)
    ax.add_patch(mangkuk)
    air = Rectangle((120, 60), 360, 160, fc="#9ED3F0", ec="none", zorder=4)
    ax.add_patch(air); air.set_clip_path(mangkuk)
    for i in range(12):
        k = Rectangle((200 + (i * 53) % 200, 110 + (i * 23) % 60), 18, 18, fc="white", ec="#94A3B8", lw=1.5, zorder=5)
        ax.add_patch(k); k.set_clip_path(mangkuk)
    ax.text(300, 30, "garam tertinggal", ha="center", fontsize=16, color=NAVY)
    for x0 in (230, 300, 370):
        t = np.linspace(0, 1, 50)
        ax.plot(x0 + 18 * np.sin(t * 4 * math.pi), 270 + 160 * t, color="#7CC3EA", lw=5, alpha=.9)
        ax.add_patch(FancyArrowPatch((x0, 420), (x0, 455), arrowstyle="-|>", mutation_scale=28, color="#7CC3EA", lw=5))
    simpan(fig, "ikon-evaporasi")


def ikon_distilasi():
    fig, ax = ikon_kanvas()
    ax.add_patch(Circle((140, 260), 85, fc="#EAF4FB", ec=NAVY, lw=4, zorder=3))
    ax.add_patch(Wedge((140, 260), 80, 200, 340, fc="#E8A87C", ec="none", zorder=4))
    ax.add_patch(Rectangle((125, 340), 30, 70, fc="#EAF4FB", ec=NAVY, lw=4, zorder=3))
    api(ax, 140, 110, 60)
    ax.add_patch(Polygon([(150, 395), (470, 250), (478, 268), (158, 413)], fc="#D6EEF8", ec=NAVY, lw=4, zorder=3))
    ax.add_patch(Polygon([(200, 385), (440, 276), (444, 284), (204, 393)], fc="#7CC3EA", ec="none", zorder=4))
    ax.text(330, 380, "air\npendingin", fontsize=15, color=BIRU, ha="center")
    gelas_kimia(ax, 420, 60, 130, 150, "#C9E7F7", .4)
    ax.add_patch(Circle((468, 235), 8, fc="#7CC3EA", ec="none", zorder=4))
    simpan(fig, "ikon-distilasi")


def ikon_kromatografi():
    fig, ax = ikon_kanvas()
    gelas_kimia(ax, 150, 40, 300, 480, "#DCEFF9", .12)
    ax.add_patch(Rectangle((240, 70), 120, 470, fc="white", ec="#94A3B8", lw=3, zorder=6))
    ax.plot([240, 360], [130, 130], color=ABU, lw=2, ls="--", zorder=7)
    for (y, w, c) in [(470, 22, "#2F80C9"), (390, 26, "#8E44AD"), (300, 30, "#E84393"), (210, 26, "#F1C40F"), (140, 16, "#1E293B")]:
        ax.add_patch(Ellipse((300, y), 2 * w + 10, w + 6, fc=c, ec="none", alpha=.85, zorder=7))
    ax.add_patch(FancyArrowPatch((395, 160), (395, 480), arrowstyle="-|>", mutation_scale=30, color=ORANYE, lw=5, zorder=8))
    simpan(fig, "ikon-kromatografi")


def ikon_sublimasi():
    fig, ax = ikon_kanvas()
    api(ax, 300, 20, 70)
    ax.add_patch(Wedge((300, 300), 150, 180, 360, fc="#EAF4FB", ec=NAVY, lw=4, zorder=3))
    for i in range(7):
        ax.add_patch(Circle((215 + i * 28, 205 + (i % 2) * 16), 18, fc="white", ec="#94A3B8", lw=2, zorder=5))
    ax.add_patch(Polygon([(160, 300), (440, 300), (325, 500), (275, 500)], fc="#F1F7FB", ec=NAVY, lw=4, alpha=.9, zorder=6))
    ax.add_patch(Rectangle((282, 500), 36, 70, fc="#F1F7FB", ec=NAVY, lw=4, zorder=6))
    for (x, y) in [(240, 360), (355, 370), (300, 450), (300, 330), (330, 410)]:
        ax.add_patch(RegularPolygon((x, y), 6, radius=16, fc="white", ec="#5DADE2", lw=3, zorder=7))
    for x0 in (250, 300, 350):
        ax.add_patch(FancyArrowPatch((x0, 240), (x0, 290), arrowstyle="-|>", mutation_scale=20, color=ORANYE, lw=4, zorder=8))
    simpan(fig, "ikon-sublimasi")


def ikon_magnet():
    fig, ax = ikon_kanvas()
    ax.add_patch(Wedge((300, 430), 150, 0, 180, width=80, fc=MERAH, ec=NAVY, lw=4, zorder=3))
    ax.add_patch(Rectangle((150, 330), 80, 100, fc=MERAH, ec=NAVY, lw=4, zorder=3))
    ax.add_patch(Rectangle((370, 330), 80, 100, fc=BIRU, ec=NAVY, lw=4, zorder=3))
    ax.add_patch(Rectangle((150, 290), 80, 40, fc="#E5E7EB", ec=NAVY, lw=4, zorder=3))
    ax.add_patch(Rectangle((370, 290), 80, 40, fc="#E5E7EB", ec=NAVY, lw=4, zorder=3))
    ax.text(190, 380, "U", ha="center", va="center", fontsize=30, color="white")
    ax.text(410, 380, "S", ha="center", va="center", fontsize=30, color="white")
    rng = np.random.default_rng(3)
    for x in (190, 410):
        for _ in range(18):
            ax.plot([x + rng.uniform(-35, 35)], [rng.uniform(245, 288)], marker="s", ms=6, color="#374151")
    ax.add_patch(Ellipse((300, 110), 440, 120, fc="#E3C58F", ec="none"))
    for _ in range(90):
        ax.plot([rng.uniform(110, 490)], [rng.uniform(70, 150)], marker="o", ms=4, color="#B38B4D")
    for _ in range(14):
        ax.plot([rng.uniform(150, 450)], [rng.uniform(90, 140)], marker="s", ms=5, color="#374151")
    for x in (190, 410):
        ax.add_patch(FancyArrowPatch((x, 165), (x, 235), arrowstyle="-|>", mutation_scale=26, color=ORANYE, lw=4))
    simpan(fig, "ikon-magnet")


def ghs(ax, cx, cy, r):
    ax.add_patch(Polygon([(cx, cy + r), (cx + r, cy), (cx, cy - r), (cx - r, cy)], fc="white", ec="#D62828", lw=14, joinstyle="miter", zorder=3))


def ikon_ghs_api():
    fig, ax = ikon_kanvas(); ghs(ax, 300, 300, 250)
    ax.add_patch(Polygon([(230, 230), (370, 230), (395, 320), (360, 400), (330, 360), (305, 450), (260, 360), (240, 390), (205, 310)], fc="black", zorder=4))
    ax.add_patch(Polygon([(270, 240), (330, 240), (345, 300), (315, 340), (300, 310), (280, 340), (258, 300)], fc="white", zorder=5))
    ax.add_patch(Rectangle((200, 195), 200, 25, fc="black", zorder=4))
    simpan(fig, "ghs-mudah-terbakar")


def ikon_ghs_racun():
    fig, ax = ikon_kanvas(); ghs(ax, 300, 300, 250)
    ax.add_patch(Ellipse((300, 350), 150, 140, fc="black", zorder=4))
    ax.add_patch(Rectangle((255, 270), 90, 40, fc="black", zorder=4))
    for x in (270, 330):
        ax.add_patch(Circle((x, 355), 22, fc="white", zorder=5))
    ax.add_patch(Polygon([(300, 330), (288, 305), (312, 305)], fc="white", zorder=5))
    for a in (35, -35):
        t = math.radians(a)
        dx, dy = 120 * math.cos(t), 120 * math.sin(t)
        ax.plot([300 - dx, 300 + dx], [205 - dy, 205 + dy], color="black", lw=18, solid_capstyle="round", zorder=4)
    simpan(fig, "ghs-beracun")


def ikon_ghs_korosif():
    fig, ax = ikon_kanvas(); ghs(ax, 300, 300, 250)
    for x, ang in ((235, 30), (365, -30)):
        tr = matplotlib.transforms.Affine2D().rotate_deg_around(x, 420, ang) + ax.transData
        ax.add_patch(Rectangle((x - 18, 400), 36, 95, fc="black", zorder=4, transform=tr))
        for k in range(3):
            ax.add_patch(Ellipse((x + (1 if ang < 0 else -1) * 20, 370 - k * 28), 10, 16, fc="black", zorder=4))
    ax.add_patch(Rectangle((170, 260), 110, 40, fc="black", zorder=4))
    for cx in (195, 225, 255):
        ax.add_patch(Circle((cx, 300), 11, fc="white", zorder=5))
    ax.add_patch(Rectangle((320, 260), 110, 40, fc="black", zorder=4))
    ax.add_patch(Polygon([(340, 300), (355, 280), (372, 300), (388, 278), (405, 300)], fc="white", zorder=5))
    ax.add_patch(Rectangle((170, 185), 260, 40, fc="black", zorder=4))
    simpan(fig, "ghs-korosif")


def ikon_ghs_ledak():
    fig, ax = ikon_kanvas(); ghs(ax, 300, 300, 250)
    ax.add_patch(Circle((265, 250), 55, fc="black", zorder=4))
    ax.plot([300, 330], [292, 330], color="black", lw=10, zorder=4)
    rng = np.random.default_rng(7)
    for k in range(9):
        a = math.radians(-30 + k * 25)
        r = 150 + rng.uniform(-10, 30)
        cx, cy = 290 + r * math.cos(a) * .9, 260 + r * math.sin(a) * .9
        pts = [(cx + rng.uniform(-16, 16), cy + rng.uniform(-16, 16)) for _ in range(4)]
        ax.add_patch(Polygon(pts, fc="black", zorder=4))
        ax.plot([290 + 70 * math.cos(a), 290 + (r - 30) * math.cos(a) * .9], [260 + 70 * math.sin(a), 260 + (r - 30) * math.sin(a) * .9],
                color="black", lw=5, zorder=4)
    simpan(fig, "ghs-mudah-meledak")


def ikon_termos():
    fig, ax = ikon_kanvas()
    ax.add_patch(FancyBboxPatch((200, 60), 200, 400, boxstyle="round,pad=0,rounding_size=40", fc="#CBD5E1", ec=NAVY, lw=4))
    ax.add_patch(FancyBboxPatch((225, 85), 150, 350, boxstyle="round,pad=0,rounding_size=30", fc="white", ec="#94A3B8", lw=3, ls="--"))
    ax.add_patch(FancyBboxPatch((245, 105), 110, 310, boxstyle="round,pad=0,rounding_size=22", fc="#E5E7EB", ec="#9CA3AF", lw=6))
    ax.add_patch(Rectangle((252, 112), 96, 240, fc="#E8772E", alpha=.55, ec="none"))
    ax.add_patch(FancyBboxPatch((240, 460), 120, 60, boxstyle="round,pad=0,rounding_size=12", fc=NAVY, ec=NAVY))
    simpan(fig, "ikon-termos")



def gabung_ghs():
    from PIL import Image, ImageDraw, ImageFont
    import matplotlib.font_manager as fm
    font = ImageFont.truetype(fm.findfont(fm.FontProperties(family="DejaVu Sans", weight="bold")), 64)
    item = [("ghs-mudah-terbakar", "Mudah terbakar"), ("ghs-beracun", "Beracun"),
            ("ghs-korosif", "Korosif"), ("ghs-mudah-meledak", "Mudah meledak")]
    W, H = 1400, 1500
    kanv = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(kanv)
    for i, (f, t) in enumerate(item):
        im = Image.open(OUT + f + ".png").convert("RGBA").resize((620, 620))
        x, y = (i % 2) * 700 + 40, (i // 2) * 750
        kanv.alpha_composite(im, (x, y))
        tw = d.textlength(t, font=font)
        d.text((x + 310 - tw / 2, y + 615), t, font=font, fill=(192, 57, 43, 255))
    kanv.save(OUT + "ghs-simbol-bahaya.png")
    print("   ghs-simbol-bahaya")



def percobaan_tanaman():
    fig, ax = kanvas(1200, 620)
    for i, (n, tinggi) in enumerate([(1, 90), (3, 170), (6, 230)]):
        cx = 220 + i * 380
        ax.add_patch(Polygon([(cx - 90, 560), (cx + 90, 560), (cx + 70, 520), (cx - 70, 520)], fc="#94A3B8", ec=NAVY, lw=3))
        ax.plot([cx, cx], [560, 600], color=NAVY, lw=3)
        for k in range(n):
            a = math.radians(-90 + (k - (n - 1) / 2) * 14)
            ax.plot([cx + 40 * math.cos(a), cx + 160 * math.cos(a)], [510 + 40 * math.sin(a), 510 + 160 * math.sin(a)], color="#F7C548", lw=5, alpha=.9)
        ax.add_patch(Polygon([(cx - 70, 80), (cx + 70, 80), (cx + 55, 0), (cx - 55, 0)], fc="#B5651D", ec="#7A3E10", lw=3))
        ax.add_patch(Rectangle((cx - 75, 70), 150, 18, fc="#7A3E10", ec="none"))
        ax.plot([cx, cx], [88, 88 + tinggi], color="#2E8B57", lw=7)
        for j in range(1, 4):
            y = 88 + tinggi * j / 4
            ax.add_patch(Ellipse((cx - 28, y), 50, 22, angle=25, fc="#3E9B6E", ec="none"))
            ax.add_patch(Ellipse((cx + 28, y + 8), 50, 22, angle=-25, fc="#3E9B6E", ec="none"))
    simpan(fig, "percobaan-tanaman")



def ikon_konduksi():
    fig, ax = ikon_kanvas()
    ax.add_patch(FancyBboxPatch((140, 40), 260, 300, boxstyle="round,pad=0,rounding_size=30", fc="#F6E3C8", ec=NAVY, lw=4, zorder=3))
    ax.add_patch(Rectangle((146, 46), 248, 220, fc="#C67C3A", ec="none", alpha=.85, zorder=4))
    ax.add_patch(Arc((400, 200), 90, 120, theta1=-90, theta2=90, color=NAVY, lw=8, zorder=3))
    tr = matplotlib.transforms.Affine2D().rotate_deg_around(300, 200, -25) + ax.transData
    ax.add_patch(Rectangle((290, 120), 22, 430, fc="#B0BEC5", ec=NAVY, lw=3, zorder=5, transform=tr))
    for k, c in enumerate(["#C0392B", "#E8772E", "#F7C548"]):
        ax.add_patch(FancyArrowPatch((340 + k * 45, 330 + k * 90), (360 + k * 45, 375 + k * 90), arrowstyle="-|>", mutation_scale=30, color=c, lw=6, zorder=6))
    for x0 in (190, 250):
        t = np.linspace(0, 1, 40)
        ax.plot(x0 + 12 * np.sin(t * 4 * math.pi), 350 + 90 * t, color="#94A3B8", lw=4)
    simpan(fig, "ikon-konduksi")


def ikon_konveksi():
    fig, ax = ikon_kanvas()
    ax.add_patch(Rectangle((110, 130), 380, 300, fc="#D6EEF8", ec=NAVY, lw=5, zorder=3))
    ax.plot([80, 520], [430, 430], color=NAVY, lw=8, zorder=4)
    for cx in (210, 390):
        d = 1 if cx < 300 else -1
        ax.add_patch(FancyArrowPatch((cx + d * 60, 170), (cx + d * 60, 370), arrowstyle="-|>", mutation_scale=30, color=MERAH, lw=6, zorder=5))
        ax.add_patch(FancyArrowPatch((cx + d * 40, 390), (cx - d * 50, 390), arrowstyle="-|>", mutation_scale=30, color=ORANYE, lw=6, connectionstyle=f"arc3,rad={.4*d}", zorder=5))
        ax.add_patch(FancyArrowPatch((cx - d * 60, 370), (cx - d * 60, 170), arrowstyle="-|>", mutation_scale=30, color=BIRU, lw=6, zorder=5))
    for x in (200, 300, 400):
        api(ax, x, 20, 50)
    simpan(fig, "ikon-konveksi")


def ikon_radiasi():
    fig, ax = ikon_kanvas()
    ax.add_patch(Circle((140, 440), 90, fc="#F7C548", ec="#E8772E", lw=4))
    for k in range(10):
        a = k * math.pi / 5
        ax.plot([140 + 105 * math.cos(a), 140 + 130 * math.cos(a)], [440 + 105 * math.sin(a), 440 + 130 * math.sin(a)], color="#F7C548", lw=7)
    for off in (-50, 0, 50):
        t = np.linspace(0, 1, 120)
        x = 240 + 220 * t; y = 360 - 200 * t + off
        nx, ny = 200 / 297, 220 / 297
        ax.plot(x + 14 * np.sin(t * 10 * math.pi) * nx, y + 14 * np.sin(t * 10 * math.pi) * ny, color=MERAH, lw=4)
        ax.add_patch(FancyArrowPatch((x[-6], y[-6]), (x[-1] + 10, y[-1] - 10), arrowstyle="-|>", mutation_scale=28, color=MERAH, lw=4))
    ax.add_patch(Circle((500, 110), 85, fc="#4A90D9", ec=NAVY, lw=4))
    ax.add_patch(Ellipse((480, 130), 70, 45, fc="#3E9B6E", ec="none"))
    ax.add_patch(Ellipse((525, 75), 50, 30, fc="#3E9B6E", ec="none"))
    ax.text(330, 520, "tanpa zat perantara", ha="center", fontsize=17, color=NAVY)
    simpan(fig, "ikon-radiasi")



def ikon_mistar():
    fig, ax = kanvas(1200, 300)
    ax.add_patch(FancyBboxPatch((40, 60), 1120, 180, boxstyle="round,pad=0,rounding_size=14", fc="#F7DC6F", ec=NAVY, lw=4))
    for i in range(0, 101):
        x = 80 + i * 10.4
        L = 70 if i % 10 == 0 else (45 if i % 5 == 0 else 28)
        ax.plot([x, x], [240, 240 - L], color=NAVY, lw=2.5 if i % 10 == 0 else 1.5)
        if i % 10 == 0:
            ax.text(x, 130, str(i // 10), ha="center", fontsize=22, color=NAVY)
    ax.text(1120, 90, "cm", ha="right", fontsize=20, color=ABU)
    simpan(fig, "ikon-mistar")


def ikon_neraca():
    fig, ax = ikon_kanvas()
    ax.add_patch(Rectangle((60, 60), 480, 60, fc="#94A3B8", ec=NAVY, lw=4))
    ax.add_patch(Rectangle((90, 120), 40, 120, fc="#CBD5E1", ec=NAVY, lw=3))
    ax.add_patch(Ellipse((110, 260), 180, 30, fc="#E5E7EB", ec=NAVY, lw=4))
    ax.add_patch(Rectangle((80, 268), 60, 50, fc=ORANYE, ec=NAVY, lw=3))
    for k, y in enumerate((150, 230, 310)):
        ax.add_patch(Rectangle((180, y), 340, 22, fc="#E5E7EB", ec=NAVY, lw=3))
        ax.add_patch(Rectangle((230 + k * 90, y + 22), 22, 34, fc=MERAH, ec=NAVY, lw=2))
    ax.add_patch(Rectangle((500, 120), 30, 240, fc="#CBD5E1", ec=NAVY, lw=3))
    ax.plot([520, 560], [250, 250], color=MERAH, lw=4)
    simpan(fig, "ikon-neraca")


def ikon_stopwatch():
    fig, ax = ikon_kanvas()
    ax.add_patch(Rectangle((270, 470), 60, 50, fc=NAVY))
    ax.add_patch(Rectangle((240, 515), 120, 30, fc=NAVY))
    ax.add_patch(Circle((300, 270), 200, fc="white", ec=NAVY, lw=14))
    for k in range(12):
        a = math.radians(90 - k * 30)
        ax.plot([300 + 160 * math.cos(a), 300 + 185 * math.cos(a)], [270 + 160 * math.sin(a), 270 + 185 * math.sin(a)], color=NAVY, lw=6)
    ax.add_patch(Wedge((300, 270), 150, 30, 90, fc="#F5B7B1", ec="none"))
    ax.plot([300, 300 + 150 * math.cos(math.radians(30))], [270, 270 + 150 * math.sin(math.radians(30))], color=MERAH, lw=8)
    ax.add_patch(Circle((300, 270), 16, fc=NAVY))
    simpan(fig, "ikon-stopwatch")


def ikon_termometer():
    fig, ax = ikon_kanvas()
    ax.add_patch(FancyBboxPatch((265, 120), 70, 430, boxstyle="round,pad=0,rounding_size=35", fc="white", ec=NAVY, lw=6))
    ax.add_patch(Circle((300, 100), 70, fc=MERAH, ec=NAVY, lw=6))
    ax.add_patch(Rectangle((285, 110), 30, 270, fc=MERAH))
    for k in range(8):
        y = 180 + k * 45
        ax.plot([340, 370 if k % 2 else 390], [y, y], color=NAVY, lw=5)
    simpan(fig, "ikon-termometer")


def ikon_gelas_ukur():
    fig, ax = ikon_kanvas()
    ax.add_patch(Rectangle((200, 50), 200, 30, fc=NAVY))
    ax.add_patch(Rectangle((230, 80), 140, 470, fc="#EAF4FB", ec=NAVY, lw=6))
    ax.add_patch(Rectangle((236, 86), 128, 300, fc="#9ED3F0", ec="none"))
    ax.add_patch(Polygon([(260, 110), (340, 120), (330, 190), (270, 200)], fc="#7F8C8D", ec=NAVY, lw=3))
    for k in range(9):
        y = 130 + k * 45
        ax.plot([230, 270 if k % 2 else 290], [y, y], color=NAVY, lw=4)
    ax.add_patch(Polygon([(370, 550), (410, 560), (370, 530)], fc="#EAF4FB", ec=NAVY, lw=4))
    simpan(fig, "ikon-gelas-ukur")



def ikon_rel():
    fig, ax = kanvas(1200, 500)
    for x in range(60, 1160, 110):
        ax.add_patch(Rectangle((x, 60), 60, 380, fc="#A0522D", ec="#6B3A1E", lw=3))
    for y in (150, 330):
        ax.add_patch(Rectangle((20, y), 560, 40, fc="#9CA3AF", ec=NAVY, lw=4))
        ax.add_patch(Rectangle((620, y), 560, 40, fc="#9CA3AF", ec=NAVY, lw=4))
    ax.add_patch(Circle((600, 260), 150, fill=False, ec=ORANYE, lw=8))
    ax.text(600, 455, "celah", ha="center", fontsize=34, color=ORANYE)
    simpan(fig, "ikon-rel")


def ikon_kapal():
    fig, ax = kanvas(1000, 600)
    ax.add_patch(Polygon([(120, 300), (880, 300), (780, 140), (220, 140)], fc=MERAH, ec=NAVY, lw=5, zorder=3))
    ax.add_patch(Rectangle((300, 300), 360, 110, fc="white", ec=NAVY, lw=5, zorder=3))
    for x in (340, 430, 520, 610):
        ax.add_patch(Circle((x, 355), 18, fc="#9ED3F0", ec=NAVY, lw=3, zorder=4))
    ax.add_patch(Rectangle((560, 410), 60, 100, fc=NAVY, zorder=3))
    ax.add_patch(Rectangle((0, 0), 1000, 210, fc="#9ED3F0", alpha=.8, ec="none", zorder=5))
    t = np.linspace(0, 1000, 200)
    ax.plot(t, 210 + 12 * np.sin(t / 40), color=BIRU, lw=5, zorder=6)
    simpan(fig, "ikon-kapal")



def ikon_emas():
    fig, ax = ikon_kanvas()
    for (x, y) in ((110, 150), (310, 150), (210, 300)):
        ax.add_patch(Polygon([(x, y), (x + 180, y), (x + 150, y + 140), (x + 30, y + 140)],
                             fc="#F4C430", ec="#B8860B", lw=6, zorder=3))
        ax.add_patch(Polygon([(x + 40, y + 120), (x + 80, y + 120), (x + 60, y + 40)], fc="#FFE89A", ec="none", zorder=4))
    ax.text(300, 520, "Au", ha="center", va="center", fontsize=60, color="#B8860B")
    simpan(fig, "ikon-emas")


def ikon_tetes_air():
    fig, ax = ikon_kanvas()
    t = np.linspace(0, 2 * np.pi, 300)
    x = 300 + 170 * np.sin(t) * (1 - np.cos(t)) / 2 * 1.6
    y = 260 + 230 * np.cos(t) * 0.9
    ax.add_patch(Polygon(np.c_[x, y], fc="#9ED3F0", ec=BIRU, lw=7, zorder=3))
    ax.text(300, 200, "H₂O", ha="center", va="center", fontsize=58, color=NAVY, zorder=4)
    simpan(fig, "ikon-tetes-air")


def gelas_minum(ax, isi, partikel=None):
    ax.add_patch(Polygon([(160, 60), (440, 60), (480, 520), (120, 520)], fc="white", ec=NAVY, lw=7, zorder=2))
    ax.add_patch(Polygon([(166, 66), (434, 66), (464, 380), (136, 380)], fc=isi, ec="none", zorder=3))
    if partikel:
        rng = np.random.default_rng(3)
        for _ in range(26):
            px, py = rng.uniform(190, 410), rng.uniform(80, 160)
            ax.add_patch(Circle((px, py), rng.uniform(10, 20), fc=partikel, ec="none", zorder=4))
        for _ in range(10):
            px, py = rng.uniform(180, 430), rng.uniform(180, 350)
            ax.add_patch(Circle((px, py), rng.uniform(6, 12), fc=partikel, ec="none", zorder=4))


def ikon_sirup():
    fig, ax = ikon_kanvas()
    gelas_minum(ax, "#F28CA8")
    simpan(fig, "ikon-sirup")


def ikon_lumpur():
    fig, ax = ikon_kanvas()
    gelas_minum(ax, "#D9C7A3", partikel="#7A5230")
    simpan(fig, "ikon-lumpur")


def ikon_es_mencair():
    fig, ax = ikon_kanvas()
    ax.add_patch(Ellipse((300, 110), 460, 90, fc="#9ED3F0", ec=BIRU, lw=5, zorder=2))
    ax.add_patch(FancyBboxPatch((180, 150), 240, 240, boxstyle="round,pad=0,rounding_size=40",
                                fc="#DFF3FC", ec=BIRU, lw=7, zorder=3))
    ax.plot([220, 280], [340, 340], color="white", lw=14, solid_capstyle="round", zorder=4)
    for x, y in ((150, 230), (455, 260), (430, 170)):
        ax.add_patch(Ellipse((x, y), 34, 54, fc="#9ED3F0", ec=BIRU, lw=4, zorder=4))
    ax.text(300, 500, "es → air", ha="center", fontsize=48, color=NAVY)
    simpan(fig, "ikon-es-mencair")


def ikon_besi_berkarat():
    fig, ax = ikon_kanvas()
    ax.add_patch(Rectangle((60, 200), 480, 140, fc="#9CA3AF", ec=NAVY, lw=7, zorder=3))
    rng = np.random.default_rng(5)
    for _ in range(20):
        x, y = rng.uniform(260, 520), rng.uniform(215, 325)
        ax.add_patch(Ellipse((x, y), rng.uniform(30, 70), rng.uniform(20, 45), fc=rng.choice(["#A0522D", "#C2692E", "#8B4513"]), ec="none", zorder=4))
    for x in (100, 180):
        ax.add_patch(Circle((x, 270), 14, fc="#E5E7EB", ec=NAVY, lw=3, zorder=4))
    ax.text(300, 480, "karat (zat baru)", ha="center", fontsize=40, color="#A0522D")
    simpan(fig, "ikon-besi-berkarat")



def ikon_lup():
    fig, ax = ikon_kanvas()
    ax.add_patch(FancyBboxPatch((90, 120), 300, 380, boxstyle="round,pad=0,rounding_size=20", fc="white", ec=NAVY, lw=6, zorder=2))
    for y in (430, 380, 330, 280):
        ax.plot([130, 350], [y, y], color=ABU, lw=8, solid_capstyle="round", zorder=3)
    ax.add_patch(Circle((360, 260), 110, fc="#DFF3FC", ec=NAVY, lw=12, alpha=.95, zorder=4))
    ax.plot([440, 540], [180, 80], color=NAVY, lw=30, solid_capstyle="round", zorder=4)
    simpan(fig, "ikon-lup")


def ikon_catatan():
    fig, ax = ikon_kanvas()
    ax.add_patch(FancyBboxPatch((120, 60), 360, 460, boxstyle="round,pad=0,rounding_size=24", fc="#FFF4D6", ec=NAVY, lw=6, zorder=2))
    ax.add_patch(FancyBboxPatch((220, 490), 160, 60, boxstyle="round,pad=0,rounding_size=14", fc=ABU, ec=NAVY, lw=5, zorder=3))
    for i, t in enumerate(("m = 2 kg", "c = 4.200", "ΔT = 50 °C")):
        ax.text(160, 400 - i * 100, t, fontsize=30, color=TEKS, va="center", zorder=4)
    simpan(fig, "ikon-catatan")


def ikon_rumus():
    fig, ax = ikon_kanvas()
    ax.add_patch(FancyBboxPatch((70, 150), 460, 300, boxstyle="round,pad=0,rounding_size=30", fc="#E8F0FE", ec=BIRU, lw=7, zorder=2))
    ax.text(300, 300, "Q = mcΔT", ha="center", va="center", fontsize=52, color=NAVY, zorder=3)
    simpan(fig, "ikon-rumus")


def ikon_kalkulator():
    fig, ax = ikon_kanvas()
    ax.add_patch(FancyBboxPatch((140, 50), 320, 500, boxstyle="round,pad=0,rounding_size=30", fc=NAVY, ec=NAVY, lw=4, zorder=2))
    ax.add_patch(Rectangle((175, 410), 250, 100, fc="#C8F2D8", ec="none", zorder=3))
    ax.text(410, 460, "420.000", ha="right", va="center", fontsize=26, color=TEKS, zorder=4)
    for r in range(4):
        for c in range(3):
            warna = ORANYE if (r, c) == (0, 2) else "#E5E7EB"
            ax.add_patch(FancyBboxPatch((180 + c * 85, 85 + r * 75), 65, 55, boxstyle="round,pad=0,rounding_size=10",
                                        fc=warna, ec="none", zorder=3))
    simpan(fig, "ikon-kalkulator")


def ikon_satuan():
    fig, ax = ikon_kanvas()
    ax.add_patch(Polygon([(80, 300), (180, 420), (520, 420), (520, 180), (180, 180)], fc=HIJAU, ec=NAVY, lw=6, zorder=2))
    ax.add_patch(Circle((180, 300), 24, fc="white", ec=NAVY, lw=4, zorder=3))
    ax.text(360, 300, "kg/m³", ha="center", va="center", fontsize=50, color="white", zorder=3)
    simpan(fig, "ikon-satuan")


if __name__ == "__main__":
    for f in (latar_sampul, latar_penutup, latar_isi, jangka_sorong, jangka_sorong_utuh, mikrometer, mikrometer_utuh,
              partikel, segitiga_wujud, termometer, grafik_kalor, akuarium, tabung_lapisan, pemuaian_batang, bimetal,
              angin, tangga_satuan, ikon_filtrasi, ikon_evaporasi, ikon_distilasi, ikon_kromatografi,
              ikon_sublimasi, ikon_magnet, ikon_ghs_api, ikon_ghs_racun, ikon_ghs_korosif, ikon_ghs_ledak, ikon_termos, gabung_ghs, percobaan_tanaman,
              ikon_konduksi, ikon_konveksi, ikon_radiasi,
              ikon_mistar, ikon_neraca, ikon_stopwatch, ikon_termometer, ikon_gelas_ukur, ikon_rel, ikon_kapal, ikon_emas, ikon_tetes_air,
              ikon_sirup, ikon_lumpur, ikon_es_mencair, ikon_besi_berkarat,
              ikon_lup, ikon_catatan, ikon_rumus, ikon_kalkulator, ikon_satuan):
        f()
