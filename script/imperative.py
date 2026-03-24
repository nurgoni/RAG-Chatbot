from langchain_core.messages import BaseMessage
from langgraph.graph import add_messages
from langgraph.func import entrypoint, task
from langgraph.checkpoint.memory import InMemorySaver
from langchain_ollama import ChatOllama


model = ChatOllama(model="qwen3.5:latest")


@task
def call_model(messages: list[BaseMessage]):
    response = model.invoke(messages)
    return response


checkpointer = InMemorySaver()

@entrypoint(checkpointer=checkpointer)
def workflow(
    inputs: list[BaseMessage],
    *,
    previous: list[BaseMessage]
):
    if previous:
        inputs = add_messages(previous, inputs)

    response = call_model(inputs).result()
    return entrypoint.final(
        value=response,
        save=add_messages(inputs, response)
    )

config = {"configurable": {"thread_id": 1}}
input_message = {
    "role": "user",
    "content": "Hi! I am Budi"
}
for chunk in workflow.stream(
    [input_message],
    config,
    stream_mode="values"
):
    chunk.pretty_print()

input_message = {
    "role": "user",
    "content": "what is my name?"
}
for chunk in workflow.stream(
    [input_message],
    config,
    stream_mode="values"
):
    chunk.pretty_print()
