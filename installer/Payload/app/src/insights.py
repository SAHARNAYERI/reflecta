"""
============================================================
Reflecta — Insights Engine
============================================================
Turns raw memory (a list of reflection dicts) into three
higher-level views:

  1. Thinking profile   — dominant patterns & emotions overall
  2. Evolution timeline  — how patterns shift between the
                            first half and second half of history
  3. Streaks & badges    — lightweight gamification to encourage
                            regular reflection

Everything here is pure computation over the in-memory list;
none of it touches disk directly (src/memory.py owns that).
============================================================
"""

from __future__ import annotations

from collections import Counter
from datetime import datetime, timedelta
from typing import Optional


# ------------------------------------------------------------
# Thinking profile
# ------------------------------------------------------------

def generate_insights(memory: Optional[list[dict]]) -> dict:
    """
    Summarize the whole memory into a "thinking profile":
    dominant patterns, dominant emotions, and a short natural
    -language personality blurb.
    """
    memory = memory or []
    if not memory:
        return {
            "dominant_patterns": [],
            "dominant_emotions": [],
            "thinking_personality": ["هنوز داده‌ی کافی برای ساخت پروفایل وجود ندارد."],
            "average_mood": 0.0,
            "total_reflections": 0,
        }

    pattern_counts = Counter(m.get("thinking_pattern", "نامشخص") for m in memory)
    emotion_counts = Counter(m.get("emotional_signal", "نامشخص") for m in memory)

    mood_values = [m.get("mood_score", 0.0) for m in memory if isinstance(m.get("mood_score"), (int, float))]
    average_mood = round(sum(mood_values) / len(mood_values), 2) if mood_values else 0.0

    dominant_patterns = [p for p, _ in pattern_counts.most_common(3)]
    dominant_emotions = [e for e, _ in emotion_counts.most_common(3)]

    personality = _build_personality_blurb(dominant_patterns, dominant_emotions, average_mood, len(memory))

    return {
        "dominant_patterns": dominant_patterns,
        "pattern_counts": dict(pattern_counts),
        "dominant_emotions": dominant_emotions,
        "emotion_counts": dict(emotion_counts),
        "thinking_personality": personality,
        "average_mood": average_mood,
        "total_reflections": len(memory),
    }


def _build_personality_blurb(
    dominant_patterns: list[str],
    dominant_emotions: list[str],
    average_mood: float,
    total: int,
) -> list[str]:
    lines = []

    if dominant_patterns:
        lines.append(f"غالب‌ترین الگوی فکری‌ات «{dominant_patterns[0]}» بوده است.")
    if len(dominant_patterns) > 1:
        lines.append(f"در کنارش، «{dominant_patterns[1]}» هم به‌کرات ظاهر شده.")

    if dominant_emotions:
        lines.append(f"احساس غالب در بازتاب‌هایت «{dominant_emotions[0]}» است.")

    if average_mood > 0.2:
        lines.append("در کل، لحن احساسی بازتاب‌هایت رو به مثبت است.")
    elif average_mood < -0.2:
        lines.append("در کل، لحن احساسی بازتاب‌هایت کمی سنگین‌تر از معمول بوده — به خودت فضا بده.")
    else:
        lines.append("لحن احساسی کلی‌ات نسبتاً متوازن است.")

    lines.append(f"تا الان {total} بازتاب ثبت کرده‌ای — هر بازتاب جدید این تصویر را دقیق‌تر می‌کند.")
    return lines


# ------------------------------------------------------------
# Evolution timeline
# ------------------------------------------------------------

def generate_evolution(memory: Optional[list[dict]]) -> dict:
    """
    Split memory into an older half and a newer half, compare
    pattern frequencies between them, and report which patterns
    are rising, falling, or steady.
    """
    memory = memory or []
    if len(memory) < 4:
        return {"detected_evolution": []}

    midpoint = len(memory) // 2
    older, newer = memory[:midpoint], memory[midpoint:]

    older_counts = Counter(m.get("thinking_pattern", "نامشخص") for m in older)
    newer_counts = Counter(m.get("thinking_pattern", "نامشخص") for m in newer)

    all_patterns = set(older_counts) | set(newer_counts)
    changes = []

    for pattern in all_patterns:
        old_ratio = older_counts.get(pattern, 0) / max(len(older), 1)
        new_ratio = newer_counts.get(pattern, 0) / max(len(newer), 1)
        delta = new_ratio - old_ratio

        if abs(delta) < 0.05:
            continue

        direction = "در حال افزایش ↑" if delta > 0 else "در حال کاهش ↓"
        meaning = (
            f"الگوی «{pattern}» نسبت به قبل {'بیشتر' if delta > 0 else 'کمتر'} دیده می‌شود."
        )
        changes.append({"pattern": pattern, "direction": direction, "meaning": meaning, "delta": round(delta, 2)})

    changes.sort(key=lambda c: abs(c["delta"]), reverse=True)
    return {"detected_evolution": changes[:6]}


