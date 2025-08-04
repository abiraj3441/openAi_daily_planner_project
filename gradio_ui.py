import gradio as gr
from planner_config import create_crew

def generate_plan(user_input):
    crew = create_crew(user_input)
    result = crew.kickoff()
    return result

gr.Interface(
    fn=generate_plan,
    inputs=gr.Textbox(lines=10, placeholder="Enter your tasks, goals, habits, and meetings..."),
    outputs="text",
    title="🧠 Intelligent Daily Planner Assistant",
    description="Your personalized AI planner for focus and productivity!"
).launch()