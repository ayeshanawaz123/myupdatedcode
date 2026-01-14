import os
os.environ["OPENAI_API_KEY"] = ""  # replace with your key
from crewai import Agent, Task, Crew
agent = Agent(
    role="AI Helper",
    goal="Explain AI agents simply",
    backstory="You explain things in easy English",
    verbose=True
)
task = Task(
    description="What is an AI agent?",
    agent=agent,
    expected_output="A simple explanation of what an AI agent is in easy English"
)
crew = Crew(
    agents=[agent],
    tasks=[task],
    verbose=True
)
result = crew.kickoff()
print("\nFINAL OUTPUT:\n", result)
