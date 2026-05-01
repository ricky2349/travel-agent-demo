# Travel Agent Demo

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/)
[![LangGraph](https://img.shields.io/badge/LangGraph-0.2+-green.svg)](https://langchain-ai.github.io/langgraph/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## 项目简介

这是一个基于 **LangGraph** + **DeepSeek** 构建的智能旅行助手 Agent。它能自主规划任务、调用外部工具（天气查询、景点搜索），并整合信息生成结构化旅行建议。该项目展示了 LLM Agent 的核心能力：**工具调用、自主决策、多步推理**。

## 核心特性

- 🧠 **自主 Agent**：模型自动判断需要调用哪些工具，并规划执行顺序
- 🌦️ **工具调用**：支持天气查询、景点推荐等（可轻松扩展更多工具）
- 💬 **结构化输出**：生成表格、行程表、贴心建议，提升用户体验
- 🔧 **易于扩展**：只需添加新工具函数，Agent 即可自动学习使用它们
- ⚡ **轻量高效**：基于 LangGraph 的 `create_agent` 快速构建，代码简洁

## 技术架构

| 组件 | 技术选型 |
|------|----------|
| Agent 框架 | LangGraph (`create_agent`) |
| 大语言模型 | DeepSeek API (deepseek-chat) |
| 工具定义 | LangChain Tools (`@tool` 装饰器) |
| 环境管理 | Python-dotenv |

## 环境配置

### 1. 克隆项目

```bash
git clone https://github.com/ricky2349/travel-agent-demo.git
cd travel-agent-demo
```

### 2. 创建 Conda 环境

```bash
conda create -n travel_agent python=3.10 -y
conda activate travel_agent
```

### 3. 安装依赖

```bash
pip install -r requirements.txt
```

`requirements.txt`内容：

```text
langchain>=0.1.20
langchain-openai>=0.1.0
langgraph>=0.2.70
python-dotenv>=1.0.0
```

### 4. 配置 API 密钥
创建`.env` 文件，填入你的 DeepSeek API Key：

```text
DEEPSEEK_API_KEY=sk-xxx
```

## 运行方法

```bash
python agent.py
```

你将看到类似输出：

```text
助手: 太好了！以下是为你整理的杭州两日游攻略...
```
