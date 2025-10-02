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
    pass

def make_circular(head, value):
    # Write your code here
    pass

def split_linked_list_at(head, value):
    # Write your code here
    pass