# app.py
"""
============================================================
Reflecta
Cognitive Reflection Interface v6.0

Premium Local AI Reflection Experience

Features:
- Beautiful Cognitive Report
- Direct AI Answer
- Deep Reflection
- Pattern Detection
- Emotional Intelligence
- Bias Analysis
- Motivation Mapping
- Growth Tracking
- Personal Recommendations
- Semantic Memory Dashboard
- Export System

Backend:
- Ollama
- Qwen3:8B

============================================================
"""

import streamlit as st
import json
import time
import uuid
from datetime import datetime


from src.model import (
    generate_response,
    generate_chatbot_response,
    check_model_connection
)

from src.memory import (
    save_memory,
    load_memory,
    get_recent_memories,
    retrieve_semantic_memory,
    get_learning_profile,
    clear_memory,
    delete_chat_memories
)

from src.chat_store import load_chats, save_chats



# ============================================================
# CONFIG
# ============================================================

st.set_page_config(

    page_title="Reflecta | Sahar Nayeri",

    page_icon="🪞",

    layout="wide"

)



# ============================================================
# PREMIUM STYLE
# ============================================================


st.markdown(
"""
<style>
:root { color-scheme: dark; }
.stApp {
    background:
        radial-gradient(ellipse at 50% -15%, rgba(37, 99, 235, .20), transparent 48%),
        linear-gradient(180deg, #08111f 0%, #0b1220 48%, #0b1020 100%);
    color: #e5edf8;
}
.main .block-container { max-width: 1180px; padding-top: 2.4rem; padding-bottom: 7rem; }
[data-testid="stSidebar"] { background: rgba(9, 16, 30, .96); border-right: 1px solid rgba(148, 163, 184, .12); }
[data-testid="stChatMessage"] { background: rgba(17, 28, 46, .72); border: 1px solid rgba(148, 163, 184, .14); border-radius: 18px; padding: 1.05rem 1.25rem; margin: .8rem 0; }
.hero { padding: 1.1rem 0 1.6rem; text-align: center; }
.hero-mark { color: #7dd3fc; font-size: .76rem; font-weight: 750; letter-spacing: .22em; text-transform: uppercase; }
.hero-title { margin: .5rem 0 .3rem; font-size: clamp(2.5rem, 5vw, 3.7rem); line-height: 1.08; font-weight: 800; letter-spacing: -.055em; color: #f8fafc; }
.hero-subtitle { margin: .55rem auto 0; max-width: 690px; color: #a8b7cc; font-size: 1.08rem; line-height: 1.65; }
.hero-note { margin-top: .8rem; color: #7dd3fc; font-size: .82rem; letter-spacing: .025em; }
h2, h3, h4 { letter-spacing: -.025em; }
[data-testid="stChatInput"] { border-color: rgba(125, 211, 252, .32); border-radius: 18px; }
[data-testid="stChatInput"] textarea { min-height: 64px; }
.stButton > button { border-radius: 12px; border: 1px solid rgba(125, 211, 252, .38); transition: all .18s ease; }
.stButton > button:hover { border-color: #7dd3fc; color: #e0f2fe; transform: translateY(-1px); }
[data-testid="stExpander"] { border: 1px solid rgba(148, 163, 184, .18); border-radius: 14px; background: rgba(15, 23, 42, .45); }
[data-testid="stAlert"] { border-radius: 14px; }
[data-testid="stStatusWidget"] { visibility: hidden; }
</style>
""",
unsafe_allow_html=True
)




# ============================================================
# SESSION
# ============================================================


def message_text(message):
    content = message.get("content", "")
    if isinstance(content, dict):
        return " ".join(
            str(content.get(key, "")).strip()
            for key in ("text", "direct_answer", "mindmirror_response", "reflection")
            if content.get(key)
        )
    return str(content)


