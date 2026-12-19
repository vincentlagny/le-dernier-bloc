"""Schémas locaux, unités arbitraires, y vers le bas. Chaque lettre désigne
un sommet partagé. Les mots décrivent les contours dans le sens horaire.
Repères visuels : E. Pumaccahua Rocca, UNSAAC (2018), fig. 14 à 23.
Les terminaisons masquées et les limites extérieures sont des hypothèses.
"""
panels = []

def panel(label, zone, rows, faces):
    vertices = {}
    for letters, coords in rows:
        assert len(letters)*2 == len(coords) and not vertices.keys() & set(letters)
        vertices.update(zip(letters,zip(coords[::2],coords[1::2])))
    polygons = {i:[vertices[v] for v in face] for i,face in enumerate(faces.split(),1)}
    assert set(vertices)==set(''.join(faces.split()))
    panels.append((dict(label=label, zone=zone, figure=14+len(panels)),polygons))

panel('I · Tronçon 3','Face B, à gauche, deux rangs sous les petites pierres.',[
 ('abcdefghi',[30,178, 45,155, 98,166, 112,178, 149,169, 205,184, 232,185, 237,153, 318,157]),
 ('jklmnopqr',[29,230, 83,230, 118,234, 123,250, 146,250, 153,245, 204,243, 224,254, 250,232]),
 ('stuvwxy',[311,235, 27,285, 114,285, 142,285, 222,284, 304,283, 254,185])
], 'abckj cdlk denml efpon fgyrqp ghiy yisr jklut lmnvu nopqwv qrsxw')
panel('I · Tronçon 8','Face B, à droite du raccord, du soubassement au rang en V.',[
 ('abcdefghi',[395,122, 418,104, 456,120, 497,107, 548,121, 590,115, 633,112, 647,135, 705,139]),
 ('jklmnopqr',[398,156, 455,161, 491,168, 548,164, 594,178, 627,166, 638,206, 692,201, 714,200]),
 ('stuvwxyzA',[403,235, 468,239, 498,240, 560,242, 595,241, 638,239, 400,271, 470,270, 558,270]),
 ('BCD',[632,268, 714,263, 714,170])
], 'abckj cdelk efghonml hiDrqpo jkluts lmnwvu nopxw pqrCBx stzy tuvAz vwxBA')
panel('I · Tronçon 16','Partie gauche, grands blocs au sol et pierres qui les surmontent.',[
 ('abcdefghi',[44,118, 68,117, 92,86, 128,81, 148,74, 190,74, 187,137, 219,133, 220,111]),
 ('jklmnopq',[257,111, 270,63, 337,58, 342,78, 404,84, 451,84, 445,148, 437,154]),
 ('rstuvwxyzA',[24,185, 54,185, 65,163, 96,159, 126,155, 177,154, 204,180, 254,164, 283,165, 342,147]),
 ('BCDEF',[3,297, 103,300, 204,300, 285,296, 453,286])
], 'abtsr bcdvut defgwv ghijyxw jklmAzy mnopqA rstuCB uvwxDC xyzED zAqFE')
panel('II · Tronçon 2','Face B, au centre, au-dessus du petit bloc en forme de coin.',[
 ('abcdefghi',[337,150, 400,144, 405,102, 438,100, 445,146, 468,135, 470,74, 527,87, 532,132]),
 ('jklmnopqr',[550,144, 568,128, 592,128, 621,125, 624,102, 670,102, 667,180, 661,177, 601,180]),
 ('stuvwxyzA',[578,193, 553,180, 538,183, 534,209, 453,212, 416,215, 411,163, 342,223, 410,232]),
 ('BCDEF',[463,232, 538,230, 587,229, 656,226, 340,234])
], 'abyxz bcdey fghi yefijtuvwx jklrst lmnopqr zxAF xwBA wvCB utsDCv srqED')
panel('II · Tronçon 17','Face B, au centre, pointe descendante et joints en pente.',[
 ('abcdefghij',[283,162, 354,161, 376,157, 434,166, 459,168, 485,178, 507,180, 548,171, 580,186, 598,170]),
 ('klmnopqr',[641,174, 640,216, 582,217, 526,230, 521,229, 480,218, 449,213, 430,210]),
 ('stuvwxyzA',[399,215, 354,203, 319,199, 282,195, 266,229, 317,233, 329,242, 372,253, 399,251]),
 ('BCDEFGHI',[441,258, 463,268, 513,279, 530,258, 567,264, 570,221, 660,266, 657,219])
], 'abtuv bcdrst defpqr fgop ghimGno ijklm vuxw utsAzyx srqBA qponEDCB nGFE GmlIHF')
panel('II · Tronçon 18','Face B, au centre, grande pointe tournée vers la droite.',[
 ('abcdefghi',[179,165, 201,162, 201,139, 227,141, 241,119, 281,120, 278,132, 324,142, 372,151]),
 ('jklmnopqr',[394,171, 404,149, 453,160, 452,202, 436,204, 411,191, 408,242, 315,238, 290,236]),
 ('stuvwxyzA',[242,226, 224,221, 216,203, 178,203, 226,180, 254,183, 268,182, 315,181, 143,206]),
 ('BCDEFGHIJ',[133,259, 221,265, 221,294, 294,297, 328,285, 340,240, 372,242, 373,286, 430,250])
], 'abcdwuv defgyxw ghzy hijopHGqz ikj jklmno wxstu xyzqrs AvutCB tsrEDC rqGFE GHpIF onJp')
panel('II · Tronçon 19','Face B, à gauche, joint en escalier sous le sommet marqué de rouge.',[
 ('abcdefghi',[52,124, 73,133, 87,86, 122,86, 117,142, 143,117, 179,118, 173,146, 156,169]),
 ('jklmnopq',[126,161, 233,112, 225,151, 223,206, 184,205, 153,199, 148,213, 123,210]),
 ('rstuvwxyzA',[98,206, 69,198, 62,193, 35,186, 24,235, 63,247, 96,250, 125,256, 169,262, 239,269]),
 ('BCDE',[246,214, 137,213, 121,116, 188,99])
], 'abtu bcdDe Dfe efghij gEklh hlmnoi iopCqj bejqrst utswv srxw rqCyx Cponzy nmBAz')
panel('III · Tronçon 11','Premier plan, à gauche des étais. Vue très oblique, contours particulièrement incertains.',[
 ('abcdefghi',[105,218, 136,208, 168,207, 165,151, 199,139, 227,148, 241,202, 226,218, 205,227]),
 ('jklmnopqr',[184,232, 182,269, 151,273, 115,274, 100,281, 126,366, 159,368, 190,353, 210,362]),
 ('stuvwxy',[236,315, 228,266, 235,261, 251,315, 244,207, 264,306, 240,318])
], 'abcjklm cdeij efghi nmlkpo kjitsrqp ihut hgwxvu tuvys')
panel('III · Tronçon 14','À droite de l’escalier, grand bloc à épaulement et pierres voisines.',[
 ('abcdefghi',[724,143, 737,94, 793,92, 793,141, 780,142, 827,145, 828,209, 808,211, 778,192]),
 ('jklmnopqr',[778,185, 742,186, 722,209, 751,282, 810,278, 821,281, 844,271, 844,258, 844,192]),
 ('stuvwxyzA',[844,141, 901,141, 916,189, 880,191, 886,246, 880,259, 875,259, 884,315, 925,310]),
 ('BCDEF',[920,246, 820,332, 818,344, 760,350, 842,211])
], 'abcde aejkl edfghij lkjihnm hgFqpon stuvr rvwxyq vuBw wBAzyx mnoCDE opqyzC')
panel('III · Tronçon 15','Face A, moitié droite, long joint oblique au pied du mur.',[
 ('abcdefghi',[928,110, 978,98, 992,98, 1033,93, 1035,117, 1079,118, 1117,128, 1118,96, 1152,96]),
 ('jklmnopqr',[1166,169, 1123,171, 1076,179, 1057,181, 1030,184, 1029,135, 994,144, 982,147, 942,158]),
 ('stuvwxyzA',[935,157, 948,195, 975,193, 983,192, 1008,188, 1057,209, 1094,229, 1135,229, 1167,226]),
 ('BCDEFGHI',[1173,171, 1133,280, 1072,251, 1074,230, 1029,217, 1012,218, 983,221, 1005,188])
], 'abcpqrs cdeop oeflmn fgkl ghijk rqvut qponwIv vIGH IwnmxFG mlyEx lkjBAzy EyzCD')

# Positions des numéros dans les pierres étroites.
for meta, _ in panels:
    meta['labels'] = {
        17:{7:[404,224]}, 19:{5:[391,158]}, 20:{3:[127,123]},
        21:{6:[219,232],8:[242,310]}
    }.get(meta['figure'],{})
