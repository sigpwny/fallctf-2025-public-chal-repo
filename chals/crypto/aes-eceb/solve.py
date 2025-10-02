#!/usr/bin/env python3
import sys

BLOCKLEN = 16

def xor_bytes(a, b):
    return bytes(x ^ y for x, y in zip(a, b))

# get ECB ciphertext from ECEB ciphertext
def eceb_to_ecb(C_blocks):
    n = len(C_blocks)
    c0 = [None] * n
    for i in range(1, n+1):
        cur = bytearray(C_blocks[i-1])
        for j in range(1, i):
            if i % j == 0:
                cur = xor_bytes(cur, c0[j-1])
        c0[i - 1] = bytes(cur)
    return c0

# get ECEB ciphertext from ECB ciphertext
def ecb_to_eceb(c0_blocks):
    n = len(c0_blocks)
    C = []
    for i in range(1, n+1):
        cur = bytearray(c0_blocks[i-1])
        for j in range(1, i):
            if i % j == 0:
                cur = xor_bytes(cur, c0_blocks[j-1])
        C.append(bytes(cur))
    return C

def main():
    # Prompt user for inputs
    N = int(input("N?\n").strip())
    M_hex = input("m?\n").strip()
    C_hex = input("aes_eceb_encrpyt(m)?\n").strip()
    challenge_hex = input("challenge?\n").strip()

    M = bytes.fromhex(M_hex)
    C_bytes = bytes.fromhex(C_hex)
    challenge = bytes.fromhex(challenge_hex)

    C_blocks = [C_bytes[i*BLOCKLEN:(i+1)*BLOCKLEN] for i in range(N)]
    M_blocks = [M[i*BLOCKLEN:(i+1)*BLOCKLEN] for i in range(N)]
    chall_blocks = [challenge[i*BLOCKLEN:(i+1)*BLOCKLEN] for i in range(N)]

    c0_blocks = eceb_to_ecb(C_blocks)

    blockmap = { M_blocks[i] : c0_blocks[i] for i in range(N) }

    c0_chall = [ blockmap[b] for b in chall_blocks ]

    C_chall_blocks = ecb_to_eceb(c0_chall)
    C_chall = b"".join(C_chall_blocks)

    print("aes_eceb_encrypt(challenge):\n")
    print(C_chall.hex())

if __name__ == "__main__":
    main()
