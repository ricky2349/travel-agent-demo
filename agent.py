import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from langchain.tools import tool

load_dotenv()

# 1. 定义工具
@tool
def get_current_weather(location: str) -> str:
    """获取指定地点的当前天气（模拟数据）"""
    return f"{location} 当前天气晴朗，温度 22°C，适合出行。"

@tool
def search_attractions(location: str) -> str:
    """搜索景点的推荐信息"""
    return f"{location} 的推荐景点：西湖、灵隐寺、雷峰塔、西溪湿地。"

# 2. 初始化 LLM（注意 API Base 正确）
llm = ChatOpenAI(
    model="deepseek-chat",
    openai_api_key=os.getenv("DEEPSEEK_API_KEY"),
    openai_api_base="https://api.deepseek.com/v1",  # 不要加多余的 /v1
    temperature=0,
)

tools = [get_current_weather, search_attractions]

# 3. 创建 Agent（使用官方最新 API）
agent = create_agent(model=llm, tools=tools)

# 4. 测试运行
if __name__ == "__main__":
    user_input = "我想去杭州玩两天，帮我查一下天气和景点。"
    final_state = agent.invoke(
        {"messages": [{"role": "user", "content": user_input}]}
    )
    final_message = final_state["messages"][-1]
    print(f"助手: {final_message.content}")