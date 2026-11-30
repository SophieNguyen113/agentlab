class AgentLabError(Exception):
    """Base class for errors that come from AgentLab rules."""


class BusyAgentError(AgentLabError, RuntimeError):
    """Raised when an agent receives work while already busy."""


class UnsupportedTaskError(AgentLabError, ValueError):
    """Raised when an agent receives the wrong task category."""


class MissingTaskError(AgentLabError, RuntimeError):
    """Raised when an agent tries to work without an assigned task."""


class DuplicateAgentError(AgentLabError, ValueError):
    """Raised when a coordinator receives the same agent twice."""
