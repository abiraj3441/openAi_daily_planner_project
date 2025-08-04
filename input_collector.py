from crewai import Agent

class InputCollector:
    def create(self):
        return Agent(
            role='Input Collector',
            goal='Collect the user’s tasks, meetings, habits, and goals',
            backstory='Expert in understanding user preferences and extracting daily inputs',
            allow_delegation=False,
            verbose=True
        )