import struct, zlib, json, os, sys
import numpy as np
from PIL import Image

class R:
    def __init__(s, b, o=0): s.b = b; s.o = o
    def u8(s): v = s.b[s.o]; s.o += 1; return v
    def u16(s): v = struct.unpack_from('>H', s.b, s.o)[0]; s.o += 2; return v
    def i16(s): v = struct.unpack_from('>h', s.b, s.o)[0]; s.o += 2; return v
    def u32(s): v = struct.unpack_from('>I', s.b, s.o)[0]; s.o += 4; return v
    def i32(s): v = struct.unpack_from('>i', s.b, s.o)[0]; s.o += 4; return v
    def raw(s, n): v = s.b[s.o:s.o + n]; s.o += n; return v

def packbits(data, n):
    out = bytearray(); i = 0
    while len(out) < n and i < len(data):
        c = data[i]; i += 1
        if c < 128: out += data[i:i + c + 1]; i += c + 1
        elif c > 128: out += bytes([data[i]]) * (257 - c); i += 1
    return bytes(out[:n])

def decode(comp, data, w, h, depth):
    bpp = depth // 8; n = w * h * bpp
    if comp == 0: buf = data[:n]
    elif comp == 1:
        r = R(data); counts = [r.u16() for _ in range(h)]; o = r.o; rows = []
        for c in counts: rows.append(packbits(data[o:o + c], w * bpp)); o += c
        buf = b''.join(rows)
    else:
        buf = zlib.decompress(data)
    dt = '>u2' if depth == 16 else 'u1'
    a = np.frombuffer(buf, dtype=dt, count=w * h).reshape(h, w)
    if comp == 3:   # zip with prediction: running sum along rows
        a = np.cumsum(a.astype(np.uint32 if depth == 16 else np.uint16), axis=1).astype(np.uint16 if depth == 16 else np.uint8)
    if depth == 16: a = (a >> 8).astype(np.uint8)
    return a

def blocks(r, end):
    out = {}
    while r.o + 12 <= end:
        sig = r.raw(4)
        if sig not in (b'8BIM', b'8B64'): break
        key = r.raw(4).decode('latin1'); ln = r.u32(); out.setdefault(key, []).append((r.o, ln)); r.o += ln + (ln & 1 if key not in ('Lr16', 'Lr32', 'Layr') else 0)
        # some writers pad to 4
        while r.o < end and r.o % 2: r.o += 1
    return out

def layer_info(b, start, depth):
    r = R(b, start); n = abs(r.i16()); L = []
    for _ in range(n):
        t, l, bt, rt = r.i32(), r.i32(), r.i32(), r.i32(); nch = r.u16()
        ch = [(r.i16(), r.u32()) for _ in range(nch)]
        r.raw(4); blend = r.raw(4).decode('latin1'); op = r.u8(); clip = r.u8(); flags = r.u8(); r.u8()
        el = r.u32(); ee = r.o + el
        ml = r.u32(); mask = None
        if ml:
            mo = r.o; mt, mlf, mb, mr = struct.unpack_from('>iiii', b, mo); mask = (mt, mlf, mb, mr, b[mo + 16]); r.o = mo + ml
        bl = r.u32(); r.o += bl
        nl = r.u8(); name = r.raw(nl).decode('latin1', 'replace'); r.o += (4 - (nl + 1) % 4) % 4
        bk = blocks(r, ee); r.o = ee
        if 'luni' in bk:
            o, ln = bk['luni'][0]; k = struct.unpack_from('>I', b, o)[0]; name = b[o + 4:o + 4 + 2 * k].decode('utf-16-be')
        sect = struct.unpack_from('>I', b, bk['lsct'][0][0])[0] if 'lsct' in bk else 0
        L.append(dict(name=name, top=t, left=l, bottom=bt, right=rt, ch=ch, blend=blend, opacity=op, clip=clip,
                      visible=not (flags & 2), sect=sect, mask=mask, keys=list(bk)))
    for ly in L:   # channel image data follows in the same order
        h = ly['bottom'] - ly['top']; w = ly['right'] - ly['left']; img = {}
        for cid, ln in ly['ch']:
            comp = r.u16(); data = r.raw(ln - 2)
            if cid == -2 and ly['mask']:
                mt, mlf, mb, mr, _ = ly['mask']; mw, mh = mr - mlf, mb - mt
                if mw > 0 and mh > 0: img[cid] = decode(comp, data, mw, mh, depth)
            elif w > 0 and h > 0:
                img[cid] = decode(comp, data, w, h, depth)
        ly['img'] = img
    return L

def main(path, out):
    b = open(path, 'rb').read(); r = R(b)
    sig, ver = r.raw(4), r.u16(); r.raw(6); nch = r.u16(); H = r.u32(); W = r.u32(); depth = r.u16(); mode = r.u16()
    n = r.u32(); r.o += n; n = r.u32(); r.o += n   # colour mode data, image resources
    lm = r.u32(); lm_end = r.o + lm
    li = r.u32(); li_start = r.o
    if li: L = layer_info(b, li_start, depth); r.o = li_start + li
    else: L = []
    n = r.u32(); r.o += n                     # global mask info
    gb = blocks(r, lm_end)
    for k in ('Lr16', 'Lr32', 'Layr'):
        if not L and k in gb: L = layer_info(b, gb[k][0][0], depth)
    os.makedirs(out, exist_ok=True); meta = []; stack = []
    # records are bottom-to-top; folders close with sect 3 (bounding divider) before their contents
    for i, ly in enumerate(L):
        if ly['sect'] == 3: stack.append('?'); continue
        if ly['sect'] in (1, 2):
            if stack: stack.pop()
            meta.append(dict(i=i, name=ly['name'], group=True, visible=ly['visible'], parents=list(stack))); continue
        w = ly['right'] - ly['left']; h = ly['bottom'] - ly['top']
        rec = dict(i=i, name=ly['name'], left=ly['left'], top=ly['top'], w=w, h=h, opacity=ly['opacity'], blend=ly['blend'],
                   visible=ly['visible'], clip=ly['clip'], keys=ly['keys'], file=None, depth_in_groups=len(stack))
        im = ly['img']
        if w > 0 and h > 0 and all(c in im for c in (0, 1, 2)):
            a = im.get(-1, np.full((h, w), 255, np.uint8)).copy()
            if -2 in im and ly['mask']:
                mt, mlf, mb, mr, dflt = ly['mask']; m = np.full((h, w), dflt, np.uint8)
                y0, x0 = max(mt, ly['top']), max(mlf, ly['left']); y1, x1 = min(mb, ly['bottom']), min(mr, ly['right'])
                if y1 > y0 and x1 > x0:
                    m[y0 - ly['top']:y1 - ly['top'], x0 - ly['left']:x1 - ly['left']] = im[-2][y0 - mt:y1 - mt, x0 - mlf:x1 - mlf]
                a = (a.astype(np.uint16) * m // 255).astype(np.uint8)
            rgba = np.dstack([im[0], im[1], im[2], a])
            fn = f'L{i:02d}.png'; Image.fromarray(rgba, 'RGBA').save(os.path.join(out, fn)); rec['file'] = fn
        meta.append(rec)
    json.dump(dict(W=W, H=H, depth=depth, mode=mode, layers=meta), open(os.path.join(out, 'layers.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for m in meta: print(m['i'], ('[G] ' if m.get('group') else '') + m['name'], {k: m.get(k) for k in ('left', 'top', 'w', 'h', 'opacity', 'blend', 'visible', 'clip')} if not m.get('group') else m.get('visible'), m.get('file'))

main(sys.argv[1], sys.argv[2])
