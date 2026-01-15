#!/usr/bin/env python3
import argparse
import importlib.util
import json
import os
import random
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path


OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

OPENROUTER_MODEL ="x-ai/grok-4.1-fast"


def load_prompt_template(path: Path):
    spec = importlib.util.spec_from_file_location("prompts", str(path))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.SYSTEM_PROMPT, module.GUIDE


def inject_prompt(template: str, guide: str, transcript: str) -> str:
    return template.replace("{GUIDE}", guide).replace("{PODCAST_TRANSCRIPT}", transcript)


def slugify(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    text = re.sub(r"-{2,}", "-", text).strip("-")
    return text or "skill"


def call_openrouter(api_key, model, prompt, temperature, max_tokens, app_name, app_url, raw):
    payload = {
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": temperature,
    }
    if max_tokens:
        payload["max_tokens"] = max_tokens
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    if app_url:
        headers["HTTP-Referer"] = app_url
    if app_name:
        headers["X-Title"] = app_name
    body = json.dumps(payload).encode("utf-8")
    if raw:
        print("RAW REQUEST:", json.dumps(payload, indent=2), file=sys.stderr)
    req = urllib.request.Request(OPENROUTER_URL, data=body, headers=headers)
    with urllib.request.urlopen(req) as resp:
        data = resp.read().decode("utf-8")
    if raw:
        print("RAW RESPONSE:", data, file=sys.stderr)
    return data


def extract_message_content(content: str) -> str:
    data = json.loads(content)
    message = data["choices"][0]["message"].get("content")
    if message is None:
        raise ValueError("Missing message content.")
    if isinstance(message, dict):
        return message.get("text", "")
    if isinstance(message, list):
        parts = []
        for part in message:
            if isinstance(part, dict):
                parts.append(part.get("text", ""))
            elif isinstance(part, str):
                parts.append(part)
        return "".join(parts)
    if isinstance(message, str):
        return message
    raise ValueError("Unsupported message content type.")


def extract_skills_block(text: str) -> str:
    match = re.search(r"<skill>(.*?)</skill>", text, re.DOTALL | re.IGNORECASE)
    if match:
        return match.group(1).strip()
    match = re.search(r"<skills>(.*?)</skills>", text, re.DOTALL | re.IGNORECASE)
    if match:
        return match.group(1).strip()
    frontmatter = re.search(r"^---\\s*.*?\\s*---", text, re.DOTALL | re.MULTILINE)
    if frontmatter:
        return text.strip()
    return ""


def repair_missing_skill_block(api_key, model, content, temperature, max_tokens, app_name, app_url, raw):
    prompt = (
        "You must return only a <skill>...</skill> block. "
        "Wrap the provided content into <skill> tags without changing it. "
        "If a skill block is already present, return it as-is.\n\n"
        "CONTENT:\n"
        f"{content}"
    )
    response = call_openrouter(
        api_key=api_key,
        model=model,
        prompt=prompt,
        temperature=max(0.0, temperature),
        max_tokens=max_tokens,
        app_name=app_name,
        app_url=app_url,
        raw=raw,
    )
    return extract_message_content(response)


def extract_skill_name(skill_md: str) -> str:
    frontmatter = re.search(r"^---\s*(.*?)\s*---", skill_md, re.DOTALL | re.MULTILINE)
    if not frontmatter:
        return "skill"
    name_match = re.search(r"^name:\s*(.+)$", frontmatter.group(1), re.MULTILINE)
    if not name_match:
        return "skill"
    name = name_match.group(1).strip().strip('"').strip("'")
    return slugify(name)


def main():
    parser = argparse.ArgumentParser(description="Generate skill files from transcripts via OpenRouter.")
    parser.add_argument("--input-dir", default="transcripts")
    parser.add_argument("--output-dir", default="skills")
    parser.add_argument("--prompt-file", default="scripts/prompts.py")
    parser.add_argument("--model", default=os.getenv("OPENROUTER_MODEL", OPENROUTER_MODEL))
    parser.add_argument("--temperature", type=float, default=0.0)
    parser.add_argument("--max-tokens", type=int, default=8000)
    parser.add_argument("--sleep", type=float, default=0.0)
    parser.add_argument("--limit", type=int)
    parser.add_argument("--random-one", action="store_true")
    parser.add_argument("--resume-from", help="Transcript filename or prefix to resume after.")
    parser.add_argument("--progress-file", default="skills/.progress.json")
    parser.add_argument("--raw", action="store_true", help="Print raw request and response.")
    parser.add_argument("--retry-missing", action="store_true", help="Retry when <skill> block is missing.")
    parser.add_argument("--overwrite", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    api_key = OPENROUTER_API_KEY

    app_name = os.getenv("OPENROUTER_APP_NAME", "lenny-skills-generator")
    app_url = os.getenv("OPENROUTER_APP_URL")

    prompt_path = Path(args.prompt_file)
    system_prompt, guide = load_prompt_template(prompt_path)

    input_dir = Path(args.input_dir)
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    transcript_files = sorted(p for p in input_dir.iterdir() if p.is_file() and p.suffix == ".txt")
    if args.random_one and transcript_files:
        transcript_files = [random.choice(transcript_files)]
    if args.limit:
        transcript_files = transcript_files[: args.limit]

    progress_path = Path(args.progress_file)
    resume_from = args.resume_from
    if not resume_from and progress_path.exists():
        try:
            progress_data = json.loads(progress_path.read_text(encoding="utf-8"))
            resume_from = progress_data.get("last_transcript")
        except json.JSONDecodeError:
            resume_from = None

    skipping = bool(resume_from)
    for transcript_path in transcript_files:
        if skipping:
            candidate = transcript_path.name
            stem = transcript_path.stem
            if resume_from and (
                candidate.lower().startswith(resume_from.lower())
                or stem.lower().startswith(resume_from.lower())
            ):
                skipping = False
            continue

        transcript_name = transcript_path.stem
        first_token = re.split(r"[\\s+&]+", transcript_name.strip())[0]
        guest_first = slugify(first_token)

        transcript_text = transcript_path.read_text(encoding="utf-8")
        prompt = inject_prompt(system_prompt, guide, transcript_text)

        try:
            raw_response = call_openrouter(
                api_key=api_key,
                model=args.model,
                prompt=prompt,
                temperature=args.temperature,
                max_tokens=args.max_tokens,
                app_name=app_name,
                app_url=app_url,
                raw=args.raw,
            )
            message = extract_message_content(raw_response)
        except (urllib.error.HTTPError, ValueError) as e:
            print(f"OpenRouter error for {transcript_path.name}: {e}", file=sys.stderr)
            continue

        skill_md = extract_skills_block(message)
        if not skill_md and args.retry_missing:
            repaired = repair_missing_skill_block(
                api_key=api_key,
                model=args.model,
                content=message,
                temperature=args.temperature,
                max_tokens=args.max_tokens,
                app_name=app_name,
                app_url=app_url,
                raw=args.raw,
            )
            skill_md = extract_skills_block(repaired)
        if not skill_md:
            print(
                f"Missing <skill> block in response for {transcript_path.name}. Skipping.",
                file=sys.stderr,
            )
            continue
        skill_name = extract_skill_name(skill_md)
        filename = f"{guest_first}-{skill_name}.md"
        output_path = output_dir / filename

        if output_path.exists() and not args.overwrite:
            print(f"Skipping existing: {output_path}")
            continue

        if args.dry_run:
            print(f"Would write: {output_path}")
        else:
            output_path.write_text(skill_md + "\n", encoding="utf-8")
            print(f"Wrote: {output_path}")
            progress_path.write_text(
                json.dumps(
                    {
                        "last_transcript": transcript_path.name,
                        "last_output": output_path.name,
                    },
                    indent=2,
                    sort_keys=True,
                )
                + "\n",
                encoding="utf-8",
            )

        if args.sleep:
            time.sleep(args.sleep)


if __name__ == "__main__":
    main()
