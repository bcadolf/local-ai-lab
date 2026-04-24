import asyncio
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_agentchat.agents import UserProxyAgent, AssistantAgent
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.conditions import TextMentionTermination
from autogen_agentchat.ui import Console

async def main():
    model_client = OpenAIChatCompletionClient(
        model="default_model",
        base_url="http://localhost:8080/v1",
        api_key="justakey",
        model_info={
        "vision": False,
        "function_calling": True,
        "json_output": True,
        "family": "unknown",
        "structured_output": True,
        },
    )

    # personaliity, knowledge, code, daily assistant

    user_proxy1 = UserProxyAgent(name="user_proxy_after_writer")
    user_proxy2 = UserProxyAgent(name="user_proxy_after_critic")

    writer = AssistantAgent(
        name="writer",
        model_client=model_client,
        system_message="You are a helpful AI assistant that writes content."
    )

    critic = AssistantAgent(
        name="critic",
        model_client=model_client,
        system_message="You are a helpful AI assistant that critiques the writer's output and provides suggestions for improvement."
    )

    termination = TextMentionTermination("Thats good")

    team = RoundRobinGroupChat([writer, user_proxy1, critic, user_proxy2], termination_condition=termination)

    task = input("What would you like the team to do?  ")

    

    async for message in team.run_stream(task=task):
        if hasattr(message, 'content') and message.source != "user-proxy":
            print(f"\n~~~ {message.source.upper()} ~~~\n{message.content}\n")


if __name__ == "__main__":
    asyncio.run(main())



    