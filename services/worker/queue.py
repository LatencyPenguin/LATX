from __future__ import annotations
from dataclasses import dataclass
from typing import Callable, Any, List
from core.utils.logger import log


@dataclass
class Task:
    name: str
    payload: dict


class InMemoryQueue:
    def __init__(self) -> None:
        self._items: List[Task] = []

    def push(self, task: Task) -> None:
        self._items.append(task)
        log("debug", "task_queued", name=task.name)

    def pop(self) -> Task | None:
        if not self._items:
            return None
        return self._items.pop(0)


def consume(queue: InMemoryQueue, handler: Callable[[Task], Any]) -> None:
    while True:
        task = queue.pop()
        if not task:
            break
        handler(task)
