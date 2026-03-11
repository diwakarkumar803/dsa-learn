LESSONS = [
    {
        "id": "st_01",
        "title": "Stack with a List",
        "topic": "stack",
        "order": 1,
        "ds_type": "stack",
        "instructions": """## Stack Using a Python List

A **Stack** is a Last-In, First-Out (LIFO) data structure.

Think of a stack of plates:
- You add plates to the **top** (push)
- You remove plates from the **top** (pop)

Python lists make great stacks:
- `stack.append(x)` → push
- `stack.pop()` → pop (removes & returns top)

### Your Task
Create a list named `stack`, push `10`, `20`, `30` onto it, then pop one item and print the result.
""",
        "starter_code": """stack = []

# Push items
stack.append(10)
stack.append(20)
stack.append(30)

print(f"Stack after pushes: {stack}")
print(f"Top item: {stack[-1]}")

# Pop one item
popped = stack.pop()
print(f"Popped: {popped}")
print(f"Stack now: {stack}")
""",
        "hints": [
            "Use `stack.append(value)` to push",
            "Use `stack.pop()` to pop the top item",
            "Use `stack[-1]` to peek at the top without removing",
        ],
        "expected_viz": {"type": "stack", "items": ["10", "20"]},
    },
    {
        "id": "st_02",
        "title": "Stack Class",
        "topic": "stack",
        "order": 2,
        "ds_type": "stack",
        "instructions": """## Building a Stack Class

Let's wrap the stack logic in a proper class for cleaner code.

### Your Task
Create a `Stack` class with:
- `push(val)` — add to top
- `pop()` — remove from top
- `peek()` — view top without removing
- `is_empty()` — returns True if stack is empty
- `size()` — returns number of items

Use `self._data = []` as the internal list.

Then push `'a'`, `'b'`, `'c'` and pop one.
""",
        "starter_code": """class Stack:
    def __init__(self):
        self._data = []

    def push(self, val):
        self._data.append(val)

    def pop(self):
        if self.is_empty():
            raise IndexError("Pop from empty stack")
        return self._data.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("Peek at empty stack")
        return self._data[-1]

    def is_empty(self):
        return len(self._data) == 0

    def size(self):
        return len(self._data)

s = Stack()
s.push('a')
s.push('b')
s.push('c')

print(f"Size: {s.size()}")
print(f"Peek: {s.peek()}")
print(f"Popped: {s.pop()}")
print(f"Size after pop: {s.size()}")
""",
        "hints": [
            "Store items in `self._data = []`",
            "`push` calls `self._data.append(val)`",
            "`pop` calls `self._data.pop()` — check `is_empty()` first",
        ],
        "expected_viz": {"type": "stack", "items": ["a", "b"]},
    },
    {
        "id": "st_03",
        "title": "Balanced Parentheses",
        "topic": "stack",
        "order": 3,
        "ds_type": "stack",
        "instructions": """## Balanced Parentheses Checker

Stacks are perfect for checking balanced brackets.

**Algorithm:**
1. Scan left to right
2. If opening bracket `( [ {` → push it
3. If closing bracket `) ] }` → pop from stack and check it matches
4. At the end: stack should be empty

### Your Task
Implement `is_balanced(s)` using a stack (plain list).
Test it with `"([]{})"` (balanced) and `"([)]"` (not balanced).
""",
        "starter_code": """def is_balanced(s):
    stack = []
    matching = {')': '(', ']': '[', '}': '{'}
    opening = set('([{')

    for char in s:
        if char in opening:
            stack.append(char)
        elif char in matching:
            if not stack or stack[-1] != matching[char]:
                return False
            stack.pop()

    return len(stack) == 0

tests = ["([]{})", "([)]", "{[()]}", "((()"]
for t in tests:
    result = is_balanced(t)
    print(f"is_balanced({t!r}) = {result}")
""",
        "hints": [
            "Push opening brackets `( [ {` onto the stack",
            "For closing brackets, check if the top of the stack is the matching opener",
            "At the end, the stack must be empty for a balanced expression",
        ],
        "expected_viz": {"type": "stack", "items": []},
    },
    {
        "id": "st_04",
        "title": "Reverse a String",
        "topic": "stack",
        "order": 4,
        "ds_type": "stack",
        "instructions": """## Reversing with a Stack

Since stacks are LIFO, popping all elements gives them in reverse order!

### Your Task
Write a function `reverse_string(s)` that uses a stack to reverse a string.

1. Push each character onto the stack
2. Pop all characters to build the reversed string

Test with `"hello"` → should give `"olleh"`.
""",
        "starter_code": """def reverse_string(s):
    stack = []

    # Push all characters
    for char in s:
        stack.append(char)

    # Pop all characters to build reversed string
    reversed_s = ""
    while stack:
        reversed_s += stack.pop()

    return reversed_s

words = ["hello", "python", "stack"]
for w in words:
    print(f"reverse({w!r}) = {reverse_string(w)!r}")
""",
        "hints": [
            "Push each character with `stack.append(char)`",
            "Pop characters with `stack.pop()` while `stack` is not empty",
            "Concatenate popped characters to build the reversed string",
        ],
        "expected_viz": {"type": "stack", "items": []},
    },
]
