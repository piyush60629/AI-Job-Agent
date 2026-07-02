from agents.base_agent import BaseAgent


class HelloAgent(BaseAgent):
    def __init__(self):
        super().__init__("Hello Agent")

    def execute(self, task: str):
        return f"{self.name} received task: {task}"