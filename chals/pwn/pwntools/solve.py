from pwn import *

# Connect to the instance
conn = remote('chal.fallctf.com', 6000)
# Use process() for local challenge files.
# conn = process('./challenge')

# Receive the prompt
conn.recvuntil(b'> ')

# Send the payload
conn.sendline(b'\xde\xad\xbe\xef')

# Interact with the challenge
conn.interactive()

# can also solve with: echo -e "\xde\xad\xbe\xef" | nc chal.fallctf.com 5000