class VM:
    def __init__(self):
        self.stack = []

    def printStack(self):
        print("==== top of stack ====")
        if not self.stack:
            print("(empty)")
        for i in range(len(self.stack) - 1, -1, -1):
            print(f"{i}: {self.stack[i]}")
        print("==== bottom ====")
    
    def pop(self):
        if not self.stack:
            print("ERROR: Stack is currently EMPTY!")
            exit(1)
        x = self.stack.pop()
        print(f"DEBUG: Popped value: {x}")
        return x

    def peek(self):
        if not self.stack:
            print("ERROR: Stack is currently EMPTY!")
            exit(1)
        x = self.stack[-1]
        print(f"DEBUG: Peeked value: {x}")
        return x
    
    def push(self, x):
        if len(self.stack) >= 255:
            print(f"ERROR: Stack overflow, currently at length {len(self.stack)}")
            exit(1)
        print(f"DEBUG: Pushing value: {x}")
        self.stack.append(x)

    def readfile(self):
        addr = self.pop()
        with open(addr, "r") as f:
            self.push(f.read())
