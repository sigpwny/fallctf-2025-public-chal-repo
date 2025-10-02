from chal import run_chal
import resource

max_bytes = 32 * 1024 * 1024
resource.setrlimit(resource.RLIMIT_AS, (max_bytes, max_bytes))

def arraypush(vm):
    x = vm.pop()
    vm.peek().append(x)

def add(vm):
    y, x = vm.pop(), vm.pop()
    vm.push(x + y)

def swap(vm):
    x, y = vm.pop(), vm.pop()
    vm.push(x)
    vm.push(y)

gadgets = [
    ("push array", lambda vm: vm.push([])),
    ("push to array", arraypush),
    ("push array length", lambda vm: vm.push(len(vm.peek()))),
    ("+", add),
    ("convert number to char", lambda vm: vm.push(chr(vm.pop()))),
    ("pop", lambda vm: vm.pop()),
    ("swap", swap),
    ("read file", lambda vm: vm.readfile())
]

run_chal(gadgets)
