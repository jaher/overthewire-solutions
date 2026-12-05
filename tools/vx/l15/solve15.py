import string, itertools, sys, tarfile, io

# --- L15 mechanism solve: derive key prefix from the .Z magic, brute the rest,
# validate with a pure-python LZW decompressor, extract the tar.

def uncompress_z(data):
    """compress/.Z LZW decompressor: 9-bit initial codes, width growth at table
    boundary, CLEAR=256 in block mode."""
    if len(data) < 3 or data[0] != 0x1F or data[1] != 0x9D:
        return None
    maxbits = data[2] & 0x1F
    block_mode = bool(data[2] & 0x80)
    if maxbits < 9 or maxbits > 16:
        return None
    data = data[3:]
    table = {i: bytes([i]) for i in range(256)}
    nbits = 9
    next_code = 257 if block_mode else 256
    out = bytearray(); bitbuf = 0; bitcnt = 0; prev = None
    for b in data:
        bitbuf |= b << bitcnt; bitcnt += 8
        while bitcnt >= nbits:
            code = bitbuf & ((1 << nbits) - 1)
            bitbuf >>= nbits; bitcnt -= nbits
            if block_mode and code == 256:
                table = {i: bytes([i]) for i in range(256)}
                nbits = 9; next_code = 257; prev = None
                continue
            if prev is None:
                e = table.get(code)
                if e is None:
                    return None
                out += e; prev = e
            else:
                if code in table:
                    e = table[code]
                elif code == next_code:
                    e = prev + prev[:1]
                else:
                    return None
                out += e
                if next_code < (1 << maxbits):
                    table[next_code] = prev + e[:1]
                    next_code += 1
                    if next_code == (1 << nbits) and nbits < maxbits:
                        nbits += 1
                prev = e
    return bytes(out)

enc = open(sys.argv[1], 'rb').read()

# cipher[i] = key[i%8] ^ ~plain[i]  ->  plain = key ^ ~cipher (self-inverse complement)
def dec(key):
    return bytes(key[i % len(key)] ^ ((~c) & 0xFF) for i, c in enumerate(enc))

# universal .Z header 1f 9d 90 -> key prefix = ~magic ^ cipher
magic = bytes([0x1F, 0x9D, 0x90])
pref = bytes(((~magic[i]) & 0xFF) ^ enc[i] for i in range(3))
print('derived key prefix:', pref.decode('latin1'))

# brute the remaining 5 chars (A-Z per the level statement): validate with LZW
found = None
cnt = 0
for combo in itertools.product(string.ascii_uppercase.encode(), repeat=5):
    k = pref + bytes(combo)
    d = dec(k)
    r = uncompress_z(d)
    cnt += 1
    if r is not None and len(r) >= 512 and r[257:262] in (b'ustar', b'\x00\x00\x00\x00\x00'):
        found = (k, r)
        print('KEY FOUND after %d combos: %s' % (cnt, k.decode('latin1')))
        break
if not found:
    print('exhausted %d combos without a hit' % cnt)
    sys.exit(1)

open('/tmp/l15.tar', 'wb').write(found[1])
with tarfile.open(fileobj=io.BytesIO(found[1])) as t:
    for m in t.getmembers():
        print(m.name, m.size)
        if m.isfile():
            print(t.extractfile(m).read().decode(errors='replace'))
