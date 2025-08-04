from planner_config import create_crew

def run_planner():
    user_input = input("Enter your to-dos, meetings, habits, and goals: ")
    crew = create_crew(user_input)
    result = crew.kickoff()
    print("\n✅ Personalized Daily Plan:\n")
    print(result)

if __name__ == "__main__":
    run_planner()