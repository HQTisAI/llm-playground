"""
Chatbot - Simple Chatbot
简单聊天机器人
"""


class SimpleChatbot:
    """简单聊天机器人"""

    def __init__(self, personality="友好的助手"):
        self.personality = personality
        self.history = []

    def chat(self, message: str) -> str:
        """对话"""
        self.history.append({"role": "user", "content": message})
        response = self._generate_response(message)
        self.history.append({"role": "assistant", "content": response})
        return response

    def _generate_response(self, message: str) -> str:
        """生成回复"""
        responses = {
            "你好": "你好！很高兴见到你！",
            "再见": "再见！期待下次聊天！",
            "谢谢": "不客气！随时为你服务！",
            "default": f"你说：{message}\n这是一个有趣的话题..."
        }

        for key in responses:
            if key in message:
                return responses[key]

        return responses["default"]

    def reset(self):
        """重置对话"""
        self.history = []


if __name__ == "__main__":
    chatbot = SimpleChatbot()
    print(chatbot.chat("你好"))
    print(chatbot.chat("今天天气怎么样"))
    print(chatbot.chat("谢谢"))
