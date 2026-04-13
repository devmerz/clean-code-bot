"""OpenAI-compatible chat completion (OpenAI + Groq)."""

from __future__ import annotations

import os
from typing import Literal

from openai import OpenAI

Provider = Literal["openai", "groq"]


def _client_for_provider(provider: Provider) -> OpenAI:
    if provider == "groq":
        api_key = os.environ.get("GROQ_API_KEY")
        if not api_key:
            raise RuntimeError("GROQ_API_KEY is not set.")
        return OpenAI(api_key=api_key, base_url="https://api.groq.com/openai/v1")
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY is not set.")
    return OpenAI(api_key=api_key)


def complete_refactor(
    *,
    provider: Provider,
    model: str,
    system_prompt: str,
    user_prompt: str,
) -> str:
    client = _client_for_provider(provider)
    resp = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0.2,
    )
    choice = resp.choices[0]
    content = choice.message.content
    if not content:
        raise RuntimeError("Empty response from model.")
    return content.strip()
