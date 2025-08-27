# ------------------------
# Node for Linked Lists
# ------------------------
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# ------------------------
# Stack (LIFO) for undo operations
# ------------------------
class Stack:
    def __init__(self):
        self.top = None

    def is_empty(self):
        return self.top is None

    def push(self, item):
        node = Node(item)
        node.next = self.top
        self.top = node

    def pop(self):
        if self.is_empty():
            return None
        item = self.top.data
        self.top = self.top.next
        return item

    def peek(self):
        if self.is_empty():
            return None
        return self.top.data

# ------------------------------------
# Queue (FIFO) for processing bookings
# ------------------------------------
class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    def is_empty(self):
        return self.front is None

    def enqueue(self, item):
        node = Node(item)
        if self.rear is None:
            self.front = self.rear = node
        else:
            self.rear.next = node
            self.rear = node

    def dequeue(self):
        if self.is_empty():
            return None
        item = self.front.data
        self.front = self.front.next
        if self.front is None:
            self.rear = None
        return item

    def peek(self):
        if self.is_empty():
            return None
        return self.front.data

# --------------------------------
# Priority Queue using Linked List
# --------------------------------
# ------------------------
# Priority Queue (Linked List)
# ------------------------

class PriorityNode:
    def __init__(self, data, priority):
        self.data = data
        self.priority = priority
        self.next = None


class PriorityQueue:
    def __init__(self):
        self.front = None

    def enqueue(self, data, priority):
        node = PriorityNode(data, priority)

        # If queue empty OR new node has higher priority (smaller number first)
        if self.front is None or self.front.priority > priority:
            node.next = self.front
            self.front = node
        else:
            temp = self.front
            # ✅ FIX: use < instead of <=
            while temp.next and temp.next.priority < priority:
                temp = temp.next
            node.next = temp.next
            temp.next = node


    def dequeue(self):
        if self.front is None:
            return None
        data = self.front.data
        self.front = self.front.next
        return data


    def is_empty(self):
        return self.front is None

    def peek(self):
        return None if self.front is None else self.front.data

    def __iter__(self):
        current = self.front
        while current:
            yield current.data
            current = current.next


# ------------------------
# Linked List for History & Bookings
# ------------------------
class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def append(self, data):
        node = Node(data)
        if not self.head:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node

    def traverse(self):
        current = self.head
        while current:
            yield current.data
            current = current.next

# ------------------------
# DayStore using Manual DS
# ------------------------
class DayStore:
    def __init__(self):
        self.bookings_ll = LinkedList()      # Linked list for all bookings
        self.history_ll = LinkedList()
        self.undo_stack = Stack()
        self.process_queue = Queue()
        self.priority_queue = PriorityQueue()
        self.next_sn = 1

    def add_booking(self, booking, push_to_stack=True, enqueue=True):
        if not booking.get("sn") or int(booking["sn"]) <= 0:
            booking["sn"] = self.next_sn
        self.next_sn = max(self.next_sn, int(booking["sn"]) + 1)

        booking["processed"] = False
        self.bookings_ll.append(booking)
        self.history_ll.append(booking)

        if enqueue:
            self.process_queue.enqueue(booking)
            if "priority" in booking:
                self.priority_queue.enqueue(booking, booking["priority"])

        if push_to_stack:
            self.undo_stack.push({"action": "add", "booking": booking})

    def process_next(self):
        booking = self.process_queue.dequeue()
        if booking:
            booking["processed"] = True
            self.undo_stack.push({"action": "process", "booking": booking})
        return booking

    def process_next_priority(self):
        while not self.priority_queue.is_empty():
            booking = self.priority_queue.dequeue()
            if not booking.get("processed", False):
                booking["processed"] = True
                self.undo_stack.push({"action": "process", "booking": booking})
                return booking
        # fallback: lowest priority unprocessed
        for booking in self.bookings_ll.traverse():
            if not booking.get("processed", False):
                booking["processed"] = True
                self.undo_stack.push({"action": "process", "booking": booking})
                return booking
        return None

    def undo_last(self):
        op = self.undo_stack.pop()
        if not op:
            return None

        if op["action"] == "add":
            sn = op["booking"]["sn"]
            # remove from bookings_ll
            prev = None
            current = self.bookings_ll.head
            while current:
                if current.data["sn"] == sn:
                    if prev:
                        prev.next = current.next
                    else:
                        self.bookings_ll.head = current.next
                    if current == self.bookings_ll.tail:
                        self.bookings_ll.tail = prev
                    break
                prev = current
                current = current.next

            # rebuild queues
            tmp = []
            item = self.process_queue.dequeue()
            while item:
                if item["sn"] != sn:
                    tmp.append(item)
                item = self.process_queue.dequeue()
            for i in tmp:
                self.process_queue.enqueue(i)

            tmp = []
            item = self.priority_queue.dequeue()
            while item:
                if item["sn"] != sn:
                    tmp.append(item)
                item = self.priority_queue.dequeue()
            for i in tmp:
                self.priority_queue.enqueue(i, i.get("priority", 1))

            return {"undone": "add", "booking": op["booking"]}

        elif op["action"] == "process":
            booking = op["booking"]
            booking["processed"] = False
            self.process_queue.enqueue(booking)
            if "priority" in booking:
                self.priority_queue.enqueue(booking, booking["priority"])
            return {"undone": "process", "booking": booking}

        return None

    def traverse_bookings(self):
        return self.bookings_ll.traverse()

# ------------------------
# MemoryStore
# ------------------------
class MemoryStore:
    def __init__(self):
        self._store = {}  # 'YYYY-MM-DD' -> DayStore

    def get_day(self, chart_date):
        if chart_date not in self._store:
            self._store[chart_date] = DayStore()
        return self._store[chart_date]

    def recursive_all_bookings(self):
        dates = sorted(self._store.keys())
        all_bookings = []
        for d in dates:
            for booking in self._store[d].traverse_bookings():
                all_bookings.append(booking)
        return all_bookings

# global singleton
memory_store = MemoryStore()
