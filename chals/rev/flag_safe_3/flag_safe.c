#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

// simple xor
void obfuscate1(unsigned char *start, unsigned char *end, unsigned char key) {
  for (; start < end; ++start) {
    *start ^= key;
  }
}
// modular addition
void obfuscate2(unsigned char *start, unsigned char *end, unsigned char key) {
  for (; start < end; ++start) {
    *start += key;
  }
}
// permutation via multiplication
void obfuscate3(unsigned char *start, unsigned char *end) {
  for (; start < end; ++start) {
    *start *= 69;
  }
}
// sbox
void obfuscate4(unsigned char *start, unsigned char *end) {
  static unsigned char data[] = {
      86,  113, 15,  0,   84,  249, 10,  185, 178, 37,  161, 233, 99,  89,  91,
      41,  225, 223, 189, 102, 38,  170, 52,  190, 90,  229, 13,  220, 248, 83,
      17,  246, 115, 168, 137, 11,  87,  176, 210, 106, 174, 142, 181, 254, 105,
      35,  60,  141, 196, 171, 43,  21,  224, 234, 195, 180, 192, 175, 133, 250,
      72,  122, 96,  127, 228, 108, 62,  173, 154, 119, 121, 3,   27,  65,  55,
      124, 236, 112, 46,  79,  237, 30,  163, 243, 230, 93,  139, 145, 19,  51,
      194, 162, 242, 107, 198, 187, 130, 69,  32,  26,  67,  103, 77,  118, 231,
      165, 232, 125, 208, 34,  57,  166, 215, 191, 25,  114, 202, 14,  85,  66,
      95,  136, 222, 39,  149, 94,  203, 212, 153, 151, 146, 2,   42,  134, 22,
      33,  63,  54,  147, 78,  193, 135, 144, 23,  117, 235, 64,  4,   253, 172,
      9,   123, 239, 58,  240, 126, 211, 205, 200, 1,   201, 59,  214, 28,  88,
      104, 241, 68,  16,  5,   98,  219, 111, 12,  148, 82,  80,  75,  152, 24,
      8,   40,  160, 251, 71,  44,  131, 150, 97,  188, 6,   74,  245, 158, 221,
      164, 199, 209, 29,  48,  143, 101, 120, 244, 177, 184, 128, 206, 36,  183,
      45,  49,  76,  252, 129, 186, 255, 218, 197, 138, 7,   61,  56,  73,  132,
      70,  92,  156, 18,  179, 20,  227, 53,  50,  247, 204, 109, 213, 157, 110,
      182, 217, 159, 100, 207, 116, 169, 216, 238, 140, 47,  167, 155, 81,  31,
      226};
  for (; start < end; ++start) {
    *start = data[*start];
  }
}
// swap endianness (assuming int32)
void obfuscate5(unsigned char *start, unsigned char *end) {
  for (; start < end; start += 4) {
    unsigned int val = *(unsigned int *)start;
    val = ((val & 0xFF000000) >> 24) | ((val & 0x00FF0000) >> 8) |
          ((val & 0x0000FF00) << 8) | ((val & 0x000000FF) << 24);
    *(unsigned int *)start = val;
  }
}
// rotate the whole thing 4 bits
void obfuscate6(unsigned char *start, unsigned char *end) {
  unsigned char leftover = *start & 0x0F;
  for (; start + 1 < end; ++start) {
    unsigned char val1 = *start;
    unsigned char val2 = *(start + 1);
    *start = ((val1 & 0xF0) >> 4) | ((val2 & 0x0F) << 4);
  }
  unsigned char val1 = *start;
  *start = ((val1 & 0xF0) >> 4 | (leftover << 4));
}
// swap bits
void obfuscate7(unsigned char *start, unsigned char *end) {
  for (; start < end; ++start) {
    unsigned int val = *(unsigned int *)start;
    val = ((val & 0x55555555) << 1) | ((val & 0xAAAAAAAA) >> 1);
    *start = val;
  }
}

unsigned char target[] = {
    89,  89,  135, 195, 29,  117, 181, 178, 187, 88,  45,  88,  249,
    174, 73,  190, 12,  139, 249, 150, 152, 73,  177, 87,  192, 174,
    213, 222, 222, 144, 79,  64,  36,  132, 187, 113, 185, 177, 29,
    174, 90,  101, 21,  74,  176, 25,  34,  192, 73,  155, 121, 172,
    249, 8,   71,  204, 135, 11,  204, 200, 52,  94,  177, 130,
};

int main(int argc, char **argv) {
  puts("Welcome to Flag Safe Inc (TM)'s Flag Safe Mk 3 (TM). If you would like "
       "to check your flag, please enter it:");
  unsigned char input[64] = {};
  read(STDIN_FILENO, input, sizeof(input));
  obfuscate1(input, input + sizeof(input), 130);
  obfuscate2(input, input + sizeof(input), 24);
  obfuscate5(input, input + sizeof(input));
  obfuscate6(input + 8, input + 43);
  obfuscate4(input, input + sizeof(input));
  obfuscate6(input + 38, input + 50);
  obfuscate1(input + 29, input + 35, 181);
  obfuscate7(input, input + sizeof(input));
  obfuscate4(input + 50, input + 52);
  obfuscate3(input, input + sizeof(input));
  obfuscate2(input + 7, input + 61, 132);
  obfuscate2(input + 4, input + 26, 178);
  obfuscate6(input + 29, input + 48);
  if (memcmp(target, input, sizeof(input))) {
    puts("That flag is wrong.");
  } else {
    puts("Congrats! Your Flag Safe Mk 3 (TM) has your flag safe.");
  }
}