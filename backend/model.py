"""生产后端及其脚本共用的 LLM 配置与客户端工厂。"""
import os
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
API_KEY_FILE = REPO_ROOT / "api_key.txt"
LLM_BASE_URL = os.environ.get("LLM_BASE_URL", "https://api-gateway.glm.ai/v1")
LLM_MODEL = os.environ.get("LLM_MODEL", "glm-5.3")


def load_api_key():
    """读取根目录 api_key.txt，返回 key 或 None。"""
    if not API_KEY_FILE.exists():
        return None
    key = API_KEY_FILE.read_text(encoding="utf-8").strip()
    return key or None


def create_client(api_key=None):
    """创建 OpenAI 兼容客户端；未提供 key 时从 api_key.txt 读取。"""
    key = api_key or load_api_key()
    if not key:
        raise RuntimeError("未找到 API Key")
    from openai import OpenAI
    return OpenAI(api_key=key, base_url=LLM_BASE_URL)
