# llm_module.py
from transformers import AutoTokenizer, AutoModelForCausalLM, BitsAndBytesConfig
import torch

class ChatEngine:
    def __init__(self):
        # 指定本地模型文件夹路径（根据你的实际路径修改）
        model_path = "D:/AI_Voice_Assistant/local_model"
        
        # 配置4-bit量化
        quantization_config = BitsAndBytesConfig(
            load_in_4bit=True,
            bnb_4bit_compute_dtype=torch.float16,  # 计算精度
            bnb_4bit_use_double_quant=True,        # 双重量化，进一步减少内存
        )
        
        print("正在加载分词器...")
        self.tokenizer = AutoTokenizer.from_pretrained(
            model_path, 
            trust_remote_code=True
        )
        
        print("正在加载4-bit量化模型...")
        self.model = AutoModelForCausalLM.from_pretrained(
            model_path,
            trust_remote_code=True,
            quantization_config=quantization_config,  # 使用量化配置
            device_map="auto",                         # 自动分配设备
            torch_dtype=torch.float16
        )
        print("模型加载完成！")
        
    def chat(self, user_input):
        """生成回复（Qwen的对话格式）"""
        messages = [
            {"role": "system", "content": "你是一个有用的助手。"},
            {"role": "user", "content": user_input}
        ]
        text = self.tokenizer.apply_chat_template(
            messages,
            tokenize=False,
            add_generation_prompt=True
        )
        
        model_inputs = self.tokenizer([text], return_tensors="pt").to(self.model.device)
        outputs = self.model.generate(
            **model_inputs,
            max_new_tokens=256,
            temperature=0.7,
            do_sample=True,
            top_p=0.9
        )
        
        response = self.tokenizer.decode(outputs[0][model_inputs['input_ids'].shape[1]:], skip_special_tokens=True)
        return response

# 测试代码
if __name__ == "__main__":
    chat = ChatEngine()
    while True:
        user_input = input("\n请输入你的问题（输入exit退出）：")
        if user_input.lower() == 'exit':
            break
        print("正在思考...")
        response = chat.chat(user_input)
        print(f"助手：{response}")