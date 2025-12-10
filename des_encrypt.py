# des_encrypt.py - Encrypt

from des_table import IP, FP, E, P, S_BOX
from des_keygen import make_keys, shuffle, xor, hex_to_bits, bits_to_hex

def f_function(right, round_key):
    exp = shuffle(right, E)
    mixed = xor(exp, round_key)
    
    s_out = []
    # Process ALL 8 chunks (48 bits → 32 bits)
    for box_num in range(8):
        chunk = mixed[box_num*6:(box_num+1)*6]
        row = (chunk[0]<<1)|chunk[5]
        col = (chunk[1]<<3)|(chunk[2]<<2)|(chunk[3]<<1)|chunk[4]
        val = S_BOX[box_num][row][col]
        
        s_out.append((val>>3)&1)
        s_out.append((val>>2)&1)
        s_out.append((val>>1)&1)
        s_out.append(val&1)
    
    return shuffle(s_out, P)

def encrypt(pt_bits, key_bits):
    keys = make_keys(key_bits)
    data = shuffle(pt_bits, IP)
    left = data[:32]
    right = data[32:]
    
    for i in range(16):
        old_r = right.copy()
        f_res = f_function(right, keys[i])
        right = xor(left, f_res)
        left = old_r
    
    combined = right + left
    return shuffle(combined, FP)

def des_encrypt(pt_hex, key_hex):
    pt_bits = hex_to_bits(pt_hex)
    key_bits = hex_to_bits(key_hex)
    ct_bits = encrypt(pt_bits, key_bits)
    return bits_to_hex(ct_bits)