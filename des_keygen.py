# des_keygen.py - Make keys

from des_table import PC1, PC2, SHIFT

def hex_to_bits(h):
    b = []
    for c in h.upper():
        n = int(c, 16)
        b.append((n>>3)&1)
        b.append((n>>2)&1)
        b.append((n>>1)&1)
        b.append(n&1)
    return b

def bits_to_hex(b):
    h = ""
    for i in range(0, len(b), 4):
        v = (b[i]<<3)|(b[i+1]<<2)|(b[i+2]<<1)|b[i+3]
        h += format(v, 'X')
    return h

def shuffle(bits, table):
    r = []
    for p in table:
        r.append(bits[p-1])
    return r

def xor(b1, b2):
    r = []
    for x, y in zip(b1, b2):
        r.append(x ^ y)
    return r

def left_shift(bits, n):
    return bits[n:] + bits[:n]

def make_keys(key_bits):
    k56 = shuffle(key_bits, PC1)
    left = k56[:28]
    right = k56[28:]
    all_keys = []
    
    for i in range(16):
        s = SHIFT[i]
        left = left_shift(left, s)
        right = left_shift(right, s)
        combined = left + right
        round_key = shuffle(combined, PC2)
        all_keys.append(round_key)
    
    return all_keys