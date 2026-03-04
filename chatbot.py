#!/usr/bin/env python3
"""A tiny AI-style CLI chatbot with simple intent parsing."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
import operator
import re


@dataclass
class ChatBot:
    """Stateful CLI chatbot."""

    name: str = "Ava"
    history: list[tuple[str, str]] = field(default_factory=list)

    def respond(self, message: str) -> str:
        """Return bot response for a given user message."""
        cleaned = message.strip()
        lower = cleaned.lower()

        if not cleaned:
            return "Say something and I'll do my best to help."

        if lower in {"exit", "quit", "bye", "goodbye"}:
            return "Goodbye! 👋"

        if any(word in lower for word in ("hello", "hi", "hey")):
            return "Hey! Nice to meet you. How can I help you today?"

        if "help" in lower:
            return (
                "I can chat, tell time/date, do simple math (e.g., '2 + 2'), "
                "and remember your previous message."
            )

        if "time" in lower:
            return f"It's currently {datetime.now().strftime('%H:%M')}."

        if "date" in lower:
            return f"Today's date is {datetime.now().strftime('%Y-%m-%d')}."

        math_result = self._try_math(cleaned)
        if math_result is not None:
            return math_result

        if "previous" in lower or "last message" in lower:
            if not self.history:
                return "You haven't sent any previous messages yet."
            return f"Your previous message was: '{self.history[-1][0]}'"

        return (
            "I don't fully understand yet, but I'm learning. "
            "Try asking for 'help' to see what I can do."
        )

    @staticmethod
    def _try_math(text: str) -> str | None:
        """Evaluate very basic binary math expressions safely."""
        match = re.search(r"(-?\d+(?:\.\d+)?)\s*([+\-*/])\s*(-?\d+(?:\.\d+)?)", text)
        if not match:
            return None

        left_s, op_symbol, right_s = match.groups()
        left, right = float(left_s), float(right_s)

        ops = {
            "+": operator.add,
            "-": operator.sub,
            "*": operator.mul,
            "/": operator.truediv,
        }

        try:
            value = ops[op_symbol](left, right)
        except ZeroDivisionError:
            return "Division by zero is not allowed."

        value_text = str(int(value)) if value.is_integer() else str(round(value, 6))
        return f"{left_s} {op_symbol} {right_s} = {value_text}"


def main() -> None:
    bot = ChatBot()
    print(f"{bot.name}: Hi! I'm {bot.name}, your AI chat bot. Type 'help' for ideas or 'exit' to quit.")

    while True:
        user = input("You: ")
        reply = bot.respond(user)
        bot.history.append((user, reply))
        print(f"{bot.name}: {reply}")

        if reply.startswith("Goodbye"):
            break


if __name__ == "__main__":
    main()
