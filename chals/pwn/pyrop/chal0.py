from chal import run_chal
import resource

max_bytes = 32 * 1024 * 1024
resource.setrlimit(resource.RLIMIT_AS, (max_bytes, max_bytes))

gadgets = [
    ("push input", lambda vm: vm.push(input("INPUT TO PUSH: "))),
    ("read file", lambda vm: vm.readfile())
]

run_chal(gadgets)