def previous_chat_context(chats, current_chat_id):
    notes = []
    prior = sorted(
        (chat for chat_id, chat in chats.items() if chat_id != current_chat_id),
        key=lambda chat: chat.get("updated_at", ""),
        reverse=True,
    )
    for chat in prior[:5]:
        title = chat.get("title", "Earlier chat")
        for message in chat.get("messages", [])[-4:]:
            text = " ".join(message_text(message).split())
            if text:
                speaker = "User" if message.get("role") == "user" else "Assistant"
                notes.append(f"[{title}] {speaker}: {text[:700]}")
    return "\n".join(notes[-16:])[:9000]


def create_chat(mode):
    chat_id = uuid.uuid4().hex
    now = datetime.now().isoformat(timespec="seconds")
    st.session_state.chats[chat_id] = {
        "id": chat_id,
        "mode": mode,
        "title": "New conversation",
        "created_at": now,
        "updated_at": now,
        "messages": [],
    }
    save_chats(st.session_state.chats)
    st.session_state.active_chat_id = chat_id
    st.session_state.show_new_chat_picker = False


if "chats" not in st.session_state:
    st.session_state.chats = load_chats()


if "active_chat_id" not in st.session_state:
    latest = sorted(
        st.session_state.chats.items(),
        key=lambda item: item[1].get("updated_at", ""),
        reverse=True,
    )
    st.session_state.active_chat_id = latest[0][0] if latest else None


if "show_new_chat_picker" not in st.session_state:
    st.session_state.show_new_chat_picker = st.session_state.active_chat_id is None


if "pending_delete_chat" not in st.session_state:
    st.session_state.pending_delete_chat = None



if "session_count" not in st.session_state:

    st.session_state.session_count=0



if "depth" not in st.session_state:

    st.session_state.depth="deep"





# ============================================================
# HEADER
# ============================================================


st.markdown(
"""
<section class="hero">
  <div class="hero-mark">SAHAR NAYERI · PORTFOLIO PROJECT 02</div>
  <div class="hero-title">Reflecta</div>
  <div class="hero-subtitle">Choose a general chat for any question, or Reflecta for a direct answer and a deeper personal reflection.</div>
  <div class="hero-note">Your chats and saved reflections are stored on this device.</div>
</section>
""",
unsafe_allow_html=True
)




# ============================================================
# SIDEBAR
# ============================================================


