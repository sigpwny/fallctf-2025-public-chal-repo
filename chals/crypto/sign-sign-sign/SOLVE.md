# Sign Sign Sign

The idea behind this challenge is that "naiive" RSA signatures computed by just "decrypting" to sign and "encrypting" to verify are insecure. 

In particular, given `sigma_1 = m_1^d mod N` and `sigma_2 = m_2^d mod N`, we can forge a signature for `m_1 * m_2` by multiplying `sigma_1` and `sigma_2`, as `sigma_1 * sigma_2 = m_1^d * m2_d mod N = (m_1 * m_2)^d mod N`. 

This fact allows us to solve the challenge. We can factorize the secret message `56430` as `56430 = 11*15*18*19`. 
A valid signature for `56430` can then be obtained by multiplying the signatures (`mod N`) for `11`, `15`, `18`, and `19` from the `signatures.txt` file. 