import os
from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage
from tools import search_flights, search_hotels, calculate_budget
from dotenv import load_dotenv

load_dotenv()

# 1. Đọc System Prompt
with open("system_prompt.txt", "r", encoding="utf-8") as f:
    SYSTEM_PROMPT = f.read()

# 2. Khai báo State
class AgentState(TypedDict):
    messages: Annotated[list, add_messages]

# 3. Khởi tạo LLM và Tools
tools_list = [search_flights, search_hotels, calculate_budget]
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0, # Để agent hoạt động chính xác hơn với tool
)
llm_with_tools = llm.bind_tools(tools_list)

#4. Agent node
def agent_node(state: AgentState):
    messages = state["messages"]
    
    # Đảm bảo có System Prompt
    if not any(isinstance(m, SystemMessage) for m in messages):
        messages = [SystemMessage(content=SYSTEM_PROMPT)] + messages
    
    # LLM đưa ra phản hồi
    response = llm_with_tools.invoke(messages)
    
    # === PHẦN LOGGING (Quan trọng để lấy log nộp bài) ===
    if response.tool_calls:
        for tc in response.tool_calls:
            # tc['name'] là tên tool, tc['args'] là tham số agent truyền vào
            print(f"\n[LOG] Gọi tool: {tc['name']}({tc['args']})")
    else:
        print("\n[LOG] Trả lời trực tiếp")
    # ==================================================

    return {"messages": [response]}

# 5. Xây dựng Graph
builder = StateGraph(AgentState)
builder.add_node("agent", agent_node)

tool_node = ToolNode(tools_list)
builder.add_node("tools", tool_node)

# TODO: Sinh viên khai báo edges (Hình 9)
builder.add_edge(START, "agent")
builder.add_conditional_edges("agent", tools_condition)
builder.add_edge("tools", "agent")

graph = builder.compile()

# 6. Chat loop
if __name__ == "__main__":
    print("="*60)
    print("TravelBuddy - Trợ lý du lịch Thông minh")
    print("Gõ 'quit' để thoát")
    print("="*60)
    
    while True:
        user_input = input("\nBạn: ").strip()
        if user_input.lower() in ["quit", "exit", "q"]:
            break
            
        print("\nTravelBuddy đang suy nghĩ...")
        result = graph.invoke({"messages": [("human", user_input)]})
        final_msg = result["messages"][-1]
        content = final_msg.content

        # Kiểm tra nếu content là danh sách (thường gặp ở Gemini)
        if isinstance(content, list):
            # Trích xuất text từ các phần tử trong danh sách
            display_text = "".join([part.get("text", "") if isinstance(part, dict) else str(part) for part in content])
        else:
            display_text = content

        print(f"\nTravelBuddy: {display_text}")