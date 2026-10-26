class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        # added prev
        self.prev = None 


class LinkedList:
    def __init__(self):
        self.head = None
        # why not
        self.tail = None

    def append(self, data):
        """Add a node to the end of the list."""
        new_node = Node(data)

        # check if empty
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            return

        # add to the end
        self.tail.next = new_node
        new_node.prev = self.tail
        self.tail = new_node

    def prepend(self, data):
        """Add a node to the beginning of the list."""
        new_node = Node(data)

        # check if empty
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            return

        self.head.prev = new_node
        new_node.next = self.head
        self.head = new_node

    def insert(self, index, data):
        """Insert a node at a specific index."""
        if index < 0:
            raise IndexError("Index out of range")

        if index == 0:
            self.prepend(data)
            return

        # why not
        if index == self.__len__():
            self.append(data)
            return

        current = self.head
        for _ in range(index - 1):
            if current is None:
                raise IndexError("Index out of range")
            current = current.next

        if current is None:
            raise IndexError("Index out of range")

        # changed the next prev to new node, and set prev node next to new node and set new node values
        new_node = Node(data)
        if current.next:
            current.next.prev = new_node
        new_node.next = current.next
        new_node.prev = current
        current.next = new_node

    def delete(self, data):
        """Remove the first node containing data."""
        if self.head is None:
            return False

        if self.head.data == data:
            self.head = self.head.next
            if self.head:
                self.head.prev = None
            else:
                self.tail = None
            return True

        if self.tail.data == data:
            self.tail = self.tail.prev
            if self.tail:
                self.tail.next = None
            else:
                self.tail = None
            return True

        current = self.head

        while current.next is not None:
            if current.next.data == data:
                current.next = current.next.next
                current.next.prev = current
                return True
            current = current.next

        return False

    def search(self, data):
        """Return the index of data, or -1 if not found."""
        current = self.head
        index = 0

        while current is not None:
            if current.data == data:
                return index

            current = current.next
            index += 1

        return -1

    def __len__(self):
        count = 0
        current = self.head

        while current is not None:
            count += 1
            current = current.next

        return count

    def __iter__(self):
        current = self.head

        while current is not None:
            yield current.data
            current = current.next

    def __str__(self):
        return " -> ".join(map(str, self)) + " -> None"


# Example usage
linked_list = LinkedList()

linked_list.append(10)
linked_list.append(20)
linked_list.append(30)
print(linked_list)          # 10 -> 20 -> 30 -> None

linked_list.prepend(5)
print(linked_list)          # 5 -> 10 -> 20 -> 30 -> None

linked_list.insert(2, 15)
print(linked_list)          # 5 -> 10 -> 15 -> 20 -> 30 -> None

linked_list.delete(20)
print(linked_list)          # 5 -> 10 -> 15 -> 30 -> None

print(linked_list.search(15))  # 2
print(len(linked_list))        # 4
print(list(linked_list))       # [5, 10, 15, 30]
