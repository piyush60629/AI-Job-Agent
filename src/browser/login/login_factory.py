from browser.login.linkedin import LinkedInLogin
from browser.login.naukri import NaukriLogin


class LoginFactory:

    @staticmethod
    def get_login(portal):

        portal = portal.lower()

        if portal == "linkedin":
            return LinkedInLogin()

        elif portal == "naukri":
            return NaukriLogin()

        raise Exception(f"Unsupported portal: {portal}")