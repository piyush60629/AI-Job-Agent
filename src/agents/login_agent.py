from agents.base_agent import BaseAgent
from browser.login.login_factory import LoginFactory


class LoginAgent(BaseAgent):

    def __init__(self):
        super().__init__("Login Agent")

    def execute(self, portal):

        login = LoginFactory.get_login(portal)

        login.login(None)