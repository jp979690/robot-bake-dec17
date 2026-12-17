import zlib, struct, math, random, os
# Revision: composition re-checked at 1024x1024 before submission.
W = H = 1024
buf = bytearray(W * H * 3)
def setpx(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3; buf[i:i+3] = bytes(c)
def rect(x, y, w, h, c):
    x, y = int(x), int(y)
    for yy in range(max(0, y), min(H, y + int(h))):
        i = (yy * W + max(0, x)) * 3
        n = min(W, x + int(w)) - max(0, x)
        if n > 0: buf[i:i+n*3] = bytes(c) * n
def ell(cx, cy, rx, ry, c):
    for yy in range(int(cy-ry), int(cy+ry)+1):
        if 0 <= yy < H:
            t = (yy-cy)/ry
            if abs(t) <= 1:
                dx = rx * math.sqrt(1-t*t)
                rect(cx-dx, yy, 2*dx, 1, c)
def circ(cx, cy, r, c): ell(cx, cy, r, r, c)
def rrect(x, y, w, h, r, c):
    for yy in range(int(y), int(y+h)):
        for xx in range(int(x), int(x+w)):
            qx = max(x+r-xx, 0, xx-(x+w-r)); qy = max(y+r-yy, 0, yy-(y+h-r))
            if qx*qx+qy*qy <= r*r: setpx(xx, yy, c)
def poly(pts, c):
    ys = [p[1] for p in pts]
    for yy in range(int(min(ys)), int(max(ys))+1):
        xs = []
        for i in range(len(pts)):
            x1, y1 = pts[i]; x2, y2 = pts[(i+1) % len(pts)]
            if (y1 <= yy < y2) or (y2 <= yy < y1):
                xs.append(x1 + (yy-y1)*(x2-x1)/(y2-y1))
        xs.sort()
        for i in range(0, len(xs)-1, 2): rect(xs[i], yy, xs[i+1]-xs[i], 1, c)
def line(x1, y1, x2, y2, w, c):
    steps = max(1, int(math.hypot(x2-x1, y2-y1)))
    for i in range(steps+1):
        t = i/steps; circ(x1+(x2-x1)*t, y1+(y2-y1)*t, w/2, c)
def arc(cx, cy, rx, ry, a0, a1, w, c):
    steps = 90
    prev = None
    for i in range(steps+1):
        a = math.radians(a0 + (a1-a0)*i/steps)
        p = (cx+rx*math.cos(a), cy+ry*math.sin(a))
        if prev: line(prev[0], prev[1], p[0], p[1], w, c)
        prev = p
def save(path):
    raw = b''.join(b'\x00' + bytes(buf[y*W*3:(y+1)*W*3]) for y in range(H))
    def chunk(t, d): return struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t+d) & 0xffffffff)
    png = b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', W, H, 8, 2, 0, 0, 0))
    png += chunk(b'IDAT', zlib.compress(raw, 9)) + chunk(b'IEND', b'')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'wb').write(png)

INK=(74,44,32); CREAM=(255,243,214); WALL=(250,214,160); TEAL=(43,150,150)
DTEAL=(24,105,112); GOLD=(222,145,55); BROWN=(160,92,38); WHITE=(255,252,244)
PINK=(244,150,140); RED=(205,72,58); WOOD=(154,94,52); DWOOD=(110,64,36)

# warm kitchen wall, tiles, floor
rect(0,0,W,H,WALL)
for x in range(0,W,128): rect(x,0,4,700,(240,192,130))
for y in range(0,700,128): rect(0,y,W,4,(240,192,130))
rect(0,700,W,324,(196,124,72))
for x in range(-200,W,170): line(x,1024,x+220,700,5,(172,102,58))
# window with morning sun (left)
rrect(48,58,252,300,28,INK); rrect(66,76,216,264,20,(255,226,150))
circ(150,160,52,(255,178,64)); circ(150,160,38,(255,205,92))
ell(225,150,58,30,WHITE); ell(120,262,80,34,(250,190,120)); ell(235,285,62,28,(235,160,95))
rect(166,76,10,264,INK); rect(66,200,216,10,INK)
# bunting
line(330,52,990,40,5,INK)
for i,col in enumerate([RED,TEAL,GOLD,PINK,(120,175,90),RED,TEAL]):
    x=360+i*92; y=54+int(14*math.sin(i))
    poly([(x,y),(x+58,y-2),(x+29,y+62)],col)
