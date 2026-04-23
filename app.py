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

    assistant = AssistantAgent(
        name="assistant",
        model_client=model_client,
        system_message="You are a helpful AI assistant."
    )


    termination = MaxMessageTermination(max_messages=2)

    team = RoundRobinGroupChat([assistant], termination_condition=termination)

    result = await team.run(task="Explain a neural network in five sentances.")

    for message in result.messages:
        print(f"{message.source}: {message.content}\n")

if __name__ == "__main__":
    asyncio.run(main())



    