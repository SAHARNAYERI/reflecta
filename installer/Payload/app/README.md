<div align="center">

<img src="assets/brand/reflecta-github-preview.png" alt="Reflecta — a local-first cognitive reflection workspace by Sahar Nayeri" width="100%">

## Reflecta
### A local-first cognitive reflection workspace

**A Sahar Nayeri portfolio project · 02 / 09**

[Source](https://github.com/SAHARNAYERI/reflecta) · [Windows installer](#windows-installer) · [Capabilities](#what-it-does)

</div>

---

Reflecta is a Python desktop-local web app for reflective conversations. It combines a Streamlit interface, local Ollama models, and on-device conversation memory to help people explore ideas, recurring themes, and possible assumptions in their own writing.

It is a personal software prototype. Generated reflections are suggestions to consider, not clinical assessments, diagnoses, or verified facts about a person.

## What it does

- **Two conversation modes:** open-ended chatbot and guided Reflecta reflection.
- **Structured reflections:** summarize the central idea, possible assumptions, tensions, emotions, and next questions.
- **Conversation memory:** save chat history locally and retrieve related reflections for context.
- **Learning view:** inspect or clear saved reflections and the tentative themes collected over time.
- **Export and continuity:** keep separate conversations and carry useful context forward.
- **Local model service:** send prompts to an Ollama service at `127.0.0.1:11434` by default.

## How it works

```text
Your browser on this computer
          │
          ▼
Reflecta · Streamlit on 127.0.0.1
     ├── Ollama · Qwen3 8B (default)
     ├── local conversation and profile files
     └── ChromaDB semantic retrieval
```

The installer package includes Qwen3 8B and Qwen2.5 7B for Ollama (about 9.9 GB of model data), plus a wheelhouse of Python dependencies. The application defaults to Qwen3 8B. Model files are installed into Ollama's shared model store and may be used by other local Ollama projects.

The semantic-memory code uses `all-MiniLM-L6-v2` through Sentence Transformers. If the embedding model is not already cached, its first use may need an internet connection to fetch the model files; they are then cached locally. The application and its default LLM requests use local services. Do not enter material on a device or service you do not control.

## Windows installer

The full Windows offline installer is approximately **10.3 GB** because it bundles two language models and Python wheels. Download all numbered parts from the GitHub Release, place them in the same folder, and join them with the included `Join-Reflecta-Installer.ps1`. Extract the resulting ZIP, then run `Install-Reflecta.cmd`.

The installer offers an installation folder and desktop shortcut. It places the bundled Ollama models in the shared local model store, creates an isolated Python environment, and installs application dependencies from the included wheelhouse. Ollama is required. The installer can offer to install it using `winget` if it is missing. Python 3.10–3.13 is supported by the installer.

### Run from source

1. Install Python 3.10–3.13 and [Ollama for Windows](https://ollama.com/download/windows).
2. Install the Python dependencies with `python -m pip install -r requirements.txt`.
3. Ensure the `qwen3:8b` model is available in Ollama (or set `MINDMIRROR_MODEL` to a model you have installed).
4. Start the app: `python -m streamlit run app.py --server.address 127.0.0.1 --browser.gatherUsageStats false`.
5. Open the local address printed by Streamlit.

Set `OLLAMA_HOST` to use another Ollama endpoint. The default model setting retains the legacy variable name `MINDMIRROR_MODEL` so existing launch scripts remain compatible.

## Project map

```text
app.py                         Streamlit interface and conversation flow
src/model.py                   Ollama requests and reflection/chat responses
src/memory.py                  Local chat memory, profiles, and retrieval
src/semantic_memory.py         ChromaDB-backed semantic memory
src/profile.py                 Reflection profile utilities
src/prompts.py                 Reflection and chat prompts
src/ui_components.py           Shared interface components
src/ui_theme.py                Theme definitions and CSS loader
assets/brand/                  Reflecta icon and share graphics
installer/                     Windows setup scripts and install notes
```

## Data and privacy notes

- The default Ollama endpoint is loopback (`127.0.0.1`); Ollama must be installed and running locally.
- Conversation history and profile files are written on the device. Review and clear them from the app before sharing a computer.
- ChromaDB stores embeddings and related text locally. The first embedding-model download may contact its model host if the checkpoint is not already cached.
- The installer may use `winget` to install Python or Ollama when either is missing.
- There is no telemetry feature intentionally added by Reflecta. This statement does not describe telemetry or network behavior of Windows, Python packages, Ollama, or other third-party software.

## Scope and limitations

Reflecta generates language-model outputs that can be incomplete, inconsistent, or wrong. Its themes and summaries are exploratory and should not be treated as psychological tests, mental-health advice, a diagnosis, or a substitute for a qualified professional. Avoid relying on its output for high-stakes personal decisions. The output quality depends on the chosen model, hardware, and prompt context.

The installer is Windows-focused. The UI is served locally by Streamlit, and model inference requires a compatible Ollama setup. Two model files occupy about 9.9 GB before extraction and additional disk space is needed for the application, Python environment, and caches.

## Technology

Python · Streamlit · Ollama · Qwen · Sentence Transformers · ChromaDB

## Credits and license

Created and maintained by **Sahar Nayeri**. This release is based on the latest MindMirror AI source and Windows installer supplied for the project; the public-facing product identity and documentation have been refreshed for the Sahar Nayeri portfolio.

No license is included in this release. All rights are reserved by the project owner unless a separate license is added.

</div>
