import json
import urllib.request
from typing import Optional, Tuple

OLLAMA_URL = "http://127.0.0.1:11434/api/generate"
MODEL = "gemma3:4b"  # 先用你现成的；后面想更快再换小模型


SYSTEM = (
    "You are a routing function. Output MUST be valid JSON only.\n"
    "Schema: {\"action\":\"calc|now|final\",\"input\":\"string or null\"}\n"
    "Rules:\n"
    "1) time/now/几点/时间 => action=now, input=\"\"\n"
    "2) calculation/math/计算/算/表达式 => action=calc, input=ONLY the expression\n"
    "   Also replace Chinese parentheses （ ） with ( ).\n"
    "3) 如果用户说“记住：xxx/帮我记一下xxx/保存：xxx” => action=note_add, input=xxx\n"
    "4) 如果用户说“列出笔记/查看笔记/我的笔记/帮我记一下” => action=note_list, input=null\n"
    "5) otherwise => action=final, input=null\n"
)

def decide_with_ollama(user_text: str) -> Tuple[str, Optional[str]]:
    prompt = (
        f"{SYSTEM}\n\n"
        f"User: {user_text}\n"
        f"Return JSON:"
    )

    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False,
        "format": "json",  # 关键：强制 JSON 输出
        "options": {
            "temperature": 0.0,
            "num_predict": 80,
        },
    }

    req = urllib.request.Request(
        OLLAMA_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    with urllib.request.urlopen(req, timeout=300) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    # /api/generate 返回的 JSON 文本在 response 里
    raw = (data.get("response") or "").strip()
    if not raw:
        raise RuntimeError(f"Ollama returned empty response. Full: {data}")

    try:
        obj = json.loads(raw)
    except Exception as e:
        raise RuntimeError(f"Model did not return JSON. raw={raw!r} full={data}") from e

    action = obj.get("action", "final")
    inp = obj.get("input", None)

    if action not in ("calc", "now", "note_add", "note_list", "final"):
        action = "final"

    if inp is None:
        return action, None
    return action, str(inp)
