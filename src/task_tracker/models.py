from dataclasses import dataclass
from enum import Enum
from datetime import datetime, timezone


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
    completed_at: datetime | None = None

    def move_to(self, new_status: Status) -> None:
        self.status = new_status
        if new_status == Status.DONE:
            self.completed_at = datetime.now(timezone.utc)
        else:
            self.completed_at = None
