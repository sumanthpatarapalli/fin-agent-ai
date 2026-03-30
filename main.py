import os
from crewai import Agent, Task, Crew, Process
from crewai_tools import TavilySearchTool

def run_fin_agent(company: str):
    MODEL = "groq/llama-3.3-70b-versatile"

    search_tool = TavilySearchTool(
        api_key=os.getenv("TAVILY_API_KEY")
    )

    # Agent 1
    researcher = Agent(
        role="Market Research Analyst",
        goal="Find latest financial and business news about {company}",
        backstory="Expert in financial markets",
        tools=[search_tool],
        llm=MODEL,
        verbose=False
    )

    # Agent 2
    writer = Agent(
        role="Financial Consultant",
        goal="Create structured investment report for {company}",
        backstory="Professional advisor",
        llm=MODEL,
        verbose=False
    )

    # Task 1
    task1 = Task(
        description="""
Find top 3 latest news about {company}.

Return only:
- Bullet 1
- Bullet 2
- Bullet 3
""",
        expected_output="3 bullet points",
        agent=researcher
    )

    # Task 2 (STRICT FORMAT)
    task2 = Task(
        description="""
You are a financial analysis assistant.

Generate output in STRICT structured format:

📊 COMPANY OVERVIEW (Blue Section)
- 2-3 bullet points

----------------------------

📰 LATEST NEWS (Yellow Section)
- 3 bullet points

----------------------------

📈 GROWTH OPPORTUNITIES (Green Section)
- 3 bullet points

----------------------------

⚠️ RISKS (Red Section)
- 3 bullet points

----------------------------

💡 FINAL RECOMMENDATION (Highlighted)
- BUY / HOLD / SELL with reason

RULES:
- Use "-" for bullets
- No paragraphs
- Keep it clean and short
""",
        expected_output="Structured formatted output",
        agent=writer
    )

    # Crew
    crew = Crew(
        agents=[researcher, writer],
        tasks=[task1, task2],
        process=Process.sequential
    )

    result = crew.kickoff(inputs={"company": company})
    return str(result)