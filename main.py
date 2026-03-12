# main.py
import gradio as gr
from asr_module import SpeechRecognizer
from llm_module import ChatEngine
from tts_module import SpeechSynthesizer

class VoiceAssistant:
    def __init__(self):
        print("正在加载语音识别模块...")
        self.asr = SpeechRecognizer()
        print("正在加载对话模块...")
        self.llm = ChatEngine()
        print("正在加载语音合成模块...")
        self.tts = SpeechSynthesizer()
        print("所有模块加载完成，准备就绪！")
        
    def respond(self, audio):
        """
        处理音频输入，返回回复音频和文字
        """
        if audio is None:
            return None, "请先录制语音"
            
        # 1. 语音识别
        text = self.asr.transcribe(audio)
        print(f"识别文字：{text}")
        
        # 2. 对话生成
        reply = self.llm.chat(text)
        print(f"助手回复：{reply}")
        
        # 3. 语音合成
        audio_path = self.tts.synthesize(reply)
        
        return audio_path, f"你说：{text}\n助手：{reply}"

# 启动 Gradio 界面
if __name__ == "__main__":
    assistant = VoiceAssistant()
    
    iface = gr.Interface(
        fn=assistant.respond,
        inputs=gr.Audio(type="filepath", label="🎤 点击录音并提问"),
        outputs=[
            gr.Audio(type="filepath", label="🔊 语音回复"),
            gr.Textbox(label="📝 对话记录", lines=4)
        ],
        title="端侧AI语音助手",
        description="纯本地运行的语音对话系统，无需网络（除首次下载模型）"
    )
    
    iface.launch(share=True)  # share=True 会生成一个公网链接，方便面试官体验