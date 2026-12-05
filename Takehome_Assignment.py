from functools import reduce

class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = float(balance)

    def deposit(self, amount: float):
        amt = float(amount)
        if amt > 0.0:
            self.balance = float(self.balance) + amt

    def withdraw(self, amount: float):
        amt = float(amount)
        if amt > 0.0 and float(self.balance) >= amt:
            self.balance = float(self.balance) - amt

    def get_balance(self):
        return float(self.balance)

    def __str__(self):
        return f"Account Holder: {self.account_holder}, Balance: ${float(self.balance):.2f}"

class SavingsAccount(BankAccount):
    def apply_interest(self):
        bal = float(self.balance)
        if bal <= 1000.0:
            rate = 0.03
        elif bal <= 5000.0:
            rate = 0.05
        else:
            rate = 0.07
        self.balance = float(bal + bal * rate)

    def __str__(self):
        return f"Savings Account ({self.account_holder}) - Balance: ${float(self.balance):.2f}"

class CheckingAccount(BankAccount):
    OVERDRAFT_LIMIT = -500.0
    OVERDRAFT_FEE = 25.0

    def withdraw(self, amount: float):
        amt = float(amount)
        if amt > 0.0:
            tentative = float(self.balance) - amt
            if tentative < 0.0:
                tentative -= self.OVERDRAFT_FEE
            if tentative < self.OVERDRAFT_LIMIT:
                print("Overdraft limit exceeded")
            else:
                self.balance = float(tentative)
                if self.balance < 0.0:
                    print(f"New balance: ${self.balance:.2f} "f"(includes overdraft and ${self.OVERDRAFT_FEE:.2f} fee)")

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def find_cycle_length(head):
    if head is None or head.next is None:
        return -1
    slow = head
    fast = head
    meeting_node = None
    while fast is not None and fast.next is not None and meeting_node is None:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            meeting_node = slow
    if meeting_node is None:
        return -1
    length = 1
    current = meeting_node.next
    while current is not meeting_node:
        length += 1
        current = current.next
    return length

def findSmallestIndex(nums, target):
    min_after = float("inf")
    ans = -1
    for i in range(len(nums) - 2, -1, -1):
        if nums[i + 1] < min_after:
            min_after = nums[i + 1]
        if min_after > target:
            ans = i
    return ans

def process_pipeline(funcs):
    def apply_pipeline(L):
        return list(map(lambda x: reduce(lambda val, fn: fn(val), funcs, x),L,))
    return apply_pipeline

if __name__ == "__main__":
    s1 = SavingsAccount("John Doe", 800)
    s1.apply_interest()
    assert round(s1.get_balance(), 2) == 824.0
    s2 = SavingsAccount("Jane Smith", 1500)
    s2.apply_interest()
    assert round(s2.get_balance(), 2) == 1575.0
    s3 = SavingsAccount("High Saver", 6000)
    s3.apply_interest()
    assert round(s3.get_balance(), 2) == 6420.0
    c1 = CheckingAccount("Alex Lee", 50)
    c1.withdraw(100)  # -75.0
    assert c1.get_balance() == -75.0
    c1.withdraw(300)  # -400.0
    assert c1.get_balance() == -400.0
    c1.withdraw(125)  # Overdraft limit exceeded
    assert c1.get_balance() == -400.0
    node1 = ListNode(1)
    node2 = ListNode(2)
    node3 = ListNode(3)
    node4 = ListNode(4)
    node5 = ListNode(5)
    node1.next = node2
    node2.next = node3
    node3.next = node4
    node4.next = node5
    node5.next = node3
    assert find_cycle_length(node1) == 3
    no_cycle_head = ListNode(1, ListNode(2, ListNode(3)))
    assert find_cycle_length(no_cycle_head) == -1
    assert find_cycle_length(None) == -1
    assert findSmallestIndex([1, 2, 5, 6, 7], 4) == 1
    assert findSmallestIndex([1, 3, 5, 7], 8) == -1
    assert findSmallestIndex([1, 2, 3, 4, 5], 5) == -1
    assert findSmallestIndex([], 0) == -1
    pipe = process_pipeline([lambda x: x + 1, lambda x: x * 10])
    assert pipe([1, 2]) == [20, 30]
    empty_pipe = process_pipeline([])
    assert empty_pipe([1, 2, 3]) == [1, 2, 3]
    print("All assertions passed!")