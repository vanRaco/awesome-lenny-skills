
# Awesome Lenny Skills

This is a repo containing a collection of awesome agent skills generated from **Lenny’s Podcast** transcripts.

I've also included the script to (re)generate the skills.

> **Special Thanks:** A huge thank you to **Lenny Rachitsky** for providing high-quality transcripts that make this kind of knowledge extraction possible!

---

## 🚀 Getting Started

### 1. Set Your API Key

Before running the script, you must provide your OpenRouter API key.

Set your environment variable in your terminal:

```bash
export OPENROUTER_API_KEY='your_key_here'

```

### 2. Prepare Your Directories

* Place your `.txt` transcripts in a folder named `transcripts/`.
* The script will automatically create a `skills/` folder for the output.

### 3. Run the Script

```bash
python3 scripts/generate_skills.py

```

---

## ⚙️ How It Works

The script follows a structured pipeline to turn raw text into structured Markdown:

1. **Template Injection:** It loads a system prompt and a "guide" from `scripts/prompts.py`. It then injects the transcript content into this template.
2. **API Call:** It sends the prompt to **OpenRouter**. It is configured to use **JSON Schema** mode, ensuring the model returns a predictable `scratchpad` (for reasoning) and a `skills` block.
3. **Extraction:** The script parses the JSON response, extracts the Markdown content inside the `<skills>` tags, and identifies the skill name from the frontmatter.
4. **File Generation:** It saves a new Markdown file using a slugified naming convention: `guestname-skillname.md`.

### CLI Arguments & Settings

| Argument | Default | Description |
| --- | --- | --- |
| `--input-dir` | `transcripts` | Where to look for raw transcript files. |
| `--output-dir` | `skills` | Where to save the generated Markdown. |
| `--model` | `x-ai/grok-4.1-fast` | The OpenRouter model ID to use. |
| `--temperature` | `0.2` | Lower values (0.2) make output more focused; higher values more creative. |
| `--overwrite` | `False` | If set, replaces existing files in the output directory. |
| `--random-one` | `False` | Picks a single random transcript to process (great for testing). |
| `--limit` | `None` | Limits the number of transcripts processed in one session. |

---

## 🛠 Advanced Usage & Tuning

### Using Smarter Models

If you find the extraction isn't nuanced enough, you can switch to more powerful models (like Claude 4.5 Sonnet or GPT-5.2) via the command line:

```bash
python3 script_name.py --model anthropic/claude-4.5-sonnet

```

### Improving the Prompt

The quality of the output is directly tied to `scripts/prompts.py`.

* **To improve formatting or change the structure:** Edit the `GUIDE` variable in the prompt file.
* **To change the instructions or tone:** Adjust the `SYSTEM_PROMPT`.

---

## 🤝 Contributing

We welcome contributions to make this tool better!

1. **Improve the Prompts:** If you find a prompt structure that yields better "Skills," please submit a PR with changes to `prompts.py`.
2. **Add Features:** e.g. add support for different input formats (PDF, SRT) or output destinations (Notion, Obsidian).
3. **Share the Results:** Generated a particularly great skill? Share it!
