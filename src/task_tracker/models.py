from dataclasses import dataclass
from datetime import UTC, date, datetime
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
    completed_at: datetime | None = None
    due_date: date | None = None

    def move_to(self, new_status: Status) -> None:
        self.status = new_status
        if new_status == Status.DONE:
            self.completed_at = datetime.now(UTC)
        else:
            self.completed_at = None

    def __post_init__(self) -> None:
        self.name = self.name.strip()
        if not self.name:
            raise ValueError("Название не может быть пустым")

    def is_overdue(self, today: date) -> bool:
        if self.due_date is None:
            return False
        if self.status == Status.DONE:
            return False
        return today > self.due_date
