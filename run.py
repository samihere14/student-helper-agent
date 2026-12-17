from agent import agent

config = {"configurable": {"thread_id": "student-1"}}

def ask_stream(text: str):
    print(f"Student: {text}\nAgent: ", end="", flush=True)
    
    for chunk in agent.stream(
        {"messages": [{"role": "user", "content": text}]},
        config,
        stream_mode="messages",
        version="v2",
    ):
        if chunk["type"] == "messages":
            token, metadata = chunk["data"]
            if metadata.get("langgraph_node") == "model":
                for block in token.content_blocks:
                    if block["type"] == "text":
                        print(block["text"], end="", flush=True)
    print("\n")

ask_stream("Hi, I'm Sami. When is the LangChain class?")
ask_stream("Prime minister of Pakistan")
ask_stream("What's my name and who am i?")