from .agents import Agent
from .errors import DuplicateAgentError
from .models import DispatchExplanation


class Coordinator:
    """Contains agents and asks each busy agent to perform its task."""

    def __init__(self) -> None:
        self._agents: list[Agent] = []

    @property
    def agents(self) -> tuple[Agent, ...]:
        return tuple(self._agents)

    def add_agent(self, agent: Agent) -> None:
        if agent in self._agents:
            raise DuplicateAgentError(f"{agent.name} is already registered.")
        self._agents.append(agent)

    def run_all(self) -> list[str]:
        """Call the same overridden method on each assigned agent."""

        results = []
        for agent in self._agents:
            if agent.current_task is not None:
                results.append(agent.perform_task())
        return results

    def run_all_with_explanations(self) -> list[DispatchExplanation]:
        """Run busy agents and record how Python selected each method."""

        explanations = []
        for agent in self._agents:
            if agent.current_task is None:
                continue

            actual_class = type(agent)
            defining_class = next(
                class_type
                for class_type in actual_class.__mro__
                if "perform_task" in class_type.__dict__
            )
            lookup_path = tuple(
                class_type.__name__
                for class_type in actual_class.__mro__
                if class_type in (actual_class, Agent)
            )
            result = agent.perform_task()
            explanations.append(
                DispatchExplanation(
                    reference_type="Agent",
                    actual_type=actual_class.__name__,
                    requested_method="perform_task()",
                    lookup_path=lookup_path,
                    selected_method=f"{defining_class.__name__}.perform_task()",
                    result=result,
                )
            )
        return explanations

