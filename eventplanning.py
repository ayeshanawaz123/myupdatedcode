import os
os.environ["OPENAI_API_KEY"] = ""  # replace with your key
import os
from pydantic import BaseModel
from crewai import Agent, Task, Crew
venue_coordinator = Agent(
    role="Venue Coordinator",
    goal="Identify a suitable venue based on event requirements",
    verbose=True,
    backstory=(
        "You specialize in selecting venues that match event size, "
        "budget, and theme using logical reasoning and assumptions."
    )
)
logistics_manager = Agent(
    role="Logistics Manager",
    goal="Plan catering and equipment for the event",
    verbose=True,
    backstory=(
        "You carefully plan logistics such as food, seating, "
        "audio-visual equipment, and schedules."
    )
)

marketing_agent = Agent(
    role="Marketing and Communications Agent",
    goal="Promote the event and engage potential attendees",
    verbose=True,
    backstory=(
        "You design realistic marketing strategies "
        "without relying on live internet data."
    )
)
class VenueDetails(BaseModel):
    name: str
    address: str
    capacity: int
    booking_status: str
venue_task = Task(
    description=(
        "Propose a suitable venue in {event_city} for a "
        "{event_topic}. Make reasonable assumptions."
    ),
    expected_output="Venue details in structured format.",
    output_json=VenueDetails,
    output_file="venue_details.json",
    human_input=True,
    agent=venue_coordinator
)

logistics_task = Task(
    description=(
        "Plan catering and equipment for {expected_participants} "
        "participants on {tentative_date}."
    ),
    expected_output="Logistics plan confirmation.",
    async_execution=False,
    human_input=True,
    agent=logistics_manager
)

marketing_task = Task(
    description=(
        "Create a marketing plan to attract "
        "{expected_participants} attendees "
        "to the {event_topic}."
    ),
    expected_output="Marketing report in markdown format.",
    async_execution=True,
    output_file="marketing_report.md",
    agent=marketing_agent
)
event_management_crew = Crew(
    agents=[
        venue_coordinator,
        logistics_manager,
        marketing_agent
    ],
    tasks=[
        venue_task,
        logistics_task,
        marketing_task
    ],
    verbose=True
)
event_details = {
    "event_topic": "Tech Innovation Conference",
    "event_city": "San Francisco",
    "tentative_date": "2024-09-15",
    "expected_participants": 500,
    "budget": 20000
}
event_management_crew.kickoff(inputs=event_details)
