from agents.login_agent import LoginAgent


def main():

    agent = LoginAgent()

    agent.execute("naukri")

    agent.execute("linkedin")


if __name__ == "__main__":
    main()