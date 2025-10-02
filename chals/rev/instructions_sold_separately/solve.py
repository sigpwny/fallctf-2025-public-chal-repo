import base64
def solve():
    ans = "fallctf{jav4scr1pt_1s_"
    enc_1 = [116, 104, 51, 95, 112, 51, 97, 107, 95, 48, 102, 95]
    enc_2 = "YzBkMW5nXw=="
    enc_3 = "\154\64\156\147\165\64\141\147\63\163\175"
    
    # Decode from ascii values to char
    dec_1 = "".join([chr(i) for i in enc_1])

    # Decode from base64
    dec_2 = base64.b64decode(enc_2).decode("utf-8")

    # Decode from octal (python will do this normally)
    dec_3 = enc_3

    return ans + dec_1 + dec_2 + dec_3
sol = solve()
print(sol)