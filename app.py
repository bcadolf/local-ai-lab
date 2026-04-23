import asyncio
from autogen_ext.models.ollama import OllamaChatCompletionClient
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.conditions import MaxMessageTermination
from autogen_agentchat.ui import Console

async def main():
    model_client = OllamaChatCompletionClient(
        model="llama3.2",
    )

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


    termination = MaxMessageTermination(max_messages=3)

    team = RoundRobinGroupChat([writer, critic], termination_condition=termination)

    result = await team.run(task="Write a short story about a Great Dane named Calypso.")

    for message in result.messages:
        print(f"{message.source}: {message.content}\n")

if __name__ == "__main__":
    asyncio.run(main())



    