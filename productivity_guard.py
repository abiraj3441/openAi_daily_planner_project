from crewai import Agent

class ProductivityGuard:
    def create(self):
        return Agent(
            role='Productivity Guard',
            goal='Suggest how to block distractions and stay focused',
            backstory='Helps block websites and advises on focus strategies',
            allow_delegation=True,
            verbose=True
        )