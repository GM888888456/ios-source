#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""解码 Apple CgBI PNG（raw-deflate + BGRA 预乘 + 标准扫描线滤波）为标准 PNG。
用法: python3 decode_cgbi.py <in.png> <out.png>
"""
import struct, sys, zlib
from PIL import Image


def read_chunks(data):
    pos, chunks = 8, []
    while pos < len(data):
        length = struct.unpack('>I', data[pos:pos + 4])[0]
        chunks.append((data[pos + 4:pos + 8], data[pos + 8:pos + 8 + length]))
        pos += 12 + length
    return chunks


def paeth(a, b, c):
    p = a + b - c
    pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
    return a if (pa <= pb and pa <= pc) else (b if pb <= pc else c)


def decode(path):
    data = open(path, 'rb').read()
    chunks = read_chunks(data)
    ihdr = [c for c in chunks if c[0] == b'IHDR'][0][1]
    w, h, bd, ct, comp, filt, inter = struct.unpack('>IIBBBBB', ihdr)
    if bd != 8 or ct != 6 or inter != 0:
        raise SystemExit(f'unsupported IHDR: bd={bd} ct={ct} inter={inter}')
    idat = b''.join(c[1] for c in chunks if c[0] == b'IDAT')
    try:
        raw = zlib.decompress(idat)
    except zlib.error:
        raw = zlib.decompressobj(-15).decompress(idat)  # CgBI raw-deflate
    bpp = 4
    out, prev, pos = bytearray(), bytearray(w * bpp), 0
    for _ in range(h):
        f = raw[pos]; pos += 1
        line = bytearray(raw[pos:pos + w * bpp]); pos += w * bpp
        if f == 1:
            for i in range(bpp, w * bpp):
                line[i] = (line[i] + line[i - bpp]) & 0xFF
        elif f == 2:
            for i in range(w * bpp):
                line[i] = (line[i] + prev[i]) & 0xFF
        elif f == 3:
            for i in range(w * bpp):
                a = line[i - bpp] if i >= bpp else 0
                line[i] = (line[i] + ((a + prev[i]) >> 1)) & 0xFF
        elif f == 4:
            for i in range(w * bpp):
                a = line[i - bpp] if i >= bpp else 0
                c = prev[i - bpp] if i >= bpp else 0
                line[i] = (line[i] + paeth(a, prev[i], c)) & 0xFF
        row = bytearray(w * bpp)
        for x in range(w):
            o = x * 4
            row[o], row[o + 1], row[o + 2], row[o + 3] = line[o + 2], line[o + 1], line[o], line[o + 3]
        out += row
        prev = line
    return Image.frombytes('RGBA', (w, h), bytes(out))


if __name__ == '__main__':
    im = decode(sys.argv[1])
    im.save(sys.argv[2], 'PNG', optimize=True)
    print(f'{sys.argv[2]}: {im.size} {im.mode}')