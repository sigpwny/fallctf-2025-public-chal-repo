#include <stdio.h>
#include <string.h>
#include <unistd.h>

char encrypted_flag[64] = {
    64,  116, 76,  94,  175, 22,  97,  120, 131, 10,  173, 86,  4,
    246, 52,  22,  32,  153, 13,  179, 12,  65,  6,   247, 208, 70,
    251, 255, 208, 239, 186, 59,  90,  88,  138, 205, 140, 18,  4,
    191, 159, 63,  60,  241, 138, 32,  1,   230, 103, 183, 191, 245,
    45,  149, 249, 190, 161, 237, 130, 221, 249, 9,   182, 77};
char data1[sizeof(encrypted_flag)] = {
    174, 5,   104, 254, 54,  139, 153, 122, 92,  147, 139, 58,  59,
    78,  245, 217, 119, 35,  106, 23,  159, 154, 7,   107, 140, 204,
    182, 226, 27,  235, 102, 155, 129, 12,  19,  91,  213, 203, 249,
    77,  5,   184, 125, 195, 15,  48,  85,  226, 142, 62,  138, 113,
    80,  71,  167, 196, 34,  157, 186, 120, 106, 90,  58,  63};
char data2[sizeof(encrypted_flag)] = {
    136, 16,  72,  204, 250, 233, 158, 121, 235, 234, 121, 10,  14,
    217, 166, 144, 98,  219, 1,   151, 204, 239, 114, 195, 104, 213,
    32,  41,  184, 112, 239, 210, 234, 100, 250, 253, 36,  211, 253,
    242, 154, 135, 65,  50,  133, 16,  84,  4,   233, 137, 53,  132,
    125, 210, 94,  122, 131, 112, 56,  165, 147, 83,  140, 114};

void encode(char *input) {
  for (size_t i = 0; i < sizeof(encrypted_flag); ++i) {
    input[i] ^= data1[i];
  }
  for (ssize_t i = sizeof(encrypted_flag) - 1; i >= 0; --i) {
    input[i] ^= data2[i];
  }
}

int main(int argc, char **argv) {
  puts("Welcome to Flag Safe Inc (TM)'s Flag Safe Mk 1 (TM). If you would like "
       "to check your flag, please enter it:");
  char input[sizeof(encrypted_flag)] = {};
  read(STDIN_FILENO, input, sizeof(encrypted_flag));
  encode(input);
  if (!strncmp(input, encrypted_flag, sizeof(encrypted_flag))) {
    puts("Congrats! Your Flag Safe Mk 1 (TM) has your flag safe.");
    return 0;
  } else {
    puts("That flag is wrong.");
    return 1;
  }

  // for (size_t i = 0; i < 64; ++i) {
  //   printf("%u, ", (unsigned char)input[i]);
  // }
}