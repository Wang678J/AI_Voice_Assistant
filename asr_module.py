# asr_module.py
from funasr import AutoModel

class SpeechRecognizer:
    def __init__(self):
        # 加载阿里开源的语音识别模型（约200MB）
        self.model = AutoModel(
            model="paraformer-zh",  # 中文语音识别
            model_revision="v2.0.4",
            disable_progress_bar=True,
            disable_hotwords=True
        )
    
    def transcribe(self, audio_path):
        """将音频文件转文字"""
        result = self.model.generate(
            input=audio_path,
            cache={},
            language="zh"  # 指定中文
        )
        return result[0]["text"]

# 测试代码
if __name__ == "__main__":
    asr = SpeechRecognizer()
    print("语音识别模块已加载，准备就绪！")
    # 如果有测试音频文件，可以取消下面两行的注释
    text = asr.transcribe("test.wav")
    
    print(f"识别结果: {text}")