from abc import ABC, abstractmethod

class Strategy(ABC):
    """
    All strategies share the same interface: run(task) -> str.
    Swap strategies without changing any other code.
    """
    @abstractmethod
    def run(self, task: str) -> str:
        """Execute the task and return a result string."""
