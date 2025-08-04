from crewai import Agent

class ReminderSetter:
    def create(self):
        return Agent(
            role='Reminder Setter',
            goal='Set reminders for tasks and meetings throughout the day',
            backstory='Automation expert who sets calendar reminders and notifications',
            allow_delegation=True,
            verbose=True
        )