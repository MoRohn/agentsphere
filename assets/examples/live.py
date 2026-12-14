import os
from agents import Agent, Runner, RunConfig, function_tool
from helper import run


def decide(skill, lookup):
    agent = Agent(name="Notes", model=os.environ["AGENT_MODEL"],
                  instructions=skill, tools=[function_tool(lookup)])
    result = Runner.run_sync(agent, "Draft the planning note.", max_turns=3,
                             run_config=RunConfig(tracing_disabled=True))
    return result.final_output


if __name__ == "__main__":
    run(decide)
