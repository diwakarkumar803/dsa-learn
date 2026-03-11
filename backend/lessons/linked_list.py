LESSONS = [
    {
        "id": "ll_01",
        "title": "Creating a Node",
        "topic": "linked_list",
        "order": 1,
        "ds_type": "linked_list",
        "instructions": """## Creating a Node

A **Linked List** is made up of **nodes**. Each node stores:
- A **value** (the data)
- A **pointer** to the next node (`next`)

The last node points to `None`.

```
[1] -> [2] -> [3] -> None
```

### Your Task
Create a `Node` class with:
- `val` attribute to store the value
- `next` attribute initialized to `None`

Then create three nodes with values `1`, `2`, `3` and manually link them together.
""",
        "starter_code": """class Node:
    def __init__(self, val):
        # Store the value
        self.val = val
        # Next node (None by default)
        self.next = None

# Create nodes
node1 = Node(1)
node2 = Node(2)
node3 = Node(3)

# Link them together
node1.next = node2
node2.next = node3

print(f"node1.val = {node1.val}")
print(f"node1.next.val = {node1.next.val}")
print(f"node2.next.val = {node2.next.val}")
""",
        "hints": [
            "A Node class needs `self.val = val` in `__init__`",
            "Set `self.next = None` in `__init__` so nodes start unlinked",
            "Link nodes by setting `node1.next = node2`",
        ],
        "expected_viz": {"type": "linked_list", "nodes": [1, 2, 3]},
    },
    {
        "id": "ll_02",
        "title": "Building a Linked List",
        "topic": "linked_list",
        "order": 2,
        "ds_type": "linked_list",
        "instructions": """## Building a Linked List

Instead of linking nodes manually, we create a `LinkedList` class that manages the nodes.

The `LinkedList` keeps track of the **head** (first node).

### Your Task
Create a `LinkedList` class with:
- A `head` attribute (starts as `None`)
- An `append(val)` method that adds a new node to the **end** of the list

Then append the values `10`, `20`, `30` to your list.

**Tip:** To append, traverse to the last node (where `node.next is None`), then set its `.next` to the new node.
""",
        "starter_code": """class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, val):
        new_node = Node(val)
        if self.head is None:
            self.head = new_node
            return
        # Traverse to the last node
        current = self.head
        while current.next is not None:
            current = current.next
        # Link new node at the end
        current.next = new_node

ll = LinkedList()
ll.append(10)
ll.append(20)
ll.append(30)

# Print the list
current = ll.head
while current:
    print(current.val, end=" -> ")
    current = current.next
print("None")
""",
        "hints": [
            "Start by checking if `self.head is None` — if so, set head to the new node",
            "Use a `while current.next is not None` loop to find the last node",
            "Set `current.next = new_node` to attach the new node at the end",
        ],
        "expected_viz": {"type": "linked_list", "nodes": [10, 20, 30]},
    },
    {
        "id": "ll_03",
        "title": "Traversal",
        "topic": "linked_list",
        "order": 3,
        "ds_type": "linked_list",
        "instructions": """## Traversing a Linked List

**Traversal** means visiting every node in the list, one by one, from head to tail.

The pattern is always:
```python
current = self.head
while current is not None:
    # do something with current.val
    current = current.next
```

### Your Task
Add a `traverse()` method to `LinkedList` that prints each value.

Then build a list with values `5`, `15`, `25`, `35` and call `traverse()`.
""",
        "starter_code": """class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, val):
        new_node = Node(val)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def traverse(self):
        current = self.head
        while current is not None:
            print(current.val)
            current = current.next

ll = LinkedList()
ll.append(5)
ll.append(15)
ll.append(25)
ll.append(35)
ll.traverse()
""",
        "hints": [
            "Start with `current = self.head`",
            "Loop while `current is not None`",
            "At the end of each iteration, do `current = current.next`",
        ],
        "expected_viz": {"type": "linked_list", "nodes": [5, 15, 25, 35]},
    },
    {
        "id": "ll_04",
        "title": "Insert at Position",
        "topic": "linked_list",
        "order": 4,
        "ds_type": "linked_list",
        "instructions": """## Inserting at a Position

You can insert a node at any position (0-indexed):
- Position 0 → insert at head
- Position n → insert after traversing n steps

### Your Task
Add an `insert(pos, val)` method.

Start with a list `[1, 2, 4, 5]` and insert `3` at position `2` to get `[1, 2, 3, 4, 5]`.
""",
        "starter_code": """class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, val):
        new_node = Node(val)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def insert(self, pos, val):
        new_node = Node(val)
        if pos == 0:
            new_node.next = self.head
            self.head = new_node
            return
        current = self.head
        for _ in range(pos - 1):
            if current is None:
                return
            current = current.next
        new_node.next = current.next
        current.next = new_node

ll = LinkedList()
for v in [1, 2, 4, 5]:
    ll.append(v)

ll.insert(2, 3)

current = ll.head
while current:
    print(current.val, end=" ")
    current = current.next
""",
        "hints": [
            "For position 0, set new_node.next = head, then head = new_node",
            "Traverse to position - 1 to find the node before the insertion point",
            "Set new_node.next = current.next, then current.next = new_node",
        ],
        "expected_viz": {"type": "linked_list", "nodes": [1, 2, 3, 4, 5]},
    },
    {
        "id": "ll_05",
        "title": "Delete by Value",
        "topic": "linked_list",
        "order": 5,
        "ds_type": "linked_list",
        "instructions": """## Deleting a Node

To delete a node with a specific value:
1. If it's the head, move head forward
2. Otherwise, find the node **before** it and skip over it

```
Before: [1] -> [2] -> [3] -> None
Delete 2: [1] -> [3] -> None
(set node1.next = node3)
```

### Your Task
Add a `delete(val)` method and build a list `[10, 99, 20, 30]`, then delete `99`.
""",
        "starter_code": """class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, val):
        new_node = Node(val)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def delete(self, val):
        if self.head is None:
            return
        if self.head.val == val:
            self.head = self.head.next
            return
        current = self.head
        while current.next:
            if current.next.val == val:
                current.next = current.next.next
                return
            current = current.next

ll = LinkedList()
for v in [10, 99, 20, 30]:
    ll.append(v)

ll.delete(99)

current = ll.head
while current:
    print(current.val, end=" ")
    current = current.next
""",
        "hints": [
            "Check if head.val == val first — if so, head = head.next",
            "Use current.next.val to look ahead while traversing",
            "To delete: current.next = current.next.next",
        ],
        "expected_viz": {"type": "linked_list", "nodes": [10, 20, 30]},
    },
]
