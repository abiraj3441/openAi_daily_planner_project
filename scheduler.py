from crewai import Agent

class Scheduler:
    def create(self):
        return Agent(
            role='Smart Scheduler',
            goal='Create a daily schedule with time blocks for tasks, habits, and goals',
            backstory='Experienced productivity coach who makes effective day plans',
            allow_delegation=True,
            verbose=True
        )