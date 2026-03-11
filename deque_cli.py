#!/usr/bin/env python3
"""Double-ended queue operations from stdin."""
import sys, collections
d = collections.deque()
for line in sys.stdin:
    parts = line.strip().split(None, 1)
    if not parts: continue
    cmd = parts[0]
    if cmd == 'push_back': d.append(parts[1])
    elif cmd == 'push_front': d.appendleft(parts[1])
    elif cmd == 'pop_back': print(d.pop() if d else '(empty)')
    elif cmd == 'pop_front': print(d.popleft() if d else '(empty)')
    elif cmd == 'peek': print(f"front={d[0]}, back={d[-1]}" if d else '(empty)')
    elif cmd == 'show': print(list(d))
    elif cmd == 'size': print(len(d))
