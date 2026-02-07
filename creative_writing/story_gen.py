"""
Creative Writing - Story Generator
故事生成器
"""


class StoryGenerator:
    """故事生成器"""

    def __init__(self):
        self.genres = ["科幻", "奇幻", "悬疑", "爱情", "冒险", "历史"]

    def generate(self, genre: str, theme: str, length: str = "short") -> str:
        """
        生成故事

        Args:
            genre: 类型
            theme: 主题
            length: 长度 (short/medium/long)

        Returns:
            故事文本
        """
        return f"""
# {genre}故事 - {theme}

这是一个关于{theme}的{genre}故事...

(此处为故事内容)
"""

    def generate_poem(self, style: str, topic: str) -> str:
        """生成诗歌"""
        return f"《{topic}》\n\n这是一首{style}风格的诗歌...\n\n(此处为诗歌内容)"


if __name__ == "__main__":
    gen = StoryGenerator()
    story = gen.generate("科幻", "人工智能")
    print(story)
