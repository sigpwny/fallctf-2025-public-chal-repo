.PHONY: run debug

flag_safe: flag_safe.c
	gcc $^ -o $@

run: flag_safe
	./$^

flag_safe_debug: flag_safe.c
	gcc $^ -o $@ -g

debug: flag_safe_debug
	gdb ./$^
