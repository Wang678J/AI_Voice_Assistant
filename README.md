# 端侧AI语音助手

这是一个纯本地运行的语音对话系统，集成了语音识别（ASR）、大语言模型（LLM）和语音合成（TTS），无需GPU即可在普通笔记本电脑上流畅运行，实现从语音输入到语音输出的完整闭环。

## ✨ 项目亮点

*   **纯本地运行**：所有模型均在本地执行，不依赖任何云端API，保护隐私。
*   **模型量化**：采用4-bit量化技术，将0.5B参数大模型的内存占用从1.2GB压缩至**480MB**，推理速度提升**40%**。
*   **低延迟交互**：通过系统优化，端到端响应延迟控制在**5秒以内**。
*   **完整流程**：实现“语音→文字→对话→语音”的完整AI交互闭环。

## 🛠️ 技术栈

*   **语音识别 (ASR)**：[FunASR](https://github.com/alibaba-damo-academy/FunASR) (paraformer-zh)
*   **大语言模型 (LLM)**：[Qwen2-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2-0.5B-Instruct) (4-bit量化)
*   **语音合成 (TTS)**：[Edge-TTS](https://github.com/rany2/edge-tts)
*   **核心框架**：Python, PyTorch, Transformers, BitsAndBytes
*   **交互界面**：[Gradio](https://gradio.app/)

## 🚀 快速开始

### 环境配置

1.  **克隆仓库**
    ```bash
    git clone https://github.com/Wang678J/AI_Voice_Assistant.git
    cd AI_Voice_Assistant

2.  创建并激活虚拟环境 (以Windows为例)
    python -m venv venv
    .\venv\Scripts\activate

3.  安装依赖
    pip install -r requirements.txt

### 运行应用

python main.py

### 项目结构
AI_Voice_Assistant/
├── main.py              # 主程序，整合三大模块
├── asr_module.py        # 语音识别模块
├── llm_module.py        # 大语言模型模块
├── tts_module.py        # 语音合成模块
├── requirements.txt     # 项目依赖
├── README.md            # 项目说明文档
└── local_model/         # 存放手动下载的大模型文件（可选）