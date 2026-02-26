from datetime import datetime



_NOTES = []  # demo用：进程内存里保存，程序退出就没了
def tool_note_add(text: str) -> str:
    text = (text or "").strip()
    if not text:
        return "要记住什么？例如：记住：我明天15点面试"

    _NOTES.append({"ts": datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "text": text})
    return f"已记录：{text}"
def tool_note_list(_: str = "") -> str:
    if not _NOTES:
        return "还没有笔记。你可以说：记住：xxx"
    lines = [f"{i+1}. [{n['ts']}] {n['text']}" for i, n in enumerate(_NOTES)]
    return "\n".join(lines)


def tool_calc(expression: str) -> str:
    """
    超小算数工具 demo。
    注意：真实项目不要用 eval。这里做了字符白名单限制，仅用于学习。
    """
    allowed = set("0123456789+-*/(). ")
    if any(ch not in allowed for ch in expression):
        return "Error: expression contains disallowed characters."

    try:
        result = eval(expression, {"__builtins__": {}}, {})
        return str(result)
    except Exception as e:
        return f"Error: {e}"


def tool_now(_: str = "") -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