with st.sidebar:


    st.header("Your settings")

    if st.button("＋ New chat", key="new_chat_button", width="stretch"):
        st.session_state.show_new_chat_picker = True

    st.markdown("#### Chat history")
    ordered_chats = sorted(
        st.session_state.chats.items(),
        key=lambda item: item[1].get("updated_at", ""),
        reverse=True,
    )
    for chat_id, chat in ordered_chats:
        row_left, row_trash = st.columns([0.82, 0.18], vertical_alignment="center")
        mode_label = "🪞" if chat.get("mode") == "mindmirror" else "💬"
        label = f"{mode_label} {chat.get('title', 'New conversation')[:26]}"
        with row_left:
            if st.button(
                label,
                key=f"open_chat_{chat_id}",
                type="secondary" if chat_id != st.session_state.active_chat_id else "primary",
                width="stretch",
            ):
                st.session_state.active_chat_id = chat_id
                st.session_state.show_new_chat_picker = False
                st.session_state.pending_delete_chat = None
                st.rerun()
        with row_trash:
            if st.button("🗑", key=f"trash_chat_{chat_id}", help="Delete this chat"):
                st.session_state.pending_delete_chat = chat_id

        if st.session_state.pending_delete_chat == chat_id:
            st.warning(f"Delete ‘{chat.get('title', 'this chat')}’ and its Reflecta reflections?")
            confirm_delete, cancel_delete = st.columns(2)
            with confirm_delete:
                if st.button("Delete", key=f"confirm_delete_chat_{chat_id}", type="primary"):
                    try:
                        delete_chat_memories(chat_id)
                    except Exception as exc:
                        st.warning(f"Chat removed; some learned reflections could not be removed: {exc}")
                    st.session_state.chats.pop(chat_id, None)
                    save_chats(st.session_state.chats)
                    if st.session_state.active_chat_id == chat_id:
                        st.session_state.active_chat_id = None
                        st.session_state.show_new_chat_picker = True
                    st.session_state.pending_delete_chat = None
                    st.rerun()
            with cancel_delete:
                if st.button("Cancel", key=f"cancel_delete_chat_{chat_id}"):
                    st.session_state.pending_delete_chat = None
                    st.rerun()

    st.divider()


    st.session_state.depth = st.select_slider(

        "How much detail?",

        options=[

            "normal",

            "deep",

            "maximum"

        ],

        value="deep"

    )



    status=check_model_connection()

    preferred_models = ["qwen3:8b", "qwen2.5:7b"]
    installed_models = status.get("models", []) if status.get("online") else []
    available_models = [name for name in preferred_models if name in installed_models]
    if not available_models:
        available_models = [status.get("model", "qwen3:8b")]
    model_labels = {
        "qwen3:8b": "Qwen3 8B · newer, stronger analysis",
        "qwen2.5:7b": "Qwen2.5 7B · classic Reflecta model",
    }
    selected_model = st.selectbox(
        "AI model",
        options=available_models,
        format_func=lambda name: model_labels.get(name, name),
        key="selected_model",
        help="Choose which installed local model handles your next message.",
    )



    if status.get("online") and status.get("model_available"):

        st.success(

            "🟢 Local AI Online"

        )

    elif status.get("online"):

        st.warning(f"Ollama is running, but {status.get('model')} is not installed yet.")

    else:

        st.error(

            "🔴 AI Offline"

        )



    st.divider()


    st.write(f"Model: {selected_model}")


    st.write(

        "Backend: Ollama"

    )

    st.caption("Acceleration: automatic GPU offload and CPU threading")





# ============================================================
# DISPLAY REPORT
# ============================================================


def display_report(result):
    st.markdown("### Reflecta reflection")

    understood = result.get("user_understanding", "")
    if understood:
        st.markdown("**What I heard you ask or share**")
        st.info(understood)

    signal_columns = st.columns(3)
    for column, title, key in (
        (signal_columns[0], "Feelings I notice", "emotional_signal"),
        (signal_columns[1], "Interests and priorities", "interests_or_priorities"),
        (signal_columns[2], "Future goals", "future_goals"),
    ):
        value = result.get(key, "")
        if value:
            with column:
                with st.container(border=True):
                    st.markdown(f"**{title}**")
                    st.write(value)

    pattern = result.get("thinking_pattern", "")
    if pattern:
        st.markdown("**A possible thinking pattern**")
        st.write(pattern)

    direct_answer = result.get("direct_answer", "")
    if direct_answer:
        st.markdown("**The answer to your question**")
        st.info(direct_answer)

    personal_response = result.get("mindmirror_response") or result.get("reflection", "")
    if personal_response:
        st.markdown("**A thought from me**")
        st.write(personal_response)

    details = (
        ("Surface thought", "surface_thought"),
        ("Possible underlying drivers", "possible_underlying_drivers"),
        ("Possible thinking bias", "cognitive_bias"),
        ("Motivation", "motivation"),
        ("Growth perspective", "growth_observation"),
        ("What remains uncertain", "uncertainties"),
    )
    if any(result.get(key) for _, key in details):
        with st.expander("A little more detail", expanded=False):
            for title, key in details:
                value = result.get(key, "")
                if value:
                    st.markdown(f"**{title}**")
                    st.write(value)

    steps = result.get("action_steps", [])
    if steps:
        st.markdown("#### A few small next steps")
        for item in steps:
            if isinstance(item, dict):
                description = item.get("description", "")
                number = item.get("step", "")
                if description:
                    st.markdown(f"{number}. {description}" if number else f"- {description}")
            elif item:
                st.markdown(f"- {item}")

    recommendations = result.get("personal_recommendation", [])
    if recommendations:
        st.markdown("#### A few ideas that might help")
        for item in recommendations:
            if isinstance(item, dict):
                recommendation = item.get("recommendation", "")
                reason = item.get("reason", "")
            else:
                recommendation, reason = str(item), ""
            if recommendation:
                with st.container(border=True):
                    st.markdown(f"**{recommendation}**")
                    if reason:
                        st.caption(reason)

    deep_question = result.get("deep_question", "")
    if deep_question:
        st.markdown("#### Something to sit with")
        st.info(deep_question)

    if result.get("processing_time") is not None:
        st.caption(f"Generated locally · {result['processing_time']} seconds")






