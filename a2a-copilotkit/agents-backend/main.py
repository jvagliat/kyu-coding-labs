import logging
from os import getenv

from agno.agent import Agent
from agno.models.openai.like import OpenAILike
from agno.os import AgentOS
from agno.os.interfaces.agui import AGUI
from agno.utils.log import configure_agno_logging
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

# Send Agno logs to the terminal at DEBUG level
shell_logger = logging.getLogger("agno-shell")
shell_logger.handlers.clear()

handler = logging.StreamHandler()
handler.setFormatter(
    logging.Formatter("%(asctime)s | %(levelname)s | %(name)s | %(message)s")
)
shell_logger.addHandler(handler)
shell_logger.setLevel(logging.DEBUG)
shell_logger.propagate = False

configure_agno_logging(
    custom_default_logger=shell_logger,
    custom_agent_logger=shell_logger,
    custom_team_logger=shell_logger,
    custom_workflow_logger=shell_logger,
)

#
agent = Agent(
    model=OpenAILike(  # Chat(
        reasoning_effort="none",
        id="glm-4.5-flash",
        api_key=getenv("ZAI_API_KEY"),
        base_url="https://api.z.ai/api/paas/v4",
    ),
    instructions="Be funny",
    debug_mode=True,  # enables detailed agent execution logging

)

agent_os = AgentOS(agents=[agent], interfaces=[AGUI(agent=agent)])
app = agent_os.get_app()

if __name__ == "__main__":
    agent_os.serve(app="main:app", port=8000, reload=True)
