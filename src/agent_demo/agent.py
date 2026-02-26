from __future__ import annotations
from dataclasses import dataclass
from typing import Optional, Tuple, List
from .llm_client import decide_with_ollama

from .tools import tool_calc, tool_now,tool_note_add, tool_note_list


@dataclass
class Message:
    role: str   # "user" | "assistant"
    content: str


class MiniAgent:
    """
    最小 agent demo（规则版）：
    - 根据输入判断要不要调用工具
    - 调用工具后组织最终回复
    后面你把 decide_action 换成 LLM 决策，就升级成真正 agent。
    """

    def __init__(self):
        self.history: List[Message] = []


    def decide_action(self, user_text: str):
        return decide_with_ollama(user_text)


    #这里是自己模拟  大模型   写的ifelese逻辑
    # def decide_action(self, user_text: str) -> Tuple[str, Optional[str]]:
    #     """
    #     返回 (action, action_input)
    #     action: "calc" | "now" | "final"
    #     """
    #     text = user_text.strip().lower()
    #
    #     if any(k in text for k in ["time", "now", "几点", "时间"]):
    #         return "now", ""
    #
    #     if text.startswith("计算"):
    #         expr = user_text.replace("计算", "").strip()
    #         return "calc", expr
    #
    #     math_chars = set("0123456789+-*/(). ")
    #     if any(ch.isdigit() for ch in text) and all(ch in math_chars for ch in text):
    #         return "calc", user_text
    #
    #     return "final", None

    def run_once(self, user_text: str) -> str:
        self.history.append(Message("user", user_text))

        action, action_input = self.decide_action(user_text)

        if action == "calc":
            obs = tool_calc(action_input or "")
            answer = f"我算了一下：{obs}"
        elif action == "now":
            obs = tool_now(action_input or "")
            answer = f"现在时间是：{obs}"
        elif action == "note_add":
            obs = tool_note_add(action_input or "")
            answer = obs
        elif action == "note_list":
            obs = tool_note_list("")
            answer = obs
        else:
            answer = (
                "这是一个最小 agent demo：\n"
                "1) 输入算式（例如 1+2*4）→ 我会调用 calc 工具\n"
                "2) 问时间（例如 现在几点）→ 我会调用 now 工具\n"
                "3) 记笔记（例如 记住：xxx / 列出笔记）→ 我会调用 note 工具\n"
                "你继续输入试试看。"
            )

        self.history.append(Message("assistant", answer))
        return answer
