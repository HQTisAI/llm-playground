# LLM 折腾记录

试各种大模型 API 的过程，主要是踩坑记录。

不是教程，别当参考，很多代码跑不通的（正在修）。

## 目前在搞的

- `chatbot/` - 用 API 做了个简单对话，主要在试不同模型的效果差异
- `code_assistant/` - 让 LLM 帮忙写代码，试了下 prompt 怎么写效果好
- `creative_writing/` - 试了下让 AI 写东西，效果参差不齐

## 环境

Python 3.9+，依赖见 requirements.txt

需要自己配 API key，复制 `.env.example` 改成 `.env`

## 一些感想

折腾下来发现 prompt 写法影响巨大，同一个模型不同 prompt 效果天差地别。
还有就是 token 费用比想象中高，尤其是 GPT-4 级别的。

---

*纯个人记录，不定期更新*
