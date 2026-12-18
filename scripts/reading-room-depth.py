"""Rebuild Shot 01's inverse-depth matte from observed source-plate landmarks.

This is an auxiliary camera mask, not a generated scene or an alteration to
the 1672x941 color photograph. Coordinates are locked to the released plate.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

W,H=1672,941
path=Path("experiences/reading-room/study-depth.png")
plate=Path("site/media/home-reading-plate-r7.webp")
assert Image.open(plate).size==(W,H)
depth=Image.new("L",(W,H),57)
d=ImageDraw.Draw(depth)
# Window is the far surface; the darker shelving is a second plane.
d.polygon([(932,0),(1671,0),(1671,710),(980,756),(931,634)],fill=42)
d.polygon([(0,0),(655,0),(686,380),(572,636),(474,813),(0,835)],fill=69)
# Chair and reader together. The face, book and the body's visible boundary
# share a single intermediate depth rather than an exaggerated cutout.
d.polygon([(480,939),(508,646),(568,609),(627,612),(641,555),(631,524),
           (654,481),(719,464),(766,481),(793,522),(789,563),(774,601),
           (789,632),(847,610),(907,627),(944,643),(979,634),(1024,657),
           (1058,703),(1095,751),(1065,835),(1006,899),(762,940)],fill=111)
# Inset across the table lip, product glass, candle and moss bowl: keep the
# contact band shared so the still life does not float during the short move.
d.polygon([(779,826),(818,801),(1019,785),(1183,779),(1671,789),(1671,940),(763,940)],fill=188)
d.polygon([(772,893),(1670,878),(1671,940),(765,940)],fill=218)
d.polygon([(907,768),(905,737),(938,728),(972,724),(997,711),(1044,725),(1079,735),
           (1120,743),(1124,773),(1103,791),(963,795),(923,788)],fill=188)
d.polygon([(1110,275),(1131,260),(1194,255),(1247,259),(1272,254),
           (1277,273),(1258,280),(1259,309),(1269,325),(1278,340),
           (1280,397),(1264,413),(1283,424),(1309,439),(1332,469),(1344,521),
           (1345,699),(1342,760),(1340,784),(1327,802),(1141,809),
           (1120,790),(1112,753),(1110,540),(1119,480),(1130,451),
           (1156,432),(1178,414),(1169,399),(1170,341),(1179,329),
           (1194,322),(1198,281),(1150,279),(1121,285)],fill=188)
d.polygon([(1453,639),(1466,629),(1618,628),(1627,644),(1628,788),
           (1617,805),(1462,805),(1450,788)],fill=188)
d.polygon([(1325,544),(1671,527),(1671,778),(1330,783)],fill=143)
# The plant very close to the lens remains the nearest visual anchor.
d.polygon([(0,542),(34,534),(73,557),(94,610),(131,630),(154,661),
           (128,714),(183,746),(225,751),(264,784),(306,826),
           (331,867),(410,906),(400,940),(0,940)],fill=229)
# Low-frequency feathering only across matte boundaries to avoid jagged
# disocclusions. The photo itself is never altered or filtered.
depth.filter(ImageFilter.GaussianBlur(16)).resize((836,471),Image.Resampling.LANCZOS).save(path,optimize=True)
