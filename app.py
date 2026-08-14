import streamlit as st
from openai import OpenAI


# ---------------------------------------------------------
# PAGE SETUP
# ---------------------------------------------------------

st.set_page_config(
    page_title="Arushi's Prompt Enhancer",
    page_icon="✨",
    layout="centered"
)

st.title("✨ Arushi's Prompt Enhancer")

st.write(
    "Turn a basic Role + Context + Task into a clear, powerful prompt "
    "optimised for the AI model you plan to use."
)


# ---------------------------------------------------------
# API KEY
# ---------------------------------------------------------

st.subheader("1. Enter your OpenAI API key")

api_key = st.text_input(
    "OpenAI API Key",
    type="password",
    placeholder="sk-..."
)

st.caption(
    "Your API key is used only to make the request during this session "
    "and is not saved by this app."
)


# ---------------------------------------------------------
# USER INPUTS
# ---------------------------------------------------------

st.subheader("2. Tell me what you want to do")

role = st.text_area(
    "Role",
    placeholder=(
        "Example: You are an experienced nutritionist "
        "who specialises in healthy Indian meals."
    ),
    height=100
)

context = st.text_area(
    "Context",
    placeholder=(
        "Example: I am a working professional and want "
        "nutritious meals that are tasty and easy to prepare."
    ),
    height=150
)

task = st.text_area(
    "Task",
    placeholder=(
        "Example: Create a one-week meal plan with "
        "breakfast, lunch, dinner and snacks."
    ),
    height=150
)


# ---------------------------------------------------------
# TARGET AI MODEL / PLATFORM
# ---------------------------------------------------------

st.subheader("3. Where will you use this prompt?")

target_model = st.selectbox(
    "Choose the AI model you plan to paste the prompt into:",
    [
        "ChatGPT",
        "Claude",
        "Gemini",
        "Other / General AI"
    ],
    index=0
)

st.caption(
    "Arushi's Prompt Enhancer will adapt the prompt's structure "
    "and instructions to the selected AI model."
)


# ---------------------------------------------------------
# PROMPT ENHANCEMENT
# ---------------------------------------------------------

if st.button("✨ Enhance Prompt", type="primary"):

    # -----------------------------------------------------
    # VALIDATION
    # -----------------------------------------------------

    if not api_key:
        st.error("Please enter your OpenAI API key.")

    elif not role:
        st.error("Please enter a Role.")

    elif not context:
        st.error("Please enter the Context.")

    elif not task:
        st.error("Please enter the Task.")

    elif not target_model:
        st.error("Please select the AI model you will use.")

    else:

        try:

            # -------------------------------------------------
            # CREATE OPENAI CLIENT
            # -------------------------------------------------

            client = OpenAI(api_key=api_key)


            # -------------------------------------------------
            # MODEL-SPECIFIC PROMPT ENGINEERING GUIDANCE
            # -------------------------------------------------

            model_guidance = {

                "ChatGPT": """
TARGET PLATFORM: ChatGPT

Optimise the final prompt for ChatGPT.

Use a clear hierarchy of instructions and organise the prompt
into logical sections such as role, context, objective, task,
constraints and desired output.

Make instructions explicit and unambiguous.

Use Markdown headings or bullets where useful.

Make the prompt self-contained and easy for ChatGPT to follow.

Do not add unnecessary complexity simply for the sake of
making the prompt longer.
""",

                "Claude": """
TARGET PLATFORM: Claude

Optimise the final prompt for Claude.

Use clear, explicit instructions and well-defined sections.

Where useful, use XML-style tags or similarly clear delimiters
to distinguish context, instructions, constraints and the task.

Clearly separate information that Claude should use as context
from instructions that Claude should follow.

Prioritise clarity, completeness and explicit constraints.

Do not make the prompt unnecessarily complicated.
""",

                "Gemini": """
TARGET PLATFORM: Gemini

Optimise the final prompt for current Gemini models.

Use direct, precise instructions and a clear structure.

Use Markdown headings or XML-style delimiters where helpful.

Clearly separate context from the task.

If the context is substantial, place the relevant context before
the specific task and make the final task/instruction especially
clear.

Explicitly specify the desired output format and level of detail
when useful.

Avoid unnecessary verbosity or overly elaborate prompt-engineering
language.
""",

                "Other / General AI": """
TARGET PLATFORM: General AI model

Create a platform-neutral prompt that should work well across
modern AI assistants.

Use clear sections for role, context, objective, task,
constraints and desired output.

Make all important instructions explicit.

Keep the prompt self-contained, clear and easy to follow.
"""
            }


            selected_guidance = model_guidance[target_model]


            # -------------------------------------------------
            # MASTER PROMPT ENGINEERING INSTRUCTIONS
            # -------------------------------------------------

            instructions = f"""
You are an expert prompt engineer.

Your job is to transform the user's Role, Context, Task and
selected target AI model into ONE highly effective prompt that
the user can copy and paste into that target AI model.

IMPORTANT:

1. DO NOT answer or execute the user's Task.

2. Your output must contain ONLY the improved prompt.

3. The improved prompt must preserve the user's actual objective
   and intent.

4. Make the prompt specific, clear, structured and actionable.

5. Improve the user's prompt rather than simply repeating it.

6. Add useful structure, constraints, output requirements and
   considerations when they would materially improve the eventual
   answer.

7. Do NOT invent important facts about the user.

8. Clearly distinguish between:
   - information explicitly provided by the user
   - reasonable assumptions
   - information that needs clarification

9. The improved prompt MUST instruct the target AI to clarify
   assumptions with the user BEFORE providing its substantive
   response whenever assumptions could materially affect the answer.

10. The improved prompt must tell the target AI not to silently
    make important assumptions.

11. Where appropriate, the improved prompt should ask the target AI
    to identify any missing information that would significantly
    change the answer.

12. The improved prompt should specify a useful output format when
    the user's task would benefit from one.

13. Do not make the improved prompt unnecessarily long.
    Every instruction should serve a purpose.

14. Do not provide an explanation of what you changed.

15. Do not provide commentary before or after the prompt.

16. Return ONLY the final, copy-paste-ready prompt.

TARGET MODEL:
{target_model}

MODEL-SPECIFIC GUIDANCE:
{selected_guidance}

USER INPUT:

ROLE:
{role}

CONTEXT:
{context}

TASK:
{task}
"""


            # -------------------------------------------------
            # CALL OPENAI RESPONSES API
            # -------------------------------------------------

            response = client.responses.create(
                model="gpt-5",
                instructions=instructions,
                input=f"""
The user wants to create an enhanced prompt for:

Target AI model: {target_model}

Role:
{role}

Context:
{context}

Task:
{task}
""",
                store=False
            )


            # -------------------------------------------------
            # GET GENERATED PROMPT
            # -------------------------------------------------

            improved_prompt = response.output_text


            # -------------------------------------------------
            # DISPLAY RESULT
            # -------------------------------------------------

            st.subheader("4. Your improved prompt")

            st.text_area(
                "Copy your prompt from here:",
                value=improved_prompt,
                height=600
            )


        # -----------------------------------------------------
        # ERROR HANDLING
        # -----------------------------------------------------

        except Exception as e:

            st.error(
                "Something went wrong while contacting OpenAI."
            )

            st.caption(
                f"Technical details: {e}"
            )
