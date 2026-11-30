from typing import Protocol, runtime_checkable


@runtime_checkable
class TaskPerformer(Protocol):
    """Any object with perform_task() matches this structural type."""

    def perform_task(self) -> str:
        """Perform one unit of work and return a result."""

        ...


class ReminderBot:
    """An unrelated class that does not inherit from Agent."""

    def __init__(self, reminder: str) -> None:
        self._reminder = reminder

    def perform_task(self) -> str:
        return f"ReminderBot sent reminder: {self._reminder}."


def run_task_performer(worker: TaskPerformer) -> str:
    """Use behavior instead of inheritance to accept a worker."""

    return worker.perform_task()
