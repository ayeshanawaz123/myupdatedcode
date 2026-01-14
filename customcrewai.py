import os
os.environ["OPENAI_API_KEY"] = ""  # replace with your key

from crewai import Agent, Task, Crew
from crewai.tools import BaseTool
class MySentimentTool(BaseTool):
    name: str = "sentiment_checker"
    description: str = "Returns 'positive' or 'neutral' for a given text"
    def _run(self, text: str) -> str:
        positive_words = ["good", "great", "excellent", "positive", "amazing", "wonderful",
            "congratulations", "successful", "remarkable", "incredible",
            "inspiring", "impressive", "exciting"]
        if any(word in text.lower() for word in positive_words):
            return "positive"
        return "neutral"
sentiment_tool = MySentimentTool()
research_agent = Agent(
    role="Research Agent",
    goal="Provide company profile",
    backstory="Summarizes company info accurately",
    verbose=True
)
email_agent = Agent(
    role="Email Agent",
    goal="Write emails and validate sentiment",
    backstory="Always verifies tone using tools",
    verbose=True
)
company_task = Task(
    description=(
        "Summarize {company_name} including:\n"
        "- Company name\n"
        "- CEO\n"
        "- Industry\n"
        "- One milestone\n\n"
        "Return the summary as plain text."
    ),
    expected_output="A plain-text company summary with name, CEO, industry, and milestone",
    agent=research_agent
)
email_task = Task(
    description=(
        "Using the company summary, perform the following steps STRICTLY:\n\n"
        "STEP 1: Write Email 1 to {CEO_name} about {milestone}.\n"
        "STEP 2: CALL the sentiment_checker tool on Email 1.\n"
        "STEP 3: Write Email 2 to {CEO_name} about {milestone}.\n"
        "STEP 4: CALL the sentiment_checker tool on Email 2.\n\n"
        "FINAL OUTPUT FORMAT (MUST MATCH EXACTLY):\n"
        "Email 1:\n"
        "<email text>\n"
        "Sentiment: <positive or neutral>\n\n"
        "Email 2:\n"
        "<email text>\n"
        "Sentiment: <positive or neutral>\n\n"
        "DO NOT add explanations. DO NOT change labels."
    ),
    expected_output="Two emails with sentiment results in the specified format",
    tools=[sentiment_tool],
    agent=email_agent
)
crew = Crew(
    agents=[research_agent, email_agent],
    tasks=[company_task, email_task],
    verbose=True
)
result = crew.kickoff(
    inputs={
        "company_name": "OpenAI",
        "CEO_name": "Sam Altman",
        "milestone": "GPT-4 launch"
    }
)
print("\n====== FINAL OUTPUT ======\n")
print(result)
