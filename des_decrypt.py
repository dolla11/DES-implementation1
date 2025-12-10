# des_decrypt.py - Decrypt

from des_table import IP, FP
from des_keygen import make_keys, shuffle, xor, hex_to_bits, bits_to_hex
from des_encrypt import f_function

def decrypt(ct_bits, key_bits):
    keys = make_keys(key_bits)
    rev_keys = keys[::-1]
    data = shuffle(ct_bits, IP)
    left = data[:32]
    right = data[32:]
    
    for i in range(16):
        old_r = right.copy()
        f_res = f_function(right, rev_keys[i])
        right = xor(left, f_res)
        left = old_r
    
    combined = right + left
    return shuffle(combined, FP)

def des_decrypt(ct_hex, key_hex):
    ct_bits = hex_to_bits(ct_hex)
    key_bits = hex_to_bits(key_hex)
    pt_bits = decrypt(ct_bits, key_bits)
    return bits_to_hex(pt_bits)