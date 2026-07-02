from abc import ABC, abstractmethod


class BaseAgent(ABC):
    """
    Abstract base class for all agents.
    Every future agent will inherit from this.
    """

    def __init__(self, name: str):
        self.name = name

    @abstractmethod
    def execute(self, task: str):
        """
        Every agent must implement this method.
        """
        pass