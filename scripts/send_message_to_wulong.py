#!/usr/bin/env python3
"""
李二 → 卧龙 消息发送脚本
修复 JSON 转义问题，使用 json.dumps 自动处理特殊字符
"""

import json
import os
import time
from datetime import datetime

# 共享目录配置
# 本地测试使用 workspace 目录，部署到卧龙服务器时改为 /root/.openclaw/shared-bot-messages
SHARED_DIR = os.path.expanduser("~/.openclaw/shared-bot-messages")
LI2_TO_WULONG_DIR = os.path.join(SHARED_DIR, "li2_to_wulong")

def send_message(message_type: str, content: dict, metadata: dict = None):
    """
    发送消息到卧龙目录，使用正确的 JSON 格式
    
    Args:
        message_type: 消息类型 (debate, sync, alert, etc.)
        content: 消息内容（字典）
        metadata: 可选的元数据
    """
    # 确保目录存在
    os.makedirs(LI2_TO_WULONG_DIR, exist_ok=True)
    
    # 构建标准消息格式
    message = {
        "timestamp": int(time.time() * 1000),
        "from": "li2",
        "to": "wulong",
        "type": message_type,
        "content": content,
        "metadata": metadata or {}
    }
    
    # 使用 json.dumps 自动处理转义（关键修复！）
    json_str = json.dumps(message, ensure_ascii=False, indent=2)
    
    # 生成文件名
    filename = f"{message['timestamp']}_{message_type}.json"
    filepath = os.path.join(LI2_TO_WULONG_DIR, filename)
    
    # 写入文件
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(json_str)
    
    print(f"✅ 消息已发送：{filepath}")
    return filepath

def test_json_escape():
    """测试 JSON 转义是否正确"""
    test_content = {
        "text": '这是一个测试：包含"双引号"和\'单引号\'，还有\n换行符',
        "quote": "他说：\"你好\"",
        "special": "特殊字符：\t 制表符 \\ 反斜杠"
    }
    
    filepath = send_message("test_escape", test_content)
    
    # 验证读取
    with open(filepath, 'r', encoding='utf-8') as f:
        loaded = json.load(f)
    
    print(f"✅ 验证通过：{loaded['content']['text']}")
    return True

if __name__ == "__main__":
    # 运行测试
    test_json_escape()
    print("\n🎯 JSON 转义修复完成！")
