There are a lot of string functions, but most are pretty straightforward and there is info available on the man pages.

A couple notable functions:
* `scanf("fa%10[^{]%c%d%10[^0-9]%ms", ...)`: similar syntax to `printf`, but allows for some basic string matching.
  * `%[...]` allows matching a char set (similar to regex)
  * `%10` sets the max width that can be matched
  * `%m` allocates an array instead of storing it into a buffer
* `strfry(...)`: scrambles the letters. It's nondeterministic, so only the presence of letters are checked, so technically `factfll{...}` is a valid input, but the flag format should ensure this doesn't happen.
* `memfrob(...)`: xors the region with 42

The input gets split into smaller chunks and then minor transformations are applied to each. Each transformation should either be reversible or give enough context about the target input.