class Stack():
    def __init__(self, limit=120):
        self.stack = []
        self.limit = limit

    # Push function
    def Push(self, data):
        """Add an item to the top of the stack."""
        if len(self.stack) >= self.limit:
            return -1  # Stack is full
        else:
            self.stack.append(data)

    # Pop function
    def Pop(self):
        """Remove and return the top item of the stack."""
        if len(self.stack) <= 0:
            return -1  # Stack is empty
        else:
            return self.stack.pop()

    # Peek function
    def Peek(self):
        """Return the top item of the stack without removing it."""
        if len(self.stack) <= 0:
            return -1  # Stack is empty
        else:
            return self.stack[-1]

    # Show function
    def Show(self):
        """Return the current items in the stack."""
        return self.stack

    # Find function
    def Find(self, item):
        """Find the index of the item in the stack. Returns -1 if not found."""
        try:
            return self.stack.index(item)
        except ValueError:
            return -1  # Item not found

    # Display function
    def Display(self):
        """Print all items in the stack."""
        for i in range(len(self.stack)):
            print(self.stack[i])

    # Replace function
    def Replace(self, last_value, new_value):
        """Replace the first occurrence of last_value with new_value."""
        if last_value in self.stack:
            index = self.stack.index(last_value)
            self.stack[index] = new_value
            return self.stack
        else:
            return -1  # Value not found

# Example usage:
stack = Stack(limit=5)
if __name__ == "__main__":
    stack.Push(10)
    stack.Push(20)
    stack.Push(30)

    print("Current Stack:", stack.Show())  # Output: [10, 20, 30]
    print("Peek:", stack.Peek())            # Output: 30
    print("Pop:", stack.Pop())              # Output: 30
    print("Current Stack after Pop:", stack.Show())  # Output: [10, 20]
    print("Find 20:", stack.Find(20))      # Output: 1
    print("Replace 20 with 25:", stack.Replace(20, 25))  # Output: [10, 25]
    print("Find 20:", stack.Find(20))      # Output: -1
    print("Display Stack:")
    stack.Display()                          # Output: 10, 25
