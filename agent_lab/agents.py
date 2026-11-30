from abc import ABC, abstractmethod

from .errors import BusyAgentError, MissingTaskError, UnsupportedTaskError
from .models import AgentStatus, Task, TaskType


class Agent(ABC):
    """Parent class containing behavior shared by every agent."""

    supported_task_type: TaskType

    def __init__(self, name: str) -> None:
        if not name.strip():
            raise ValueError("Agent name cannot be empty.")

        self._name = name
        self._status = AgentStatus.IDLE
        self._current_task: Task | None = None
        self._task_history: list[Task] = []

    @property
    def name(self) -> str:
        return self._name

    @property
    def status(self) -> AgentStatus:
        return self._status

    @property
    def current_task(self) -> Task | None:
        return self._current_task

    @property
    def task_history(self) -> tuple[Task, ...]:
        """Return an immutable view so callers cannot edit internal history."""

        return tuple(self._task_history)

    def assign_task(self, task: Task) -> None:
        """Assign a supported task when the agent is available."""

        if self._status is AgentStatus.BUSY:
            raise BusyAgentError(f"{self._name} is already busy.")
        if task.task_type is not self.supported_task_type:
            raise UnsupportedTaskError(
                f"{type(self).__name__} does not support "
                f"{task.task_type.value} tasks."
            )

        self._current_task = task
        self._status = AgentStatus.BUSY

    @abstractmethod
    def perform_task(self) -> str:
        """Perform the assigned task using subclass-specific behavior."""

    def _finish_current_task(self, result: str) -> str:
        """Record the completed task and return the agent to idle."""

        if self._current_task is None:
            raise MissingTaskError(f"{self._name} has no assigned task.")

        self._task_history.append(self._current_task)
        self._current_task = None
        self._status = AgentStatus.IDLE
        return result

    def _require_current_task(self) -> Task:
        if self._current_task is None:
            raise MissingTaskError(f"{self._name} has no assigned task.")
        return self._current_task


class ResearchAgent(Agent):
    """Agent that turns a research request into a small research plan."""

    supported_task_type = TaskType.RESEARCH

    def perform_task(self) -> str:
        task = self._require_current_task()
        result = (
            f"{self.name} researched '{task.title}': identify reliable sources, "
            f"compare key facts, and summarize {task.details}."
        )
        return self._finish_current_task(result)


class SchedulingAgent(Agent):
    """Agent that turns a scheduling request into an ordered plan."""

    supported_task_type = TaskType.SCHEDULING

    def perform_task(self) -> str:
        task = self._require_current_task()
        result = (
            f"{self.name} scheduled '{task.title}': check availability, "
            f"choose a time, and confirm {task.details}."
        )
        return self._finish_current_task(result)


class SupportAgent(Agent):
    """Agent that turns a support request into troubleshooting steps."""

    supported_task_type = TaskType.SUPPORT

    def perform_task(self) -> str:
        task = self._require_current_task()
        result = (
            f"{self.name} handled '{task.title}': gather the problem details, "
            f"check common causes, and resolve {task.details}."
        )
        return self._finish_current_task(result)

