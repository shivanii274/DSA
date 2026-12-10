class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

arr = list(map(int, input("Enter linked list elements: ").split()))


head = Node(arr[0])
temp = head

for i in range(1, len(arr)):
    temp.next = Node(arr[i])
    temp = temp.next

count = 0
temp = head

while temp is not None:
    count += 1
    temp = temp.next

print("Length of Linked List:", count)