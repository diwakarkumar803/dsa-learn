LESSONS = [
    {
        "id": "qu_01",
        "title": "Queue with a List",
        "topic": "queue",
        "order": 1,
        "ds_type": "queue",
        "instructions": """## Queue Using a Python List

A **Queue** is a First-In, First-Out (FIFO) data structure.

Think of a line at a coffee shop:
- New people join at the **back** (enqueue)
- People leave from the **front** (dequeue)

```
FRONT → [1][2][3] ← REAR
```

With a Python list:
- `queue.append(x)` → enqueue (add to rear)
- `queue.pop(0)` → dequeue (remove from front)

### Your Task
Create a list named `queue`, enqueue `'Alice'`, `'Bob'`, `'Carol'`, then dequeue one.
""",
        "starter_code": """queue = []

# Enqueue (add to rear)
queue.append('Alice')
queue.append('Bob')
queue.append('Carol')

print(f"Queue: {queue}")
print(f"Front: {queue[0]}")

# Dequeue (remove from front)
served = queue.pop(0)
print(f"Served: {served}")
print(f"Queue now: {queue}")
""",
        "hints": [
            "Use `queue.append(x)` to add to the rear",
            "Use `queue.pop(0)` to remove from the front",
            "Use `queue[0]` to peek at the front",
        ],
        "expected_viz": {"type": "queue", "items": ["Bob", "Carol"]},
    },
    {
        "id": "qu_02",
        "title": "Queue Class",
        "topic": "queue",
        "order": 2,
        "ds_type": "queue",
        "instructions": """## Building a Queue Class

Let's wrap queue logic in a class.

### Your Task
Create a `Queue` class with:
- `enqueue(val)` — add to rear
- `dequeue()` — remove from front
- `peek()` — view front without removing
- `is_empty()` — True if empty
- `size()` — number of items

Use `self._data = []` internally.

Enqueue `1`, `2`, `3`, `4` then dequeue twice.
""",
        "starter_code": """class Queue:
    def __init__(self):
        self._data = []

    def enqueue(self, val):
        self._data.append(val)

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Dequeue from empty queue")
        return self._data.pop(0)

    def peek(self):
        if self.is_empty():
            raise IndexError("Peek at empty queue")
        return self._data[0]

    def is_empty(self):
        return len(self._data) == 0

    def size(self):
        return len(self._data)

q = Queue()
q.enqueue(1)
q.enqueue(2)
q.enqueue(3)
q.enqueue(4)

print(f"Size: {q.size()}")
print(f"Front: {q.peek()}")
print(f"Dequeued: {q.dequeue()}")
print(f"Dequeued: {q.dequeue()}")
print(f"Remaining size: {q.size()}")
""",
        "hints": [
            "Use `self._data.append(val)` for enqueue",
            "Use `self._data.pop(0)` for dequeue",
            "Check `is_empty()` before dequeue/peek",
        ],
        "expected_viz": {"type": "queue", "items": ["3", "4"]},
    },
    {
        "id": "qu_03",
        "title": "Queue with deque",
        "topic": "queue",
        "order": 3,
        "ds_type": "queue",
        "instructions": """## Efficient Queue with collections.deque

`list.pop(0)` is O(n) — it shifts every element.

`collections.deque` (double-ended queue) supports O(1) operations on both ends:
- `deque.append(x)` → add to right (rear)
- `deque.popleft()` → remove from left (front)

### Your Task
Rewrite your queue using `collections.deque`.

Process a queue of tasks: `'task_1'` through `'task_5'`, processing them one by one.
""",
        "starter_code": """from collections import deque

queue = deque()

# Add tasks
for i in range(1, 6):
    queue.append(f"task_{i}")
    print(f"Enqueued: task_{i}")

print(f"\\nQueue: {list(queue)}")
print(f"Size: {len(queue)}")

# Process first two tasks
print("\\nProcessing:")
task = queue.popleft()
print(f"  Processing {task}")
task = queue.popleft()
print(f"  Processing {task}")

print(f"\\nRemaining: {list(queue)}")
""",
        "hints": [
            "`from collections import deque` then `q = deque()`",
            "Use `q.append(x)` to enqueue",
            "Use `q.popleft()` to dequeue efficiently",
        ],
        "expected_viz": {"type": "queue", "items": ["task_3", "task_4", "task_5"]},
    },
    {
        "id": "qu_04",
        "title": "BFS with a Queue",
        "topic": "queue",
        "order": 4,
        "ds_type": "queue",
        "instructions": """## Breadth-First Search (BFS)

BFS explores a graph level by level using a **queue**:

1. Start at the root node, enqueue it
2. Dequeue a node, visit it, enqueue all its unvisited neighbors
3. Repeat until queue is empty

```
Graph:
    1
   / \\
  2   3
 / \\
4   5
```

BFS order: `1 → 2 → 3 → 4 → 5`

### Your Task
Implement BFS on the graph below using a queue.
""",
        "starter_code": """from collections import deque

# Graph as adjacency list
graph = {
    1: [2, 3],
    2: [4, 5],
    3: [6],
    4: [],
    5: [],
    6: [],
}

def bfs(graph, start):
    visited = []
    queue = deque([start])
    seen = {start}

    while queue:
        node = queue.popleft()
        visited.append(node)
        print(f"Visiting node {node}")

        for neighbor in graph[node]:
            if neighbor not in seen:
                seen.add(neighbor)
                queue.append(neighbor)

    return visited

result = bfs(graph, 1)
print(f"\\nBFS order: {result}")
""",
        "hints": [
            "Initialize queue with the start node: `deque([start])`",
            "Keep a `seen` set to avoid revisiting nodes",
            "For each dequeued node, enqueue all unvisited neighbors",
        ],
        "expected_viz": {"type": "queue", "items": []},
    },
]
