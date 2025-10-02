# Do Not modify
class ListNode:
    """
    A node in a singly-linked list.
    """
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def create_linked_list(items):
    if not items:
        return None
    head = ListNode(items[0])
    current = head
    for item in items[1:]:
        current.next = ListNode(item)
        current = current.next
    return head

## can not handle circular linked lists
def print_list(head):
    current = head
    while current:
        print(current.val, end="")
        if current.next:
            print(" -> ", end="")
        current = current.next
    print()

def find_node(head, value):
    # Write your code here
    current = head
    items=[]
    while current:
        if current.val == value:
            items.append(current)
        current = current.next
    return items.pop()
'''
# Example usage:
# A linked list
head = create_linked_list([10, 20, 30, 40, 20, 50])
last_20 = find_node(head, 20)
print(last_20 == head.next.next.next.next.next)
# Expected output: True
print(f"Last node with value 20 is followed by: {last_20.next.val}")
# Expected output: 50
'''


def make_circular(head, value):
    # Write your code here
    end=find_node(head, value)
    if not end:
        return head
    current = head
    while current and current.next:
        current = current.next
    if current:
        current.next = end
    return head



'''
#Example usage:
# Create a list: 10 -> 20 -> 30 -> 40
head = create_linked_list([10, 20, 30, 40])
# Make the *first* node with value 20 the new tail.
circular_head = make_circular(head, 20) # The list becomes 10 -> 20 ->
(cycle to 10). Nodes 30, 40 are discarded.
print(circular_head.next.next == circular_head)
# Expected output: True


'''

def split_linked_list_at(head, value):
    # Write your code here
    pass
