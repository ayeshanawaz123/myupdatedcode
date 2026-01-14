import os
from crewai import Agent, Task, Crew
from crewai_tools import FileReadTool
os.environ["OPENAI_MODEL_NAME"] = "gpt-4o-mini"
read_complaint = FileReadTool(file_path="complaint.txt")
analyzer = Agent(
    role="Complaint Analyzer",
    goal="Understand the customer's problem clearly",
    backstory="You carefully read complaints and identify the core issue.",
    tools=[read_complaint],
    verbose=True
)
responder = Agent(
    role="Customer Support Responder",
    goal="Write a polite and helpful response",
    backstory="You respond professionally and calmly to upset customers.",
    verbose=True
)
reviewer = Agent(
    role="Quality Reviewer",
    goal="Improve tone and clarity of the response",
    backstory="You ensure replies are empathetic and professional.",
    verbose=True
)
analyze_task = Task(
    description="Read the complaint and summarize the customer's main issue.",
    expected_output="Short problem summary",
    agent=analyzer
)
response_task = Task(
    description="Write a customer support reply addressing the issue.",
    expected_output="Draft support response",
    context=[analyze_task], 
    agent=responder
)

review_task = Task(
    description="Review and improve the support reply.",
    expected_output="Final polished support response",
    context=[response_task], 
    agent=reviewer
)
crew = Crew(
    agents=[analyzer, responder, reviewer],
    tasks=[analyze_task, response_task, review_task],
    verbose=True
)
print("Running Customer Support AI...\n")
final_result = crew.kickoff()
print("\nFINAL RESPONSE:")
print(final_result)
