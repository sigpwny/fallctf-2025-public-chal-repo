#include <stdio.h>
#include <string.h>
#include <unistd.h>

char encrypted[] = "\x2e\x2a\x8d\xd3\xa2\x3c\x3e\x19\xbc\x2a\x2f\x30\xde\x4f\x47\x20\xde\x42\x4a\xa1\xaf\x19\x1\x97\x4a\x3a\x9c\x76\x20\x42\xfb\x1a\x9b\x27\xa\xa9\x94\xf0\xe8\xec\xb6\x18\x6f\xb0\x1b\xe3\xa3\x1d";
//char flag[] = "Flag: fallctf{O(n^2)_a1g0_Is_P3aK_4NtI_1337C0DE}";

long long calc(int n, int k) {
    if (k == 0 || k == n)
        return 1;

    return calc(n - 1, k - 1) + calc(n - 1, k);
}

// long long binomialFast(int n, int k) {
//     if (k > n - k)
//         k = n - k;

//     long long result = 1;
//     for (int i = 0; i < k; i++) {
//         result *= (n - i);
//         result /= (i + 1);
//     }
//     return result;
// }


int main() {
  setvbuf(stdout, NULL, _IONBF, 0);
  int j = 0;
  for(int i = 14; i < 110; i+=2){
    long long result = calc(i, i/2);
    unsigned char mod = (unsigned char) (result % 256);
    //printf("%hhx \n", (unsigned char) flag[j] ^ mod);
    printf("%c", (unsigned char) (encrypted[j] ^ mod));
    j++;
  }
  puts("\n");
}