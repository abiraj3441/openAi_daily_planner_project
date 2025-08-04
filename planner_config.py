from crewai import Crew
from planner_agents.input_collector import InputCollector
from planner_agents.scheduler import Scheduler
from planner_agents.reminder_setter import ReminderSetter
from planner_agents.productivity_guard import ProductivityGuard
from crewai.task import Task

def create_crew(user_input: str):
    input_agent = InputCollector().create()
    scheduler_agent = Scheduler().create()
    reminder_agent = ReminderSetter().create()
    blocker_agent = ProductivityGuard().create()

    tasks = [
        Task(description="Understand user input and extract all relevant tasks, goals, habits, and meetings.", agent=input_agent),
        Task(description="Create a personalized daily plan from the input with realistic time blocks.", agent=scheduler_agent),
        Task(description="Generate reminders and suggest optimal notification times for each task.", agent=reminder_agent),
        Task(description="List ways to block distractions and tools that can help user stay focused.", agent=blocker_agent),
    ]

    crew = Crew(
        agents=[input_agent, scheduler_agent, reminder_agent, blocker_agent],
        tasks=tasks,
        verbose=True
    )
    return crew