# ============================================================
# NEW CHAT FLOW

if st.session_state.show_new_chat_picker:
    st.markdown("## Start a new chat")
    st.write("Choose how you want Reflecta to respond in this conversation.")
    choice_left, choice_right = st.columns(2)
    with choice_left:
        with st.container(border=True):
            st.markdown("### 🪞 Reflecta")
            st.write("Get a direct answer plus the reflection shown in your screenshot: what I heard, feelings, priorities, goals, patterns, and next steps.")
            if st.button("Start Reflecta chat", key="start_mindmirror_chat", type="primary", width="stretch"):
                create_chat("mindmirror")
                st.rerun()
    with choice_right:
        with st.container(border=True):
            st.markdown("### 💬 Chatbot")
            st.write("Ask any factual, practical, learning, creative, planning, or personal question and get a natural direct answer.")
            if st.button("Start Chatbot chat", key="start_general_chat", width="stretch"):
                create_chat("chatbot")
                st.rerun()
    st.stop()

active_chat_id = st.session_state.active_chat_id
active_chat = st.session_state.chats.get(active_chat_id)
if active_chat is None:
    st.session_state.active_chat_id = None
    st.session_state.show_new_chat_picker = True
    st.rerun()

chat_messages = active_chat.setdefault("messages", [])
chat_mode = active_chat.get("mode", "mindmirror")
st.session_state.session_count = sum(1 for item in chat_messages if item.get("role") == "user")
st.caption(f"{'🪞 Reflecta' if chat_mode == 'mindmirror' else '💬 Chatbot'} · {active_chat.get('title', 'New conversation')}")

for msg in chat_messages:
    with st.chat_message(msg.get("role", "assistant")):
        if msg.get("role") == "user":
            st.write(message_text(msg))
        elif chat_mode == "chatbot":
            content = msg.get("content", "")
            st.markdown(message_text(msg))
            if isinstance(content, dict) and content.get("processing_time") is not None:
                st.caption(f"Generated locally · {content['processing_time']} seconds")
        else:
            display_report(msg.get("content", {}))

placeholder = "Ask anything…" if chat_mode == "chatbot" else "Ask a question or share what's on your mind…"
user_input = st.chat_input(placeholder)

