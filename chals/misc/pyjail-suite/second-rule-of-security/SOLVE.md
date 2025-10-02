`__import__(chr(111)+chr(115)).system(chr(115)+chr(104))` (chrs equiv to 'os' and 'sh')
followed by `cat flag.txt`

or

`breakpoint()`
followed by `import os; os.system('cat flag.txt')`