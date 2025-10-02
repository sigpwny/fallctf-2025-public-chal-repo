# Solution

So I hide a loosen object in the `.git` by `git hash-object -w -stdin`. It can be found by

```bash
ls .git/objects
git cat-file blob 32b7fd4ab7ea4e8d2242cbffbc5b9eb5ad134ad3
```
