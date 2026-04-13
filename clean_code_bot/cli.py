"""CLI entrypoint for The Clean Code Bot."""

from __future__ import annotations

from pathlib import Path
from typing import cast

import click
from dotenv import load_dotenv

from clean_code_bot.llm_client import Provider, complete_refactor
from clean_code_bot.postprocess import strip_markdown_fences
from clean_code_bot.prompts import SYSTEM_POLICY, build_user_prompt_cot
from clean_code_bot.security import validate_and_sanitize

load_dotenv()

_DEFAULT_OPENAI = "gpt-4o-mini"
_DEFAULT_GROQ = "llama-3.3-70b-versatile"


def _guess_language(path: Path) -> str:
    ext = path.suffix.lower()
    mapping = {
        ".py": "python",
        ".pyw": "python",
        ".pyi": "python",
        ".js": "javascript",
        ".mjs": "javascript",
        ".cjs": "javascript",
        ".ts": "typescript",
        ".tsx": "typescript",
        ".jsx": "javascript",
    }
    return mapping.get(ext, "unknown")


@click.command()
@click.argument("input_file", type=click.Path(exists=True, dir_okay=False, path_type=Path))
@click.option(
    "-o",
    "--output",
    type=click.Path(dir_okay=False, path_type=Path),
    help="Write result here; default prints to stdout.",
)
@click.option(
    "--provider",
    type=click.Choice(["openai", "groq"], case_sensitive=False),
    default="openai",
    show_default=True,
)
@click.option("--model", type=str, default=None, help="Override default model for provider.")
def main(input_file: Path, output: Path | None, provider: str, model: str | None) -> None:
    """Refactor INPUT_FILE using an LLM (CoT prompt + injection hardening)."""
    raw = input_file.read_text(encoding="utf-8")
    vr = validate_and_sanitize(raw, path_hint=str(input_file))
    if not vr.ok:
        raise click.ClickException(vr.message)

    prov = cast(Provider, provider.lower())
    if model is None:
        model = _DEFAULT_GROQ if prov == "groq" else _DEFAULT_OPENAI

    lang = _guess_language(input_file)
    user_prompt = build_user_prompt_cot(input_file.name, lang, vr.sanitized)

    try:
        text = complete_refactor(
            provider=prov,
            model=model,
            system_prompt=SYSTEM_POLICY,
            user_prompt=user_prompt,
        )
    except Exception as e:
        raise click.ClickException(str(e)) from e

    text = strip_markdown_fences(text)

    if output:
        output.write_text(text, encoding="utf-8")
        click.echo(f"Wrote {output}", err=True)
    else:
        click.echo(text)


if __name__ == "__main__":
    main()
