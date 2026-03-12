# tts_module.py
import asyncio
import edge_tts
import tempfile
import os

class SpeechSynthesizer:
    def __init__(self, voice="zh-CN-XiaoxiaoNeural"):
        """
        初始化语音合成器
        :param voice: 语音角色，可选 zh-CN-XiaoxiaoNeural（女声）, zh-CN-YunxiNeural（男声）等
        """
        self.voice = voice
        
    async def _synthesize(self, text, output_path):
        """异步合成语音"""
        communicate = edge_tts.Communicate(text, self.voice)
        await communicate.save(output_path)
        
    def synthesize(self, text, output_path=None):
        """
        将文字转为语音，返回音频文件路径
        """
        if output_path is None:
            # 创建临时文件
            temp = tempfile.NamedTemporaryFile(suffix=".wav", delete=False)
            output_path = temp.name
            temp.close()
            
        # 运行异步任务
        asyncio.run(self._synthesize(text, output_path))
        return output_path

# 测试代码
if __name__ == "__main__":
    tts = SpeechSynthesizer()
    audio_file = tts.synthesize("你好，我是你的语音助手。")
    print(f"语音已生成：{audio_file}")
    # 你可以播放这个文件验证