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


@dataclass(frozen=True)
class DispatchExplanation:
    """A record showing how Python selected an overridden method."""

    reference_type: str
    actual_type: str
    requested_method: str
    lookup_path: tuple[str, ...]
    selected_method: str
    result: str

    def format_steps(self) -> str:
        """Return a readable, step-by-step explanation for the console."""

        path = " -> ".join(self.lookup_path)
        return "\n".join(
            (
                f"1. Reference type: {self.reference_type}",
                f"2. Actual object type: {self.actual_type}",
                f"3. Requested method: {self.requested_method}",
                f"4. Method lookup path: {path}",
                f"5. Selected method: {self.selected_method}",
                f"6. Result: {self.result}",
            )
        )

