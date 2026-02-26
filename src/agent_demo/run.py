from __future__ import annotations

from agent_demo.agent import MiniAgent


def main():
    agent = MiniAgent()
    print("Mini agent_demo started. 输入 exit 退出。\n")

    while True:
        user = input("You> ").strip()
        if user.lower() in ("exit", "quit", "q"):
            break

        reply = agent.run_once(user)
        print(f"Agent> {reply}\n")


if __name__ == "__main__":
    main()