def mood_timeline(memory: Optional[list[dict]]) -> list[dict]:
    """Return a chronological [{date, mood_score}] list for charting."""
    memory = memory or []
    points = []
    for entry in memory:
        ts = entry.get("timestamp")
        mood = entry.get("mood_score")
        if ts is None or not isinstance(mood, (int, float)):
            continue
        try:
            dt = datetime.fromisoformat(ts)
        except Exception:
            continue
        points.append({"date": dt, "mood_score": mood})
    points.sort(key=lambda p: p["date"])
    return points


# ------------------------------------------------------------
# Streaks
# ------------------------------------------------------------

def current_streak_days(memory: Optional[list[dict]]) -> int:
    """
    Count consecutive days (ending today or yesterday) that have
    at least one reflection. Breaks the streak if a day is missing.
    """
    memory = memory or []
    if not memory:
        return 0

    days_with_entries = set()
    for entry in memory:
        ts = entry.get("timestamp")
        if not ts:
            continue
        try:
            dt = datetime.fromisoformat(ts)
        except Exception:
            continue
        days_with_entries.add(dt.date())

    if not days_with_entries:
        return 0

    today = datetime.now().date()
    streak = 0
    cursor = today

    # allow the streak to still count if today has no entry yet,
    # as long as yesterday does
    if today not in days_with_entries:
        cursor = today - timedelta(days=1)
        if cursor not in days_with_entries:
            return 0

    while cursor in days_with_entries:
        streak += 1
        cursor -= timedelta(days=1)

    return streak


# ------------------------------------------------------------
# Achievements / badges
# ------------------------------------------------------------

BADGE_DEFINITIONS = [
    {"id": "first_step", "icon": "🌱", "name": "اولین قدم", "desc": "اولین بازتاب را ثبت کن.", "goal": 1},
    {"id": "ten_reflections", "icon": "📘", "name": "دفترچه‌نویس", "desc": "۱۰ بازتاب ثبت کن.", "goal": 10},
    {"id": "fifty_reflections", "icon": "📚", "name": "کاوشگر ذهن", "desc": "۵۰ بازتاب ثبت کن.", "goal": 50},
    {"id": "hundred_reflections", "icon": "🏛", "name": "استاد بازتاب", "desc": "۱۰۰ بازتاب ثبت کن.", "goal": 100},
    {"id": "streak_3", "icon": "🔥", "name": "شروع پیوسته", "desc": "۳ روز پشت‌سرهم بازتاب بنویس.", "goal": 3, "kind": "streak"},
    {"id": "streak_7", "icon": "🔥🔥", "name": "هفته‌ی کامل", "desc": "۷ روز پشت‌سرهم بازتاب بنویس.", "goal": 7, "kind": "streak"},
    {"id": "streak_30", "icon": "🔥🔥🔥", "name": "عادت ماهانه", "desc": "۳۰ روز پشت‌سرهم بازتاب بنویس.", "goal": 30, "kind": "streak"},
    {"id": "diverse_thinker", "icon": "🧩", "name": "ذهن متنوع", "desc": "۵ الگوی فکری متفاوت را تجربه کن.", "goal": 5, "kind": "diversity"},
    {"id": "positive_trend", "icon": "🌤", "name": "روزهای روشن", "desc": "میانگین خلق کلی مثبت باشد.", "goal": 0.15, "kind": "mood"},
]


def compute_achievements(memory: Optional[list[dict]]) -> list[dict]:
    memory = memory or []
    total = len(memory)
    streak = current_streak_days(memory)
    diversity = len({m.get("thinking_pattern", "") for m in memory})

    mood_values = [m.get("mood_score", 0.0) for m in memory if isinstance(m.get("mood_score"), (int, float))]
    avg_mood = sum(mood_values) / len(mood_values) if mood_values else 0.0

    badges = []
    for definition in BADGE_DEFINITIONS:
        kind = definition.get("kind", "count")
        if kind == "streak":
            progress = streak
            earned = streak >= definition["goal"]
        elif kind == "diversity":
            progress = diversity
            earned = diversity >= definition["goal"]
        elif kind == "mood":
            progress = round(avg_mood, 2)
            earned = avg_mood >= definition["goal"] and total >= 5
        else:
            progress = total
            earned = total >= definition["goal"]

        badges.append({**definition, "earned": earned, "progress": progress})

    return badges


def next_badge_hint(memory: Optional[list[dict]]) -> Optional[str]:
    """A short encouraging note about the closest un-earned badge."""
    badges = compute_achievements(memory)
    locked = [b for b in badges if not b["earned"]]
    if not locked:
        return "همه‌ی نشان‌ها را گرفته‌ای! 🎉"

    def _remaining(b: dict) -> float:
        goal = b["goal"]
        progress = b["progress"]
        try:
            return max(goal - progress, 0)
        except TypeError:
            return float("inf")

    closest = min(locked, key=_remaining)
    return f"نزدیک‌ترین نشان بعدی: {closest['icon']} {closest['name']} — {closest['desc']}"

