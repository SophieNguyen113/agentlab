from dataclasses import dataclass
from enum import Enum


class TaskType(Enum):
    """Categories used to match tasks with specialized agents."""

    RESEARCH = "research"
    SCHEDULING = "scheduling"
    SUPPORT = "support"


class AgentStatus(Enum):
    """Possible states of an agent."""

    IDLE = "idle"
    BUSY = "busy"


@dataclass(frozen=True)
class Task:
    """A unit of work assigned to an agent."""

    title: str
    task_type: TaskType
    details: str

    def __post_init__(self) -> None:
        if not self.title.strip():
            raise ValueError("Task title cannot be empty.")
        if not self.details.strip():
            raise ValueError("Task details cannot be empty.")
