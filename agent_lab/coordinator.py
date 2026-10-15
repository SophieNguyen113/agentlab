from .agents import Agent


class Coordinator:
    """Contains agents and asks each busy agent to perform its task."""

    def __init__(self) -> None:
        self._agents: list[Agent] = []

    @property
    def agents(self) -> tuple[Agent, ...]:
        return tuple(self._agents)

    def add_agent(self, agent: Agent) -> None:
        if agent in self._agents:
            raise ValueError(f"{agent.name} is already registered.")
        self._agents.append(agent)

    def run_all(self) -> list[str]:
        """Call the same overridden method on each assigned agent."""

        results = []
        for agent in self._agents:
            if agent.current_task is not None:
                results.append(agent.perform_task())
        return results
