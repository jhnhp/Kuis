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


if __name__ == "__main__":
    for f in (latar_sampul, latar_penutup, latar_isi, jangka_sorong, jangka_sorong_utuh, mikrometer, mikrometer_utuh,
              partikel, segitiga_wujud, termometer, grafik_kalor, akuarium, tabung_lapisan, pemuaian_batang, bimetal,
              angin, tangga_satuan):
        f()