if user_input:
    request_started = time.time()
    active_chat["messages"].append({"role": "user", "content": user_input})
    if active_chat.get("title") == "New conversation":
        active_chat["title"] = " ".join(user_input.split())[:52] or "New conversation"
    active_chat["updated_at"] = datetime.now().isoformat(timespec="seconds")
    save_chats(st.session_state.chats)
    st.session_state.session_count = sum(1 for item in chat_messages if item.get("role") == "user")

    with st.chat_message("assistant"):
        spinner = "Thinking through your question…" if chat_mode == "chatbot" else "Listening carefully and preparing your reflection…"
        with st.spinner(spinner):
            old_chat_context = previous_chat_context(st.session_state.chats, active_chat_id)
            recent_chat = chat_messages[:-1][-10:]
            model_name = st.session_state.get("selected_model", "qwen3:8b")
            if chat_mode == "chatbot":
                result = generate_chatbot_response(
                    user_input,
                    recent_chat,
                    old_chat_context,
                    model_name,
                )
            else:
                try:
                    related_memories = retrieve_semantic_memory(user_input, limit=3)
                except Exception:
                    related_memories = []
                result = generate_response(
                    user_input,
                    st.session_state.depth,
                    related_memories,
                    recent_chat,
                    get_learning_profile(),
                    model_name=model_name,
                    previous_chat_context=old_chat_context,
                )

        if "error" in result:
            st.error(result["error"])
        elif chat_mode == "chatbot":
            active_chat["messages"].append({"role": "assistant", "content": result})
            st.markdown(result["text"])
            st.caption(f"Generated locally · {result['processing_time']} seconds")
            active_chat["updated_at"] = datetime.now().isoformat(timespec="seconds")
            save_chats(st.session_state.chats)
        else:
            result["processing_time"] = round(time.time() - request_started, 2)
            try:
                save_memory(user_input, result, chat_id=active_chat_id)
            except Exception:
                st.warning("The reflection was generated, but could not be added to long-term learning.")
            active_chat["messages"].append({"role": "assistant", "content": result})
            display_report(result)
            active_chat["updated_at"] = datetime.now().isoformat(timespec="seconds")
            save_chats(st.session_state.chats)

    st.rerun()


# DASHBOARD
# ============================================================


st.divider()


st.header("Your reflection space")



recent=get_recent_memories(

    100

)



a,b,c=st.columns(3)



with a:


    st.metric(

        "Reflections remembered",

        len(recent)

    )


with b:


    st.metric(

        "This chat",

        st.session_state.session_count

    )



with c:


    online=check_model_connection().get(

        "online",

        False

    )


    st.metric(

        "AI",

        "Online" if online else "Offline"

    )





# ============================================================
# MEMORY
# ============================================================


with st.expander(

    "What Reflecta is learning"

):


    learning = get_learning_profile()
    st.caption(f"Learning from {learning['reflection_count']} reflections saved on this device.")
    patterns = learning.get("recurring_patterns", [])
    emotions = learning.get("common_emotions", [])
    if patterns:
        st.markdown("**Patterns that have come up more than once**")
        st.write(" · ".join(f"{item['label']} ({item['count']})" for item in patterns))
    if emotions:
        st.markdown("**Feelings that have come up more than once**")
        st.write(" · ".join(f"{item['label']} ({item['count']})" for item in emotions))
    if not patterns and not emotions:
        st.write("As we chat, Reflecta will gradually notice recurring themes. These are gentle observations, not labels.")

    for memory in recent[-5:]:

        with st.container(border=True):
            metadata = memory.get("metadata") or {}
            if metadata.get("pattern"):
                st.caption(f"Pattern: {metadata['pattern']}")
            st.write(memory.get("memory", ""))

    if st.button("Clear learned profile and saved reflections", key="clear_learning"):
        st.session_state.show_confirm_clear_learning = True
    if st.session_state.get("show_confirm_clear_learning", False):
        st.warning("This will permanently remove saved reflections and the learned profile from this device.")
        confirm_col, cancel_col = st.columns(2)
        with confirm_col:
            if st.button("Clear everything", type="primary", key="confirm_clear_learning_action"):
                clear_memory()
                st.session_state.show_confirm_clear_learning = False
                st.success("Saved reflections and learning profile cleared.")
                st.rerun()
        with cancel_col:
            if st.button("Keep my memories", key="cancel_clear_learning"):
                st.session_state.show_confirm_clear_learning = False
                st.rerun()





# ============================================================
# EXPORT
# ============================================================


data=json.dumps(

    chat_messages,

    ensure_ascii=False,

    indent=4

)



st.download_button(

    "Save this chat",

    data,

    file_name=(

        "mindmirror_"

        +

        datetime.now().strftime(

            "%Y%m%d_%H%M"

        )

        +

        ".json"

    ),

    mime="application/json"

)
