#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

void fail() {
  puts("That flag is wrong.");
  exit(1);
}

int main(int argc, char **argv) {
  puts("Welcome to Flag Safe Inc (TM)'s Flag Safe Mk 2 (TM). If you would like "
       "to check your flag, please enter it:");

  char input[64] = {};
  int num;
  char s1[100];
  char s2[100];
  char c;
  char *s3 = NULL;
  if (scanf("fa%10[^{]%c%2d%10[^0-9]%ms", s1, &c, &num, s2, &s3) != 5) {
    fail();
  }
  if (num != 73) {
    fail();
  }
  if (c != '{') {
    fail();
  }
  strfry(s1);
  if (strrchr(s1, 'c') == NULL) {
    fail();
  }
  if (strchr(s1, 'l') == strrchr(s1, 'l')) {
    fail();
  }
  if (strchr(s1, 'f') == NULL) {
    fail();
  }
  if (strrchr(s1, 't') == NULL) {
    fail();
  }
  memfrob(s2, strlen(s2));
  if (strcmp(s2, "Du^")) {
    fail();
  }
  char *s4;
  if ((s4 = strtok(s3, "_")) == NULL) {
    fail();
  }
  if (strcmp("1m3s", s4)) {
    fail();
  }
  if ((s4 = strtok(NULL, "t")) == NULL) {
    fail();
  }
  memfrob(s4, strlen(s4) - 2);
  if (strcmp(s4, "P\x19X\x1au\x1bY_s")) {
    fail();
  }
  if ((s4 = strtok(NULL, "3")) == NULL) {
    fail();
  }
  if (strspn(s4, "1") != 3) {
    fail();
  }
  if (strcmp(s4 + 4, "n07_v")) {
    fail();
  }
  if (strchr(s4, '_') != s4 + 3) {
    fail();
  }
  if ((s4 = strtok(NULL, "}")) == NULL) {
    fail();
  }
  memfrob(s4, strlen(s4));
  memfrob(s4, strlen(s4));
  if (strcmp(s4, "ry_g00d")) {
    fail();
  }
  if ((s4 = strtok(NULL, "")) != NULL) {
    fail();
  }

  puts("Congrats! Your Flag Safe Mk 2 (TM) has your flag safe.");

  free(s3);
  return 0;
}