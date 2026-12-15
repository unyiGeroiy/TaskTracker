from dataclasses import dataclass
from enum import Enum


class Status(Enum):
    NEW = "new"
    IN_PROGRESS = "in_progress"
    DONE = "done"


class Priority(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


@dataclass
class Task:
    name: str
    description: str = ""
    status: Status = Status.NEW
    priority: Priority = Priority.MEDIUM

    def move_to(self, new_status: Status) -> None:
        self.status = new_status


work = Task("Clean", "I need to clean my car")
study = Task("Study prog", status=Status.IN_PROGRESS, priority=Priority.HIGH)

study.move_to(Status.DONE)

print(work)
print(study)
