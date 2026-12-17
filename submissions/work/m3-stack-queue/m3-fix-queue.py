
from collections import deque

queue = deque()

queue.append("Asha")
queue.append("Ravi")
queue.append("Meena")

print("Serving", queue.popleft())
print("Serving", queue.popleft())
print("Serving", queue.popleft())
