"""
============================================================
Reflecta
Advanced UI Components Layer
============================================================
"""

import streamlit as st
import json


# ============================================================
# Helpers
# ============================================================

def safe_text(value):
    if value is None:
        return "Not available"

    if isinstance(value, (dict, list)):
        return json.dumps(
            value,
            ensure_ascii=False,
            indent=2
        )

    return str(value)



# ============================================================
# Header
# ============================================================

def render_header():

    st.markdown(
        """
        <div class="mm-title">
        🪞 Reflecta
        </div>

        <div class="mm-sub">
        Cognitive Reflection Intelligence
        <br>
        Memory • Semantic Understanding • Self Observation
        </div>
        """,
        unsafe_allow_html=True
    )

    st.divider()



# ============================================================
# Messages
# ============================================================

def render_message(role, content):

    if role == "user":

        st.markdown(
            f"""
            <div class="user-box">

            <b>👤 You</b>

            <br><br>

            {safe_text(content)}

            </div>
            """,
            unsafe_allow_html=True
        )

    else:

        render_analysis_card(content)



# ============================================================
# AI Reflection Renderer
# ============================================================

def render_analysis_card(result):


    if not isinstance(result, dict):

        st.write(result)
        return



    if "error" in result:

        st.error(
            result["error"]
        )

        return



    # Clean duplicate JSON problem

    if "reflection" in result:

        reflection = result["reflection"]

    else:

        reflection = "Reflecta could not generate reflection."



    st.markdown(
        """
        <div class="ai-box">

        <b>
        🪞 Reflecta Reflection
        </b>

        </div>
        """,
        unsafe_allow_html=True
    )



    st.write(
        reflection
    )



    st.divider()



    # Main Cards

    c1,c2,c3 = st.columns(3)


    with c1:

        create_card(
            "🧩 Thinking Pattern",
            result.get(
                "thinking_pattern",
                "Unknown"
            )
        )


    with c2:

        create_card(
            "💭 Emotional Signal",
            result.get(
                "emotional_signal",
                "Unknown"
            )
        )


    with c3:

        create_card(
            "🎯 Confidence",
            result.get(
                "confidence_score",
                "0"
            )
        )



    st.divider()



    # Deep analysis


    with st.expander(
        "🔬 Deep Cognitive Analysis",
        expanded=True
    ):


        analysis_sections = [

            (
                "🧠 Cognitive Bias",
                "cognitive_bias"
            ),

            (
                "📚 Historical Connection",
                "historical_connection"
            ),

            (
                "🌱 Growth Observation",
                "growth_observation"
            ),

            (
                "❓ Deep Question",
                "deep_question"
            )

        ]



        for title,key in analysis_sections:


            value=result.get(
                key,
                ""
            )


            if value:


                st.markdown(
                    f"""
                    ### {title}

                    {safe_text(value)}
                    """
                )



    # Action plan

    if "action_steps" in result:


        st.divider()


        st.subheader(
            "🚀 Action Plan"
        )


        steps=result["action_steps"]


        if isinstance(
            steps,
            list
        ):


            for step in steps:


                if isinstance(step,dict):

                    st.markdown(
                        f"""
                        **Step {step.get("step","")}**

                        {step.get("description","")}
                        """
                    )

                else:

                    st.write(step)



    # Processing

    if "processing_time" in result:


        st.caption(
            f"Processing time: {result['processing_time']}s"
        )




# ============================================================
# Card
# ============================================================


def create_card(title,value):


    st.markdown(
        f"""
        <div class="mm-card">


        <span class="tag">

        {title}

        </span>


        <br><br>


        {safe_text(value)}


        </div>
        """,
        unsafe_allow_html=True
    )



# ============================================================
# Sidebar
# ============================================================


def render_sidebar():


    with st.sidebar:


        st.markdown(
            """
            ## 🪞 Reflecta Control

            Local Cognitive Engine
            """
        )


        st.divider()



        st.success(
            """
            Features:

            ✅ Reflection

            ✅ Memory

            ✅ Pattern Detection

            ✅ Personal Evolution

            """
        )


        st.divider()



        if st.button(
            "🗑 Clear Chat",
            key="clear_chat"
        ):

            st.session_state.messages=[]

            st.rerun()



        st.caption(
            "Private Offline AI System"
        )




# ============================================================
# Footer
# ============================================================


def render_footer():

    st.markdown(
        """
        <div class="mm-footer">

        Reflecta

        <br>

        Private Cognitive Reflection Engine

        </div>
        """,
        unsafe_allow_html=True
    )