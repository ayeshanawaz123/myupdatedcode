import os
os.environ["OPENAI_API_KEY"] = ""
from crewai import Agent
from crewai import Task
from crewai import Crew, Process
from langchain_openai import ChatOpenAI
schedule_agent = Agent(
    role="Schedule Planner",
    goal="Create an effective daily study schedule for students",
    backstory="Expert in time management who organizes daily routines efficiently.",
    verbose=True,
    allow_delegation=True
)

subject_agent = Agent(
    role="Subject Priority Analyzer",
    goal="Arrange subjects according to priority and difficulty",
    backstory="Specialist in academic planning who helps students focus on important subjects first.",
    verbose=True,
    allow_delegation=True
)

strategy_agent = Agent(
    role="Study Strategy Designer",
    goal="Create effective study strategies for students",
    backstory="Designs smart study techniques like Pomodoro and revision planning.",
    verbose=True,
    allow_delegation=True
)

wellness_agent = Agent(
    role="Wellness & Motivation Advisor",
    goal="Motivate students and prevent burnout",
    backstory="Focuses on mental health, motivation, and healthy study habits.",
    verbose=True,
    allow_delegation=True
)
analyze_free_hours_task = Task(
    description=(
        "Analyze the student's available free hours in a day and "
        "identify suitable time slots for studying without overload."
    ),
    expected_output=(
        "A clear breakdown of available study time and recommended time slots."
    ),
    agent=schedule_agent
)
rank_subjects_task = Task(
    description=(
        "Rank the student's subjects based on priority, difficulty, "
        "and upcoming exams."
    ),
    expected_output=(
        "A prioritized list of subjects from highest to lowest importance."
    ),
    agent=subject_agent
)
create_study_plan_task = Task(
    description=(
        "Create an effective daily study plan using the available time "
        "and subject priorities."
    ),
    expected_output=(
        "A structured daily study plan with time allocation for each subject."
    ),
    agent=strategy_agent
)
adjust_for_health_task = Task(
    description=(
        "Review the study plan and adjust it to prevent burnout by "
        "adding breaks, rest time, and motivational guidance."
    ),
    expected_output=(
        "A healthy and balanced study plan with breaks and motivation tips."
    ),
    agent=wellness_agent
)
study_planner_crew = Crew(
    agents=[
        schedule_agent,
        subject_agent,
        strategy_agent,
        wellness_agent
    ],
    tasks=[
        analyze_free_hours_task,
        rank_subjects_task,
        create_study_plan_task,
        adjust_for_health_task
    ],
    process=Process.hierarchical,
    manager_llm=ChatOpenAI(
        model="gpt-3.5-turbo",
        temperature=0.7
    ),
    verbose=True
)

inputs = {
    "free_hours": "5",
    "subjects": ["Math", "Operating Systems", "English"],
    "exam_in_days": "7",
    "stress_level": "medium",
    "sleep_hours": "7"
}
result = study_planner_crew.kickoff(inputs=inputs)
print(result)

