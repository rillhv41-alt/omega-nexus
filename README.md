# OMEGA Nexus

Review a small business proposal from ten perspectives using one local language model.
The command line asks for approval once per review. Each role receives the original
notes and a short excerpt from the earlier answers. The last role drafts a decision
and lists unresolved questions. The role instructions and generated reports are in French.

This standalone edition adapts the role definitions, sequential review and duplicate
detection from the OMEGA migration snapshot. It uses a fresh SQLite journal for each run.
It does not include the Windows dashboard, scheduled workers, web search, candidate
records, email integration or the original installation.

## Try it offline

Extract the archive into a new folder. Open a terminal there. Use Python 3.10 or later.
All imports are from the standard library or this repository. On Windows, replace
`python` with `py -3` if needed.

```sh
python omega.py demo examples/case.json
python -m unittest discover -s tests -v -b
```

The demo prints a folder under `runs/`. Open its `report.md` to see the ten assignments
for a fictional computer workshop. Each is marked PREVIEW. This checks the workflow
without generating model answers or contacting a server.

## Review a case with Ollama

Start Ollama locally and choose an already installed local model from `ollama list`.
Replace the example name below if needed. Avoid cloud-backed models for private notes.

```sh
python omega.py run examples/case.json --model qwen3:8b
```

Check the displayed input, then enter **RUN** exactly once to approve up to ten
sequential requests to `127.0.0.1:11434/api/generate`. Any other answer cancels.
Piped approval is rejected. Ctrl+C stops the client. A request already delivered
may finish on the model server. There is no retry loop, scheduler or automatic resume.

To try your own case, copy the example to a private location outside the repository.
Supply a mission (1–1500 characters) and 1–10 notes (1–500 characters each) in UTF-8
JSON, up to 24 KB total. Only include information appropriate for your model server.

## How a review works

| Roles | Responsibility |
| --- | --- |
| SPECTRE, PREDATOR, ORACLE | Identify needs, rank opportunities and challenge evidence |
| TACTICUS, MIDAS | Recommend an offer and calculate cost or time constraints |
| NEXUS, FORGE | Draft messages and a proposal for the sales process |
| NEMESIS, SENTINEL, OMEGA | Challenge assumptions, list checks and summarize the decision |

The executor passes the first 420 characters of each accepted answer to later roles.
A text similarity score above 0.78 marks an answer DUPLICATE and excludes it from later prompts.
This heuristic can miss paraphrases or flag useful overlap. The model cannot browse,
send messages or run commands through this program. Check every claim and calculation.

## Data and development

Each run writes a Markdown report and a SQLite journal in a unique directory.
They may contain sensitive text. Keep them private and delete the corresponding run
directory when no longer needed. Treat model output as untrusted Markdown.
A failed step stops the review and leaves a partial report for inspection.

Edit role instructions in `roles.py`. The tests use simulated model responses.
If contributing a new file, explicitly allow its path in `.gitignore` after reviewing
its contents. Use synthetic fixtures only.

## License

MIT. See LICENSE.
