import unittest

from agent_lab import (
    AgentStatus,
    Coordinator,
    ResearchAgent,
    SchedulingAgent,
    SupportAgent,
    Task,
    TaskType,
)


class AgentLabTests(unittest.TestCase):
    def test_research_agent_completes_task_and_records_history(self) -> None:
        agent = ResearchAgent("Riley")
        task = Task("OOP", TaskType.RESEARCH, "inheritance")

        agent.assign_task(task)
        result = agent.perform_task()

        self.assertIn("researched", result)
        self.assertEqual(agent.status, AgentStatus.IDLE)
        self.assertIsNone(agent.current_task)
        self.assertEqual(agent.task_history, (task,))

    def test_each_subclass_overrides_perform_task(self) -> None:
        agents_and_tasks = [
            (
                ResearchAgent("Riley"),
                Task("Topic", TaskType.RESEARCH, "facts"),
                "researched",
            ),
            (
                SchedulingAgent("Sam"),
                Task("Meeting", TaskType.SCHEDULING, "Tuesday"),
                "scheduled",
            ),
            (
                SupportAgent("Taylor"),
                Task("Error", TaskType.SUPPORT, "login issue"),
                "handled",
            ),
        ]

        for agent, task, expected_word in agents_and_tasks:
            with self.subTest(agent=type(agent).__name__):
                agent.assign_task(task)
                self.assertIn(expected_word, agent.perform_task())

    def test_agent_rejects_unsupported_task_type(self) -> None:
        agent = ResearchAgent("Riley")
        task = Task("Meeting", TaskType.SCHEDULING, "tomorrow")

        with self.assertRaisesRegex(ValueError, "does not support scheduling"):
            agent.assign_task(task)

    def test_busy_agent_rejects_second_task(self) -> None:
        agent = ResearchAgent("Riley")
        agent.assign_task(Task("First", TaskType.RESEARCH, "one"))

        with self.assertRaisesRegex(RuntimeError, "already busy"):
            agent.assign_task(Task("Second", TaskType.RESEARCH, "two"))

    def test_agent_without_task_cannot_perform_work(self) -> None:
        with self.assertRaisesRegex(RuntimeError, "no assigned task"):
            SupportAgent("Taylor").perform_task()

    def test_coordinator_uses_polymorphism_to_run_all_agents(self) -> None:
        coordinator = Coordinator()
        researcher = ResearchAgent("Riley")
        scheduler = SchedulingAgent("Sam")
        supporter = SupportAgent("Taylor")

        researcher.assign_task(Task("A", TaskType.RESEARCH, "facts"))
        scheduler.assign_task(Task("B", TaskType.SCHEDULING, "a meeting"))
        supporter.assign_task(Task("C", TaskType.SUPPORT, "an issue"))

        for agent in (researcher, scheduler, supporter):
            coordinator.add_agent(agent)

        results = coordinator.run_all()

        self.assertEqual(len(results), 3)
        self.assertTrue(all(agent.status is AgentStatus.IDLE for agent in coordinator.agents))

    def test_coordinator_rejects_duplicate_agent(self) -> None:
        coordinator = Coordinator()
        agent = ResearchAgent("Riley")
        coordinator.add_agent(agent)

        with self.assertRaisesRegex(ValueError, "already registered"):
            coordinator.add_agent(agent)

    def test_task_requires_title_and_details(self) -> None:
        with self.assertRaisesRegex(ValueError, "title"):
            Task("   ", TaskType.RESEARCH, "facts")
        with self.assertRaisesRegex(ValueError, "details"):
            Task("Topic", TaskType.RESEARCH, "   ")


if __name__ == "__main__":
    unittest.main()
    