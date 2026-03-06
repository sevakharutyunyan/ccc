from crewai import Agent, Crew, Task

from ccc.llm import llm
from ccc.strategies.base import Strategy
from ccc.tools import ALL_TOOLS


class ReActStrategy(Strategy):
    def run(self, task: str) -> str:
        agent = Agent(
            role="Senior Software Engineer",
            goal="Complete the coding task accurately using available tools",
            backstory=(
                "You are an expert software engineer. "
                "You read files, run commands, and write code to solve tasks. "
                "Think step by step before acting."
            ),
            tools=ALL_TOOLS,
            llm=llm,
            verbose=False,
        )

        crew_task = Task(
            description=task,
            expected_output="A clear summary of what was done and the result",
            agent=agent,
        )

        crew = Crew(agents=[agent], tasks=[crew_task], memory=True, verbose=False)
        result = crew.kickoff()
        return str(result)
