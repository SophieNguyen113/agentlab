# AgentLab

AgentLab is a small command-line simulator that demonstrates object-oriented
programming through software agents. It is based on the CSC 4330 project
proposal, *Visualizing Object-Oriented Concepts Through Software Agents*.

## Concepts demonstrated

- **Classes and objects:** agents and tasks are objects.
- **Encapsulation:** agent state changes through methods instead of direct edits.
- **Inheritance:** specialized agents inherit common behavior from `Agent`.
- **Method overriding:** every specialized agent defines `perform_task()`.
- **Polymorphism:** the coordinator calls the same method on different agents.
- **Composition:** `Coordinator` contains and manages agent objects.
- **Type checking:** task categories use an enum, and invalid assignments raise errors.
- **Dynamic method dispatch:** explanation mode shows the reference type, actual
  object type, method lookup path, and selected implementation.
- **Duck typing:** an unrelated `ReminderBot` works because it provides the
  required `perform_task()` behavior.

## Project structure

```text
agentlab/
├── agent_lab/
│   ├── __init__.py
│   ├── agents.py
│   ├── coordinator.py
│   ├── duck_typing.py
│   ├── errors.py
│   ├── models.py
│   └── sample.py
├── tests/
│   └── test_agent_lab.py
├── main.py
└── README.md
```

## Run the demonstration

From the `agentlab` folder:

```bash
python3 main.py
```

The final demonstration creates three agents and turns dynamic method dispatch
into six visible steps. It then compares inheritance with Python duck typing
and shows two handled rule errors.

Explanation mode displays:

1. the `Agent` reference type,
2. the actual subclass,
3. the requested method,
4. the lookup path,
5. the selected overridden method, and
6. the result.

The displayed `Agent` reference type comes from the coordinator's
`list[Agent]` design. The actual object still keeps its subclass type at
runtime, which is why Python can select the overridden method.

## Inheritance and duck typing

The specialized agents inherit from `Agent`, so they reuse shared task and
status behavior. `ReminderBot` does not inherit from `Agent`. Python can still
pass it to `run_task_performer()` because it has a compatible `perform_task()`
method. This is duck typing: the available behavior matters more than the
declared parent class.

## Run the tests

```bash
python3 -m unittest discover -s tests -v
```

The final suite contains 12 tests and uses only the Python standard library.

