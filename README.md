# 🧪 LLM Playground

> 大语言模型实验集合 - 探索 LLM 的各种可能性

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![OpenAI](https://img.shields.io/badge/OpenAI-GPT4-green.svg)](https://openai.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## 🎯 项目简介

这是一个探索大语言模型能力的实验集合，包含各种有趣的用例和实用工具。

## 📦 实验项目

### 1. **代码助手** (`code_assistant/`)
- 代码生成和补全
- 代码解释和注释
- 代码重构建议

### 2. **创意写作** (`creative_writing/`)
- 故事生成
- 诗歌创作
- 文章写作助手

### 3. **问答系统** (`qa_system/`)
- 基于文档的问答
- 知识库构建
- RAG (检索增强生成)

### 4. **对话机器人** (`chatbot/`)
- 角色扮演
- 多轮对话
- 上下文管理

### 5. **数据分析** (`data_analysis/`)
- 自然语言查询数据
- 报告生成
- 洞察提取

### 6. **图像描述** (`image_caption/`)
- 图像内容描述
- OCR 文字识别
- 图像问答

## 🚀 快速开始

```bash
# 克隆仓库
git clone https://github.com/HQTisAI/llm-playground.git
cd llm-playground

# 安装依赖
pip install -r requirements.txt

# 配置 API Key
cp .env.example .env
# 编辑 .env 填入你的 OpenAI API Key
```

## 📚 使用示例

### 代码生成

```python
from code_assistant import CodeGenerator

generator = CodeGenerator()
code = generator.generate("写一个Python快速排序算法")
print(code)
```

### 创意写作

```python
from creative_writing import StoryGenerator

generator = StoryGenerator()
story = generator.generate(
    genre="科幻",
    theme="人工智能",
    length="短篇"
)
print(story)
```

### 问答系统

```python
from qa_system import QASystem

qa = QASystem()
qa.add_document("Python是一种编程语言...")
answer = qa.ask("什么是Python？")
print(answer)
```

## 🎨 特色功能

- ✨ **多样化用例** - 覆盖多种 LLM 应用场景
- 🔌 **多模型支持** - OpenAI、Anthropic、本地模型
- 📝 **详细文档** - 每个实验都有完整说明
- 🧪 **可运行示例** - 即开即用的代码示例
- 📊 **可视化展示** - 部分实验带有可视化界面

## 📖 学习路径

1. **入门级** - `chatbot/` 基础对话
2. **进阶级** - `code_assistant/`, `creative_writing/`
3. **高级** - `qa_system/`, `data_analysis/`

## 🤝 贡献

欢迎提交新的实验用例！

## 📄 许可证

MIT License

## 🌟 Star History

如果这个项目对你有帮助，请给它一个 Star ⭐
