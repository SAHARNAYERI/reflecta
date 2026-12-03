# Reflecta — Windows setup

Reflecta is ready to install from this package. This offline bundle includes the full application source, Python dependency wheelhouse, and two Ollama models.

## Install

1. Extract the complete installer ZIP to a folder with at least 12 GB of free working space.
2. Run `Install-Reflecta.cmd`.
3. Choose an install location and whether to create a desktop shortcut.
4. Allow setup to prepare Python dependencies and the bundled Qwen3 8B / Qwen2.5 7B models.
5. Open Reflecta and start either a guided reflection or a general chat.

The bundled models occupy about 9.9 GB. Ollama must be installed; if it is missing, setup may offer to install it with `winget`. Python 3.10–3.13 is supported. First use of the sentence-embedding model may download its checkpoint if it is not already cached.

## Local data and intended use

Chats, saved reflections, semantic memory, and profile data are stored on this device. Review or clear them before sharing a computer. Reflecta is an experimental reflection aid. Its output can be inaccurate and is not diagnosis, therapy, or professional advice.

Created by Sahar Nayeri.
