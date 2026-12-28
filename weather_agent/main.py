from openai import OpenAI
from agent import WEATHER_TOOLS, AVAILABLE_FUNCTIONS
import json


client = OpenAI(base_url = "http://localhost:11434/v1", api_key = "ollama")

MODEL = "gemma4:e2b"

SYSTEM_PROMPT = (
    "You are a helpful AI assistant. Answer general questions directly from your knowledge. "
    "Whenever the user asks about current or real-time weather that you do not know, "
    "call the `get_current_weather` tool to fetch live data and present a clear, concise summary."
    )

def run_agent(user_prompt: str, messages: list[dict]) -> str:
    messages.append({"role": "user", "content": user_prompt})

    # First call: model decides whether to answer directly or invoke the weather agent tool
    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        tools=WEATHER_TOOLS,
        tool_choice="auto",
        temperature=0.2,
    )

    assistant_msg = response.choices[0].message

    # If the model did not request a tool call, return its direct answer
    if not assistant_msg.tool_calls:
        reply = assistant_msg.content or ""
        messages.append({"role": "assistant", "content": reply})
        return reply

    # Append the assistant's tool-call request to conversation history
    messages.append(assistant_msg)

    # Execute each requested tool function from agent.py
    for tool_call in assistant_msg.tool_calls:
        fn_name = tool_call.function.name
        fn_args = json.loads(tool_call.function.arguments or "{}")

        print(f"[Agent Tool Call] {fn_name}({fn_args})")
        tool_fn = AVAILABLE_FUNCTIONS.get(fn_name)
        tool_result = (
            tool_fn(**fn_args)
            if tool_fn
            else json.dumps({"error": f"Unknown tool: {fn_name}"})
        )

        messages.append(
            {
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": tool_result,
            }
        )

    # Second call: model synthesizes the final response using the fetched weather data
    followup = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        temperature=0.2,
    )
    final_reply = followup.choices[0].message.content or ""
    messages.append({"role": "assistant", "content": final_reply})
    return final_reply

def main():
    print(f"Weather Agent ready ({MODEL} via Ollama). Type 'exit' to quit.\n")
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    while True:
        user_input = input("You: ").strip()
        if not user_input:
            continue
        if user_input.lower() in {"exit", "quit", "/bye"}:
            break

        answer = run_agent(user_input, messages)
        print(f"\nAssistant: {answer}\n")


if __name__ == "__main__":
    main()