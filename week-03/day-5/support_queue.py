from collections import deque


def simulate(events: list[str]) -> list[str]:
    """
    Simulate a support center with VIP and Normal queues.

    VIP customers have priority, but after every 3 consecutive
    VIP services, one Normal customer must be served if available.

    Time Complexity: O(n * q) in the worst case,
    where n is the number of events and q is the queue size.
    Space Complexity: O(n).

    Args:
        events: A list of support center events.

    Returns:
        A list of log messages.
    """
    vip = deque()
    normal = deque()

    logs = []
    vip_streak = 0

    for event in events:
        parts = event.split()

        if not parts:
            raise ValueError("empty event")

        command = parts[0]

        if command == "arrive":
            if len(parts) == 2:
                name = parts[1]
                normal.append(name)
                logs.append(f"{name} arrived in normal queue")

            elif len(parts) == 3 and parts[2] == "vip":
                name = parts[1]
                vip.append(name)
                logs.append(f"{name} arrived in VIP queue")

            else:
                raise ValueError("invalid arrive event")

        elif command == "serve":
            if vip_streak >= 3 and normal:
                name = normal.popleft()
                vip_streak = 0
                logs.append(f"served {name} from normal")

            elif vip:
                name = vip.popleft()
                vip_streak += 1
                logs.append(f"served {name} from VIP")

            elif normal:
                name = normal.popleft()
                vip_streak = 0
                logs.append(f"served {name} from normal")

            else:
                logs.append("idle")

        elif command == "leave":
            if len(parts) != 2:
                raise ValueError("invalid leave event")

            name = parts[1]

            if name in vip:
                vip.remove(name)
                logs.append(f"{name} left VIP queue")

            elif name in normal:
                normal.remove(name)
                logs.append(f"{name} left normal queue")

            else:
                logs.append(f"{name} not in queue")

        elif command == "status":
            logs.append(f"VIP: {list(vip)} | Normal: {list(normal)}")

        else:
            raise ValueError(f"unknown event: {command}")

    return logs