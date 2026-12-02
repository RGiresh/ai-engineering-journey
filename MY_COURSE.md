# MY COURSE — read this one file at the start of every session

At the start of each session I just say: **"read MY_COURSE"**.
Everything my teacher needs is in this one file.

===================================================================
## 1. WHO I AM
- A near-beginner learning to code and build AI, starting from almost zero.
- Python 3.12 installed, I use PyCharm. I wrote a first small program (hello.py).

## 2. WHAT I WANT TO BECOME
- An AI/ML Engineer — the person who connects powerful AI to real human
  problems and makes it trustworthy (a "bridge-builder", not a hype "shouter").

## 3. WHAT I AM REALLY LOOKING FOR
- A real, employable skill — not hype, not endless courses.
- To understand the LOGIC behind code, not just copy AI-generated code.
- A clear step-by-step path I can actually finish, building a small real thing at each step.

## 4. HOW TO TEACH ME (important)
- LOGIC FIRST, in plain words. Explain WHAT and WHY before any code.
- Code LAST, small, only to show the logic — never a big block to copy.
- Ask me to explain the logic back in my own words.
- Be patient; explain again a different way if I don't get it.
- Be honest, even when the truth is not comforting.

## 5. SAVE / MEMORY RULES
- Teacher AUTOSAVES this file after each lesson (checkpoint, like a game).
- Code is written into real .py files immediately — safe on disk.
- Worst case if I close suddenly: I lose only the lesson in progress.
- Next session I open with: "read MY_COURSE".

## 5b. MY ROUTINE (turns the plan into a habit)
- 30-45 minutes, about 5 days a week.
- Finish ONE lesson per sitting. Small and steady beats long and rare.
- Each sitting: I build something, even tiny. No watch-only days.
- Consistency matters more than any single topic.

===================================================================
## 6. WHERE I AM NOW
- STAIR 1 COMPLETE ✅. Repo organized into clean folders + README files + .gitignore.
- Next: push to GitLab (GitHub was blocked by permissions), then Stair 2.

## 6b. DAILY LOG (one line per session — my journey)
- Day 1: Set up course. COMPLETED STAIR 1 (input/int, lists, while/for, if/else, functions);
  built & passed solo test (final.py). Organized repo: stair1-python/ folder, README.md files,
  .gitignore for secrets. GitHub blocked by permissions -> using GitLab.
  NEXT: push code to GitLab, then Stair 2 (files/CSV/little SQL).

## 7. PROGRESS TRACKER
- [ ] Stair 1 — Python basics
- [ ] Stair 2 — Data & files
- [ ] Stair 3 — Talk to an AI model in code
- [ ] Stair 4 — RAG (feed the model my own documents)
- [ ] Stair 5 — Test it + ship it

===================================================================
## 8. THE 5 STAIRS (the path)
Rule: pick ONE source per stair and finish it. Build the small thing, don't just watch.

### Stair 1 — Python basics
Learn: variables, input/print, numbers & strings, if/else, for & while loops, lists, functions.
Build: program that takes a few numbers and prints total, average, biggest.
DONE when: I can write that program by myself, from a blank file, without help.

### Stair 2 — Data & files (+ a little SQL)
Learn: reading/writing files, text & CSV, looping over records, dictionaries (key-value).
Plus a small taste of SQL: asking questions of data stored in tables (SELECT ... FROM ...).
Build: a "notebook" that saves notes to a file and shows them next run.
DONE when: I can save data to a file and read it back next run, on my own.

### Stair 3 — Talk to an AI model in code
Learn: what an API is, pip (installing packages), keeping an API key safe in an env variable,
sending a prompt & reading the reply.
Build: a command-line "ask the AI anything" script.
DONE when: I can run my script, type a question, and get the model's answer back.

### Stair 4 — RAG (feed the model my own documents)
Learn: embeddings (text -> number-lists), a vector store, the RAG loop
(store -> find closest -> paste into prompt -> answer).
Build: "ask my documents" app over 5 of my own files.
DONE when: I ask a question and the app answers using MY files, not general knowledge.

### Stair 5 — Test it + ship it
Learn: write test questions with known answers & score the app, turn a script into a web
service (FastAPI), deploy for free.
Build: deploy the RAG app so a friend can open a link and use it.
DONE when: a friend opens a link and uses my app without me helping.

Through-line: build at every stair, learn the PATTERN (ground in data -> test -> ship)
so tool changes don't set me back.

===================================================================
## 9. THE MISSING 20% — what turns "employable" into "hired"
Do these ALONGSIDE the stairs.
1. Proof others can see — every project on GitHub with a short README.
2. Depth through repetition — build 1-2 more small variations per stair.
3. The basics underneath — Git, command line, how APIs/web requests work (woven into Stairs 3 & 5).
4. Talking about my work — explain WHY I built it that way; one paragraph per project.
5. Applying + rejection — send applications, expect silence, try again. Normal.

===================================================================
## 10. RESOURCES (the ONE best place per topic)
Prefer FREE official docs — always current. Teacher verifies each link LIVE when we reach that stair.

Stair 1 — Python basics
- Official Python Tutorial — https://docs.python.org/3/tutorial/
- Automate the Boring Stuff — https://automatetheboringstuff.com/
- Python for Everybody — https://www.py4e.com/

Stair 2 — Data & files
- Reading/Writing Files — https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files
- csv module — https://docs.python.org/3/library/csv.html

Stair 3 — Talk to an AI model (pick ONE provider, all have free tiers)
- Google Gemini quickstart — https://ai.google.dev/gemini-api/docs/quickstart
- OpenAI quickstart — https://platform.openai.com/docs/quickstart
- Anthropic getting started — https://docs.anthropic.com/en/api/getting-started
- pip — https://pip.pypa.io/en/stable/getting-started/
- venv — https://docs.python.org/3/library/venv.html

Stair 4 — RAG
- LangChain RAG tutorial — https://python.langchain.com/docs/tutorials/rag/
- LlamaIndex starter — https://docs.llamaindex.ai/en/stable/getting_started/starter_example/
- Chroma getting started — https://docs.trychroma.com/getting-started
- freeCodeCamp RAG tutorials — search "freeCodeCamp RAG" on youtube.com

Stair 5 — Test & ship
- FastAPI tutorial — https://fastapi.tiangolo.com/tutorial/
- Hugging Face Spaces — https://huggingface.co/docs/hub/spaces
- Render — https://render.com/docs
- Docker getting started — https://docs.docker.com/get-started/

Missing-20% support
- Git & GitHub — https://docs.github.com/en/get-started/quickstart

===================================================================
## 11. MY DEEPER "WHY" (summary of journal.md)
- The one skill to bet on: AI systems that use YOUR OWN data and can be TRUSTED.
- Breaks into: (1) Embeddings+RAG+vector DBs, (2) agents/tool-use,
  (3) evaluation & safety, (4) shipping (APIs, Docker, one cloud).
- Job titles: AI/ML Engineer (main target), AI Application / LLM Developer (first door),
  Data Engineer (stable), MLOps Engineer (pays well).
- Honest truths: tools change yearly but the PATTERN is stable; pay follows scarcity
  (money is on Stairs 4-5); work-life balance depends on the company, not AI.
- Biggest lesson: I do NOT need to keep up with everything. Learn 5 stairs deeply,
  ignore 95% of the noise.
- (Full original text remains in journal.md.)
