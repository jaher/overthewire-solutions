import sys

# --- L14 mechanism solve: parse the capture, recover the key, decrypt both directions
raw = open(sys.argv[1], 'rb').read()
frames = [f for f in raw.split(b'\x0a') if f]

def rc4(key, data):
    S = list(range(256)); j = 0
    for i in range(256):
        j = (j + S[i] + key[i % len(key)]) % 256
        S[i], S[j] = S[j], S[i]
    out = bytearray(); i = j = 0
    for b in data:
        i = (i + 1) % 256; j = (j + S[i]) % 256
        S[i], S[j] = S[j], S[i]
        out.append(b ^ S[(S[i] + S[j]) % 256])
    return bytes(out)

# direction framing: '>' = server->client, '<' = client->server
dirs = ['S->C' if f[:1] == b'>' else 'C->S' for f in frames]
for d, f in zip(dirs, frames):
    print(d, 'len=%2d' % len(f), f[:14].hex())

# the handshake record: banner + '--' + session key
banner = frames[0][2:]
key = banner[banner.find(b'--') + 2:]
print('banner:', banner[:banner.find(b'--')].decode())
print('key   :', key.hex(), '(%d bytes)' % len(key))

# key-reuse evidence: identical ciphertext prefixes across the two data records
m2, m3 = frames[1][2:], frames[2][2:]
print('ciphertext prefix match (two-time pad):', m2[:6] == m3[:6])

# fresh RC4 instance per message: the keystream restarts for each direction
p1 = rc4(key, m2)
p2 = rc4(key, m3)
print('PLAIN1:', p1.decode())
print('PLAIN2:', p2.decode())
