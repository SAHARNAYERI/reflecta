<div align="center">

<img src="assets/brand/reflecta-github-preview.png" alt="Reflecta — a place to think in layers, by Sahar Nayeri" width="100%">

# Reflecta

### A place to think in layers.

**A local-first conversation workspace for a clearer perspective.**

**Sahar Nayeri · Independent Software · Project 02 / 09**

[Explore the source](https://github.com/SAHARNAYERI/reflecta) · [Windows releases](https://github.com/SAHARNAYERI/reflecta/releases) · [Run locally](#run-from-source)

</div>

---

Some thoughts are easier to understand when we can look at them from another angle. **Reflecta** gives a conversation room to unfold: ask a question, share what is on your mind, and receive a thoughtful response that separates what you said from what a model tentatively notices.

Built by **Sahar Nayeri**, Reflecta brings together guided reflection, everyday chat, local conversation history, and a memory view in one carefully designed Python app. It runs on your computer with Ollama, so your conversations are handled by a model served locally by default.

> Reflecta is an experimental personal software project. Its reflections are prompts for thought, not diagnoses, psychological tests, or professional advice. Model output can be mistaken or incomplete.

## The experience

### Two ways into a conversation

- **Reflecta reflection** responds to a question or thought with a direct answer, a personal reflection, and a structured view of possible signals.
- **Open chat** offers a general conversational mode without the reflection report format.

### A report that leaves room for uncertainty

Depending on the conversation, a reflection can include:

- What Reflecta understood you to ask or share
- Feelings, priorities, and goals that may be present
- A possible thinking pattern, with its uncertainty kept visible
- A direct answer and a separate reflective response
- Possible drivers, a bias to consider, motivation, and a growth perspective
- Small next steps, personal ideas, and a question to sit with

These are model-generated interpretations, not established facts about the person using the app.

### Continuity you can inspect

Reflecta keeps conversations on the device, retrieves related saved reflections for context, and shows tentative recurring themes in its learning view. You can export your conversation data as JSON and clear the saved profile and reflections from inside the app.

### Local models, chosen in the app

The interface can use the installed **Qwen3 8B** model or **Qwen2.5 7B** through Ollama. Qwen3 8B is the default. The project is designed to work with local model inference; the default Ollama address is `127.0.0.1:11434`.

## How Reflecta works

```mermaid
flowchart LR
    P[You] -->|local browser| UI[Reflecta · Streamlit]
    UI -->|loopback request| O[Ollama]
    O --> M[Qwen3 8B or Qwen2.5 7B]
    UI --> H[Local chat history]
    UI --> V[Local semantic memory]
    UI --> J[JSON export]
```

The Streamlit interface talks to Ollama on the same computer by default. Chat history, profile data, and semantic-memory data are stored locally by the app. Reflecta uses the `all-MiniLM-L6-v2` Sentence Transformers checkpoint for semantic memory; if it is not already cached, its first use may need an internet connection to download that checkpoint. The two Ollama models are placed in Ollama's shared model store and can be used by other local Ollama projects.

## Windows installer

Editable Windows setup scripts and the complete installer application source are included under `installer/`. The source repository does not include the multi-gigabyte model blobs or Python wheelhouse. To use Reflecta from this checkout, install Python and Ollama, then follow [Run from source](#run-from-source).

A separate offline bundle has been prepared locally. It is approximately **10.3 GB** and includes a Python dependency wheelhouse plus about 9.9 GB of Ollama model data. The bundle is split into six parts for release hosting; those binary parts have not yet been attached to this GitHub repository. Once published, download every numbered `.part` file and the SHA-256 manifest to one folder, join them with `Join-Reflecta-Installer.ps1`, extract the resulting ZIP, and run `Install-Reflecta.cmd`.

The installer creates an isolated Python environment, places both models in Ollama's shared model store, and offers a desktop shortcut. Ollama is required; setup may offer to install it through `winget` if missing. The installer supports Python 3.10–3.13 and may use `winget` to install Python if it is missing. Leave additional disk space for the extracted installer, Python environment, and model cache.

## Run from source

### Requirements

- Windows, macOS, or Linux with Python **3.10 or newer**
- [Ollama](https://ollama.com/download) installed and running locally
- `qwen3:8b` available in Ollama, or another compatible model selected through `MINDMIRROR_MODEL`

### Start

```bash
python -m venv .venv
```

Activate the environment, then install the application requirements:

```bash
python -m pip install -r requirements.txt
```

Make sure the model is available:

```bash
ollama pull qwen3:8b
```

Start the app on loopback:

```bash
python -m streamlit run app.py --server.address 127.0.0.1 --browser.gatherUsageStats false
```

Open the local address printed by Streamlit. The default Ollama endpoint is `http://127.0.0.1:11434`. Set `OLLAMA_HOST` if your local Ollama service uses another address. `MINDMIRROR_MODEL` is the current model environment-variable name retained by the source for compatibility with the supplied launch scripts.

## Project map

```text
app.py                              Streamlit interface, chats, reflection report, JSON export
src/model.py                       Ollama connection and response generation
src/chat_store.py                  Persistent conversation history
src/memory.py                      Saved reflections and retrieval helpers
src/semantic_memory.py              ChromaDB semantic-memory implementation
src/profile.py                      Learning-profile utilities
src/prompts.py                      Reflection and chat prompt material
src/ui_components.py                Reusable interface components
src/ui_theme.py                     Theme definitions and shared styling
assets/brand/                       Reflecta icon and GitHub project artwork
installer/                          Rebranded Windows installer source and instructions
installer/Payload/app/              Full application source included in the installer
scripts/                            Diagnostics and release-support scripts
```

The repository includes the complete available application and installer source. The large wheelhouse and Ollama model blobs belong to the separate installer package rather than Git history.

## Privacy, safety, and limits

- Reflecta's default inference endpoint is local Ollama at `127.0.0.1`; it does not require a Reflecta cloud account.
- Conversation history and semantic memory are stored on the device in the app's local data and profile files. Review them before sharing the computer.
- The first use of `all-MiniLM-L6-v2` may contact its model host if its files are not already cached.
- The installer may use `winget` to install Python or Ollama when they are missing.
- No telemetry feature is intentionally added by Reflecta. This does not describe the network behavior of Windows, Python packages, Ollama, or other third-party software.
- Generated reflections can be inaccurate, overly confident, or shaped by limited conversation context. They are exploratory language-model output, not psychological assessment, diagnosis, mental-health advice, or a substitute for a qualified professional. Do not rely on them for high-stakes decisions.

## Built with

**Python · Streamlit · Ollama · Qwen · ChromaDB · Sentence Transformers**

## Project notes

Reflecta is the second project in Sahar Nayeri's nine-project portfolio. This release continues the latest supplied MindMirror AI source and installer under a new product identity; internal compatibility names remain in parts of the source and local data schema.

No project license is included. All rights are reserved by the project owner unless a separate license is added. Third-party components and model artifacts remain subject to their own terms.
