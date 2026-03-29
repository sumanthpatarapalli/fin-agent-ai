import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process
from crewai_tools import TavilySearchTool

# ==============================
# Load API Keys
# ==============================
load_dotenv()

if not os.getenv("GROQ_API_KEY"):
    raise ValueError("❌ GROQ_API_KEY not found in .env")

if not os.getenv("TAVILY_API_KEY"):
    raise ValueError("❌ TAVILY_API_KEY not found in .env")

# ==============================
# MODEL (stable for tool usage)
# ==============================
MODEL = "groq/llama-3.3-70b-versatile"

# ==============================
# TOOL
# ==============================
search_tool = TavilySearchTool()

# ==============================
# AGENT 1: Researcher
# ==============================
researcher = Agent(
    role="Market Research Analyst",
    goal="Find latest fintech news about {company}",
    backstory="Expert in fintech and financial analysis",
    tools=[search_tool],
    llm=MODEL,
    verbose=True,
    max_iter=3
)

# ==============================
# AGENT 2: Writer
# ==============================
writer = Agent(
    role="Financial Consultant",
    goal="Write professional investment summary",
    backstory="Consultant who converts research into insights",
    llm=MODEL,
    verbose=True
)

# ==============================
# TASKS
# ==============================
task1 = Task(
    description="""
    Search the internet using the Tavily tool and find the top 3 latest news about {company}.
    You MUST use the search tool.
    Then summarize into 3 bullet points with insights.
    """,
    expected_output="3 bullet points with latest fintech insights",
    agent=researcher
)

task2 = Task(
    description="""
    Based on the research, write a 2-paragraph professional investment memo.
    Include a final recommendation (Buy/Hold/Sell).
    """,
    expected_output="Professional investment memo",
    agent=writer
)

# ==============================
# CREW
# ==============================
crew = Crew(
    agents=[researcher, writer],
    tasks=[task1, task2],
    process=Process.sequential,
    verbose=True
)

# ==============================
# RUN
# ==============================
if __name__ == "__main__":
    try:
        print("🚀 Starting Fin-Agent...\n")

        result = crew.kickoff(inputs={"company": "slice"})

        print("\n\n===== FINAL OUTPUT =====\n")
        print(result)

    except Exception as e:
        print("\n❌ ERROR:")
        print(e)