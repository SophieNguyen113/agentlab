from .agents import ResearchAgent, SchedulingAgent, SupportAgent
from .coordinator import Coordinator
from .models import Task, TaskType


def run_demo() -> None:
    coordinator = Coordinator()

    researcher = ResearchAgent("Riley")
    scheduler = SchedulingAgent("Sam")
    supporter = SupportAgent("Taylor")

    for agent in (researcher, scheduler, supporter):
        coordinator.add_agent(agent)

    researcher.assign_task(
        Task(
            "Python inheritance",
            TaskType.RESEARCH,
            "how subclasses reuse and override methods",
        )
    )
    scheduler.assign_task(
        Task(
            "Project meeting",
            TaskType.SCHEDULING,
            "a 30-minute meeting with the project team",
        )
    )
    supporter.assign_task(
        Task(
            "Login problem",
            TaskType.SUPPORT,
            "a user who cannot sign in",
        )
    )

    print("AGENTLAB DEMONSTRATION")
    print("-" * 40)
    for result in coordinator.run_all():
        print(result)

    print("\nOOP demonstration:")
    for agent in coordinator.agents:
        print(
            f"Agent reference -> actual object: {type(agent).__name__}; "
            f"selected method: {type(agent).__name__}.perform_task()"
        )

    print("\nHandled rule errors:")
    try:
        researcher.assign_task(
            Task("Book a room", TaskType.SCHEDULING, "a classroom for Friday")
        )
    except ValueError as error:
        print(f"Unsupported task: {error}")

    researcher.assign_task(
        Task("OOP concepts", TaskType.RESEARCH, "encapsulation and polymorphism")
    )
    try:
        researcher.assign_task(
            Task("Python classes", TaskType.RESEARCH, "class and object examples")
        )
    except RuntimeError as error:
        print(f"Busy agent: {error}")
