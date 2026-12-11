# Builds publications-native.css from publications-native.src.css (fills in the torn-edge SVG data URIs).
import os
HERE = os.path.dirname(os.path.abspath(__file__))
P = "M0,70 L0,30 C40,26 70,34 110,29 C150,24 175,31 215,27 C260,22 290,30 330,33 C370,36 395,25 440,24 C480,23 505,31 545,30 C590,29 610,21 655,22 C700,23 720,32 765,31 C805,30 830,24 870,25 C915,26 940,35 985,32 C1025,29 1045,22 1090,23 C1130,24 1160,31 1200,30 C1240,29 1265,21 1305,24 C1345,27 1370,33 1405,29 C1420,27 1432,26 1440,27 L1440,70 Z"
def wave(color, flip):
    t = " transform='matrix(1 0 0 -1 0 70)'" if flip else ''
    return 'url("data:image/svg+xml,%%3Csvg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 1440 70\' preserveAspectRatio=\'none\'%%3E%%3Cpath%s d=\'%s\' fill=\'%%23%s\'/%%3E%%3C/svg%%3E")' % (t, P, color)
V = {'--pb-wb-w': wave('FFFFFF', 0), '--pb-wb-g': wave('F4F5F2', 0), '--pb-wt-g': wave('F4F5F2', 1)}
src = open(os.path.join(HERE, 'publications-native.src.css'), encoding='utf8').read()
open(os.path.join(HERE, 'publications-native.css'), 'w', encoding='utf8').write(src.replace('/*WAVES*/', ';\n  '.join('%s:%s' % kv for kv in V.items())))