# shelf with jars (right)
rect(742,238,250,18,DWOOD); rect(760,256,14,42,DWOOD); rect(950,256,14,42,DWOOD)
for x,col,h in [(765,RED,74),(835,TEAL,92),(910,GOLD,66)]:
    rrect(x,238-h,56,h,12,col); rect(x+6,238-h-14,44,16,INK); ell(x+28,238-h//2,15,20,CREAM)
# oven hint (right)
rrect(770,470,220,300,26,INK); rrect(788,488,184,282,20,(105,86,82))
rrect(806,560,148,140,60,(60,42,40)); ell(880,640,58,44,(255,130,45)); ell(880,652,38,28,(255,190,80))
for x in (820,880,940): circ(x,522,15,CREAM); circ(x,522,6,INK)
rect(806,716,148,12,CREAM)
# counter table
rect(0,828,W,196,WOOD); rect(0,828,W,22,(190,122,70))
for y in (880,940,995): rect(0,y,W,5,DWOOD)
# flour sack (left on counter)
poly([(72,828),(92,700),(190,700),(214,828)],CREAM); poly([(92,700),(190,700),(180,742),(102,742)],(232,205,165))
ell(141,690,52,20,WHITE); circ(141,782,34,(240,214,170)); ell(141,782,20,14,GOLD)
# mixing bowl + spoon (left)
poly([(228,790),(368,790),(338,852),(258,852)],RED); ell(298,790,72,20,(255,220,190)); ell(298,788,52,13,WHITE)
line(330,782,392,706,13,DWOOD); ell(398,700,17,24,DWOOD)
# rolling pin (right)
line(700,880,900,852,34,(222,170,105)); line(664,886,706,880,16,DWOOD); line(896,853,940,846,16,DWOOD)

# --- robot: arms first (raised, holding loaf above head) ---
line(408,640,330,392,54,INK); line(408,640,330,392,40,TEAL)
line(616,640,700,382,54,INK); line(616,640,700,382,40,TEAL)
# legs / feet behind counter
rrect(430,760,58,84,20,DTEAL); rrect(536,760,58,84,20,DTEAL)
ell(452,856,56,24,RED); ell(572,856,56,24,RED)
# body
rrect(382,560,260,250,64,INK); rrect(394,572,236,226,56,TEAL)
ell(512,610,86,34,(90,190,180))
# apron
poly([(448,600),(576,600),(600,790),(424,790)],WHITE)
poly([(448,600),(576,600),(584,650),(440,650)],(255,232,200))
rrect(468,700,88,62,14,(255,226,190)); line(468,700,556,700,5,PINK)
circ(512,672,17,RED); circ(501,664,10,RED); circ(523,664,10,RED)  # little heart-ish badge
# neck + head
rect(482,520,60,52,DTEAL)
rrect(348,318,328,228,72,INK); rrect(362,332,300,200,62,(196,232,222))
# ear dials
circ(350,438,34,RED); circ(350,438,18,GOLD); circ(674,438,34,RED); circ(674,438,18,GOLD)
# antenna with cherry-red knob
line(512,330,512,268,12,INK); circ(512,252,24,RED); circ(504,244,8,WHITE)
# face screen
rrect(392,362,240,142,52,(38,64,78))
# big earnest eyes looking up
for cx in (458,566):
    ell(cx,424,40,48,WHITE); circ(cx,408,21,INK); circ(cx-7,400,7,WHITE)
    arc(cx,382,42,26,200,340,9,WHITE)  # raised brow
# rosy cheeks, proud open mouth
ell(420,474,26,15,PINK); ell(604,474,26,15,PINK)
ell(512,478,26,20,WHITE); ell(512,486,17,11,(150,60,55))
# chef hat tilted, floury
ell(452,322,86,44,WHITE); ell(545,308,78,52,WHITE); ell(500,292,70,44,WHITE)
rrect(420,318,190,34,14,(240,228,205))
# hands (mittens) gripping loaf from below
circ(326,378,40,INK); circ(326,378,31,CREAM)
circ(704,368,40,INK); circ(704,368,31,CREAM)
# --- hilariously lopsided sourdough: huge left bulge, droopy right tip ---
ell(468,268,205,112,INK); ell(468,262,194,102,BROWN)
ell(650,300,105,62,INK); ell(650,296,95,53,BROWN)          # sagging right end
poly([(700,300),(792,352),(700,372)],INK); poly([(700,304),(778,350),(700,364)],BROWN)
ell(448,238,165,76,GOLD); ell(640,282,78,40,GOLD)          # golden crust tops
ell(380,214,86,40,(240,178,92))
# scoring slashes
for x,y in [(356,238),(452,214),(548,232),(636,268)]:
    line(x-34,y+14,x+34,y-16,15,CREAM); line(x-34,y+14,x+34,y-16,7,WHITE)
# steam curls
for x in (380,512,640):
    arc(x,150,26,34,90,300,9,WHITE); arc(x+8,96,20,26,270,110,8,WHITE)
# flour dusting everywhere on robot + counter
rnd = random.Random(7)
for _ in range(260):
    x = rnd.randint(360,665); y = rnd.randint(330,800)
    if 392 < x < 632 and 362 < y < 504: continue  # keep face clean-ish
    circ(x,y,rnd.randint(2,6),WHITE)
for _ in range(120):
    circ(rnd.randint(300,730),rnd.randint(330,430),rnd.randint(2,5),WHITE)
for _ in range(90):
    ell(rnd.randint(40,990),rnd.randint(838,1000),rnd.randint(4,16),rnd.randint(2,5),WHITE)
# a flour handprint on the apron
circ(462,742,13,WHITE)
for dx,dy in [(-16,-16),(-6,-22),(6,-22),(16,-15)]: ell(462+dx,742+dy,5,10,WHITE)
save('/output/entry.png')
