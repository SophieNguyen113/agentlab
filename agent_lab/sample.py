from .agents import Agent, ResearchAgent, SchedulingAgent, SupportAgent
from .coordinator import Coordinator
from .duck_typing import ReminderBot, TaskPerformer, run_task_performer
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

    print("AGENTLAB FINAL DEMONSTRATION")
    print("-" * 40)

    print("\nEXPLANATION MODE: DYNAMIC METHOD DISPATCH")
    for number, explanation in enumerate(
        coordinator.run_all_with_explanations(), start=1
    ):
        print(f"\nAgent {number}")
        print(explanation.format_steps())

    print("\nDUCK-TYPING COMPARISON")
    reminder_bot = ReminderBot("submit the final project")
    print(f"ReminderBot inherits from Agent: {isinstance(reminder_bot, Agent)}")
    print(
        "ReminderBot matches TaskPerformer behavior: "
        f"{isinstance(reminder_bot, TaskPerformer)}"
    )
    print("It still works because it provides perform_task().")
    print(run_task_performer(reminder_bot))

    print("\nCUSTOM RULE ERRORS")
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

