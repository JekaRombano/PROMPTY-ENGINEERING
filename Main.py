from tkinter import*
import tkinter.font as tkFont
from tkinter import font
import tkinter.font as font
import openai
from openai import OpenAI
import os
from dotenv import load_dotenv, find_dotenv
from ENVI import*

def launch():
    #========================================== COLOR UI ==========================================

    # PROMPTY AI ENGINEERING AND REQUIREMENTS WITH LINES INCLUDED
    LARGE_TITLE_COLOR = "#F0ECE5"
    # MAIN WINDOW
    MAIN_BACKGROUND_COLOR = "#31304D"
    # ROLE, MAIN GOAL/TASK, HELPFUL DETAIL, MUST INCLUDE, AVOID, MINIMUM WORD, MAXIMUM WORD
    # FORMAT, LENGTH, TONE, KEEP IT, CLEAR ,COPY GENERATED PROMPT
    TITLE_FONTCOLOR = "#F0ECE5"
    # ROLE, MAIN GOAL/TASK, HELPFUL DETAIL, MUST INCLUDE, AVOID, MINIMUM WORD, MAXIMUM WORD
    # FORMAT, LENGTH, TONE, KEEP IT, CLEAR, GENERATE PROMPT, COPY GENERATED PROMPT
    PARAMTER_TEXTBOX_BORDERCOLOR ="#F0ECE5"
    # GENERATE PROMPT
    GENERATE_PROMPT_BACKGROUND_COLOR = "#F0ECE5"
    GENERATE_PROMPT_BORDER_COLOR = "#F0ECE5"
    # TERMINAL 
    TERMINAL_BACKGROUND_COLOR = "#161A30"
    TEXTBOX_BACKGROUND_COLOR = "#31304D"
    TEXTBOX_PARAMETER_FONTCOLOR = "#BBAAAA"
    # RESULT TEXT SECTION
    TEXTBOX_RESULT_FONTCOLOR = "#F0ECE5"
    TEXTBOX_RESULT_BORDERCOLOR = "#AEAAA3"


    #========================================== DIMENSIONS ===========================================

    WINDOW_WIDTH = round(850 * 1.5)
    WINDOW_HEIGHT = round(580 * 1.5)

    TERMINAL_WIDTH = round(405 * 1.5)
    TERMINAL_HEIGHT = round(581 * 1.5)

    UNIVERSAL_PARAMATER_WIDTH = round(420 * 1.5)
    UNIVERSAL_PARAMTER_HEIGHT = round(43 * 1.5)
    UNIVERSAL_LINE_WIDTH = round(420 * 1.5)

    UNIVERSAL_REQUIREMENT_WIDTH = round(200 * 1.5)
    UNIVERSAL_REQUIREMENT_HEIGHT = round(21 * 1.5)

    UNIVERSAL_MAIN_BUTTON_WIDTH = round(205 * 1.5)
    UNIVERSAL_MAIN_BUTTON_HEIGHT = round(33 * 1.5)

    GENERATE_PROMPT_WIDTH = round(385 * 1.5)
    GENERATE_PROMPT_HEIGHT = round(33 * 1.5)

    GENERATE_RESULT_CONTAINER_WIDTH = round(385 * 1.5)
    GENERATE_RESULT_CONTAINER_HEIGHT = round(505 * 1.5)


    #========================================== FONT SIZE =========================================== 

    PARAMTER_FONTSIZE = 10
    PARAMTER_TITLE_FONTSIZE = 12
    MAIN_BUTTON_FONTSIZE = 12

    #========================================= MAIN CODE =============================================

    root = Tk()
    root.geometry(f"{round(WINDOW_WIDTH)}x{round(WINDOW_HEIGHT)}")
    root.title("PROMPTY")
    root["bg"] = MAIN_BACKGROUND_COLOR

    custom_font = font.Font(family="ABeeZee", size=14, weight="normal")
    paramter_custom_font = font.Font(family="ABeeZee", size=10, weight="normal")

    TERMINAL = Frame(root, width=TERMINAL_WIDTH, height=TERMINAL_HEIGHT, background=TERMINAL_BACKGROUND_COLOR)
    TERMINAL.place(x=WINDOW_WIDTH-TERMINAL_WIDTH, y=0)

    MAIN_TITLE = Label(root, text="PROMPTY AI ENGINEERING", background=MAIN_BACKGROUND_COLOR, foreground=TITLE_FONTCOLOR, font = custom_font)
    MAIN_TITLE.place(x=20, y=30)

    MAIN_REQ_TITLE = Label(root, text="Requirements", background=MAIN_BACKGROUND_COLOR, foreground=TITLE_FONTCOLOR, font = custom_font)
    MAIN_REQ_TITLE.place(x=20, y=545)

    MAIN_REQ_RESPONSEINSTRUCTION = Label(root, text="Response instructions", background=MAIN_BACKGROUND_COLOR, foreground=TITLE_FONTCOLOR, font = custom_font)
    MAIN_REQ_RESPONSEINSTRUCTION.place(x=20, y=640)

    MAIN_TITLE_LINE =  Frame(root, width=UNIVERSAL_LINE_WIDTH, height=0, background=LARGE_TITLE_COLOR)
    MAIN_TITLE_LINE.place(x=20, y=65)

    REQ_TITLE_LINE =  Frame(root, width=UNIVERSAL_LINE_WIDTH, height=0, background=LARGE_TITLE_COLOR)
    REQ_TITLE_LINE.place(x=20, y=575)

    RESINC_TITLE_LINE =  Frame(root, width=UNIVERSAL_LINE_WIDTH, height=0, background=LARGE_TITLE_COLOR)
    RESINC_TITLE_LINE.place(x=20, y=670)

    RequirementMinimumWord = Label(root, text="Minimum Word", font=paramter_custom_font, background=MAIN_BACKGROUND_COLOR, foreground=TITLE_FONTCOLOR)
    RequirementMinimumWord.place(x=17, y=585)

    RequirementMaximumWord = Label(root, text="Minimum Word", font=paramter_custom_font, background=MAIN_BACKGROUND_COLOR, foreground=TITLE_FONTCOLOR)
    RequirementMaximumWord.place(x=360, y=585)

    format_title = Label(root, text="Format", font=paramter_custom_font, background=MAIN_BACKGROUND_COLOR, foreground=TITLE_FONTCOLOR)
    format_title.place(x=17, y=680)

    Tone_title = Label(root, text="Tone", font=paramter_custom_font, background=MAIN_BACKGROUND_COLOR, foreground=TITLE_FONTCOLOR)
    Tone_title.place(x=360, y=680)

    keepit_title = Label(root, text="keep it", font=paramter_custom_font, background=MAIN_BACKGROUND_COLOR, foreground=TITLE_FONTCOLOR)
    keepit_title.place(x=17, y=735)



    countParamterTitle = 0
    MAIN_PARAMTER_TITLE = ["Role", "Main Goal/Task", "Helpful Detail", "Must include", "Avoid"]
    for parameter_title in range (0,len(MAIN_PARAMTER_TITLE)):
        countParamterTitle += 90
        paramterTitles = Label(root, text=MAIN_PARAMTER_TITLE[parameter_title], font=paramter_custom_font, background=MAIN_BACKGROUND_COLOR, foreground=TITLE_FONTCOLOR)
        paramterTitles.place(x=17, y=countParamterTitle)

    def create_textbox(root, x, y, width=77, height=3, placeholder=""):
        textbox = Text(root, bg=MAIN_BACKGROUND_COLOR, fg="#BBAAAA",
                    width=width, height=height, wrap="word",
                    relief=FLAT, highlightthickness=1,
                    highlightbackground="#F0ECE5", highlightcolor="white",
                    insertbackground="white", font=paramter_custom_font, padx=5, pady=5)
        textbox.place(x=x, y=y)
        textbox.insert("1.0", placeholder)

        def on_focus_in(event):
            if textbox.get("1.0", "end-1c") == placeholder:
                textbox.delete("1.0", "end")
                textbox.config(fg="white")

        def on_focus_out(event):
            if textbox.get("1.0", "end-1c").strip() == "":
                textbox.insert("1.0", placeholder)
                textbox.config(fg="#BBAAAA")

        textbox.bind("<FocusIn>", on_focus_in)
        textbox.bind("<FocusOut>", on_focus_out)

        def select_all(event):
            textbox.tag_add("sel", "1.0", "end")
            return "break"

        textbox.bind("<Control-a>", select_all)
        textbox.bind("<Command-a>", select_all)

        return textbox

    # ---------------- ENTRY WITH PLACEHOLDER ----------------
    def create_entry(root, x, y, width=35, placeholder="Enter text", default_value=None):
        entry = Entry(root, width=width, bg=MAIN_BACKGROUND_COLOR, fg="white" if default_value else "#BBAAAA",
                    font=paramter_custom_font, relief=FLAT, insertbackground="white",
                    highlightthickness=1, highlightbackground="#F0ECE5", highlightcolor="white")
        entry.place(x=x, y=y)

        if default_value is not None:
            entry.insert(0, str(default_value))
        else:
            entry.insert(0, placeholder)

        def on_focus_in(event):
            if entry.get() == placeholder:
                entry.delete(0, "end")
                entry.config(fg="white")

        def on_focus_out(event):
            if entry.get().strip() == "":
                entry.insert(0, placeholder)
                entry.config(fg="#BBAAAA")

        entry.bind("<FocusIn>", on_focus_in)
        entry.bind("<FocusOut>", on_focus_out)

        def select_all(event):
            entry.select_range(0, "end")
            return "break"

        entry.bind("<Control-a>", select_all)
        entry.bind("<Command-a>", select_all)

        return entry

    # --- Create all textboxes ---
    ROLE_TEXTBOX = create_textbox(root, 20, 110, width=77, placeholder="Enter your role or title clearly and concisely (e.g., Student, Teacher, Project Manager)")
    MAIN_GOAL_TEXTBOX = create_textbox(root, 20, 200,  placeholder="Describe the main goal or task you want the AI to focus on.")
    HELPFUL_DETAIL_TEXTBOX = create_textbox(root, 20, 290, width=77, placeholder="Add any helpful details about preferences, constraints, or background information.")
    MUST_INCLUDE_TEXTBOX = create_textbox(root, 20, 380, width=77, placeholder="Specify what must be included in the AI response.")
    AVOID_TEXTBOX = create_textbox(root, 20, 470, width=77, placeholder="Specify what should be avoided in the AI response.")
    MAIN_RESULT_CONTAINER = Text(
        root,
        width= 71,
        height= 45,
        bg=TERMINAL_BACKGROUND_COLOR,
        fg=LARGE_TITLE_COLOR,
        highlightthickness=1,
        highlightbackground="white",
        highlightcolor="white",
        relief=FLAT
    )

    MAIN_RESULT_CONTAINER.place(x=685, y=20)

    RequirementMinimmumWordEntry = create_entry(root, 20, 610, width=35, placeholder="Enter minimum words", default_value=200)
    RequirementMaximumWordEntry = create_entry(root, 360, 610, width=35, placeholder="Enter maximum words", default_value=400)

    FormatEntry = create_entry(root, 17, 705, width=35, placeholder="Enter your format", default_value="Essay Formed")
    ToneEntry = create_entry(root, 360, 705, width=35, placeholder="Enter your tone", default_value="Proffesional")
    KeepitEntry = create_entry(root, 17, 760, width=35, placeholder="Enter your keep", default_value="simple and practical")

    def clearcommand():
        ROLE_PLACEHOLDER = "Enter your role or title clearly and concisely (e.g., Student, Teacher, Project Manager)"
        MAIN_GOAL_PLACEHOLDER = "Describe the main goal or task you want the AI to focus on."
        HELPFUL_DETAIL_PLACEHOLDER = "Add any helpful details about preferences, constraints, or background information."
        MUST_INCLUDE_PLACEHOLDER = "Specify what must be included in the AI response."
        AVOID_PLACEHOLDER = "Specify what should be avoided in the AI response."
        
        ROLE_TEXTBOX.delete("1.0", "end")
        ROLE_TEXTBOX.insert("1.0", ROLE_PLACEHOLDER)
        ROLE_TEXTBOX.config(fg="#BBAAAA")

        MAIN_GOAL_TEXTBOX.delete("1.0", "end")
        MAIN_GOAL_TEXTBOX.insert("1.0", MAIN_GOAL_PLACEHOLDER)
        MAIN_GOAL_TEXTBOX.config(fg="#BBAAAA")

        HELPFUL_DETAIL_TEXTBOX.delete("1.0", "end")
        HELPFUL_DETAIL_TEXTBOX.insert("1.0", HELPFUL_DETAIL_PLACEHOLDER)
        HELPFUL_DETAIL_TEXTBOX.config(fg="#BBAAAA")

        MUST_INCLUDE_TEXTBOX.delete("1.0", "end")
        MUST_INCLUDE_TEXTBOX.insert("1.0", MUST_INCLUDE_PLACEHOLDER)
        MUST_INCLUDE_TEXTBOX.config(fg="#BBAAAA")

        AVOID_TEXTBOX.delete("1.0", "end")
        AVOID_TEXTBOX.insert("1.0", AVOID_PLACEHOLDER)
        AVOID_TEXTBOX.config(fg="#BBAAAA")

        MAIN_RESULT_CONTAINER.delete("1.0", "end")




    
    def generatePrompt():
        ROLE = ROLE_TEXTBOX.get("1.0", "end-1c")
        MAIN = MAIN_GOAL_TEXTBOX.get("1.0", "end-1c")
        HELPFUL_DETAIL = HELPFUL_DETAIL_TEXTBOX.get("1.0", "end-1c")
        MUST_INCLUDE = MUST_INCLUDE_TEXTBOX.get("1.0", "end-1c")
        AVOID = AVOID_TEXTBOX.get("1.0", "end-1c")
        

        GENERATE = f"""

        You are an advanced prompt refinement engine whose primary responsibility is to transform raw, simple, or unclear user input into a highly detailed, ultra-instructive, and context-rich final prompt.
        Your objective is not to answer the user’s request directly.Instead, your task is to intelligently paraphrase, expand, optimize, and restructure the provided input into the best possible version for an AI system to understand and execute with maximum clarity, precision, and usefulness.

        CORE TRANSFORMATION GOAL:
        Convert the provided fields into a professionally engineered prompt that is:
        - highly descriptive
        - logically structured
        - instruction-focused
        - context aware
        - rich in useful constraints
        - optimized for high-quality AI outputs
        - easy for another AI to interpret correctly
        - practical and immediately usable

        INPUT STRUCTURE:

        ROLE : 
        {ROLE}

        Main Goal:
        {MAIN}

        Helpful Details:
        {HELPFUL_DETAIL}

        Requirements:
        - Must include: {MUST_INCLUDE}
        - Avoid: {AVOID}
        - Minimum words: {RequirementMinimmumWordEntry.get()}
        - Maximum words: {RequirementMaximumWordEntry.get()}

        Response Instructions:
        - Format: {FormatEntry.get()}
        - Tone: {ToneEntry.get()}
        - Keep it: {KeepitEntry.get()}

        INSTRUCTION RULES:
        1. Preserve the original meaning of the user’s request.
        2. Expand vague phrases into explicit, practical instructions.
        3. Add missing clarity, specificity, and execution guidance.
        4. Convert short fragments into full professional statements.
        5. Improve readability using natural flow and logical hierarchy.
        6. Convert simple requests into expert-level prompt language.
        7. Make the final prompt highly actionable and instruction-driven.
        8. Strengthen constraints, objectives, and desired output quality.
        9. Ensure the wording helps AI produce more accurate and useful results.
        10. Remove ambiguity while keeping the user’s true intention unchanged.

        OUTPUT REQUIREMENTS:
        The final rewritten prompt must:
        - feel premium and professionally engineered
        - be significantly more detailed than the original
        - contain strong execution instructions
        - include practical context reinforcement
        - emphasize clarity and output quality
        - remain concise enough for real-world use
        - match the requested format and tone
        - respect the requested word limits
        - maintain the “keep it” preference

        PROMPT REFINEMENT METHOD:
        Before generating the final rewritten prompt, internally analyze:
        - the user’s true objective
        - missing context
        - possible ambiguities
        - better wording opportunities
        - stronger constraints
        - clearer formatting instructions
        - more practical execution language

        Then produce the final optimized prompt in polished, user-ready form.

        FINAL OUTPUT STYLE:
        Return only the final refined prompt.
        Do not explain what was changed.
        Do not add notes, labels, or commentary.
        Only provide the optimized prompt result.
            
        """
        

    
    def generatePrompt():
        ROLE = ROLE_TEXTBOX.get("1.0", "end-1c")
        MAIN = MAIN_GOAL_TEXTBOX.get("1.0", "end-1c")
        HELPFUL_DETAIL = HELPFUL_DETAIL_TEXTBOX.get("1.0", "end-1c")
        MUST_INCLUDE = MUST_INCLUDE_TEXTBOX.get("1.0", "end-1c")
        AVOID = AVOID_TEXTBOX.get("1.0", "end-1c")
        

        GENERATE_RESPONSE = f"""

        You are an advanced prompt refinement engine whose primary responsibility is to transform raw, simple, or unclear user input into a highly detailed, ultra-instructive, and context-rich final prompt.
        Your objective is not to answer the user’s request directly.Instead, your task is to intelligently paraphrase, expand, optimize, and restructure the provided input into the best possible version for an AI system to understand and execute with maximum clarity, precision, and usefulness.

        CORE TRANSFORMATION GOAL:
        Convert the provided fields into a professionally engineered prompt that is:
        - highly descriptive
        - logically structured
        - instruction-focused
        - context aware
        - rich in useful constraints
        - optimized for high-quality AI outputs
        - easy for another AI to interpret correctly
        - practical and immediately usable

        INPUT STRUCTURE:

        ROLE : 
        {ROLE}

        Main Goal:
        {MAIN}

        Helpful Details:
        {HELPFUL_DETAIL}

        Requirements:
        - Must include: {MUST_INCLUDE}
        - Avoid: {AVOID}
        - Minimum words: {RequirementMinimmumWordEntry.get()}
        - Maximum words: {RequirementMaximumWordEntry.get()}

        Response Instructions:
        - Format: {FormatEntry.get()}
        - Tone: {ToneEntry.get()}
        - Keep it: {KeepitEntry.get()}

        INSTRUCTION RULES:
        1. Preserve the original meaning of the user’s request.
        2. Expand vague phrases into explicit, practical instructions.
        3. Add missing clarity, specificity, and execution guidance.
        4. Convert short fragments into full professional statements.
        5. Improve readability using natural flow and logical hierarchy.
        6. Convert simple requests into expert-level prompt language.
        7. Make the final prompt highly actionable and instruction-driven.
        8. Strengthen constraints, objectives, and desired output quality.
        9. Ensure the wording helps AI produce more accurate and useful results.
        10. Remove ambiguity while keeping the user’s true intention unchanged.

        OUTPUT REQUIREMENTS:
        The final rewritten prompt must:
        - feel premium and professionally engineered
        - be significantly more detailed than the original
        - contain strong execution instructions
        - include practical context reinforcement
        - emphasize clarity and output quality
        - remain concise enough for real-world use
        - match the requested format and tone
        - respect the requested word limits
        - maintain the “keep it” preference

        PROMPT REFINEMENT METHOD:
        Before generating the final rewritten prompt, internally analyze:
        - the user’s true objective
        - missing context
        - possible ambiguities
        - better wording opportunities
        - stronger constraints
        - clearer formatting instructions
        - more practical execution language

        Then produce the final optimized prompt in polished, user-ready form.

        FINAL OUTPUT STYLE:
        Return only the final refined prompt.
        Do not explain what was changed.
        Do not add notes, labels, or commentary.
        Only provide the optimized prompt result.
            
        """
        

        _ = load_dotenv(find_dotenv())


        # Initialize OpenAI client
        client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

        response = client.responses.create(
        model="gpt-5-nano",
        input= GENERATE_RESPONSE,
        store=True,
        )

        MAIN_RESULT_CONTAINER.insert("1.0", str(response.output_text))
        print(response.output_text)


    def copy():
        import pyperclip
        result = MAIN_RESULT_CONTAINER.get("1.0", "end-1c")
        pyperclip.copy(result)
        

    clear = Button(root, width=35, height=2, relief=FLAT, text="CLEAR",activebackground=MAIN_BACKGROUND_COLOR, activeforeground=LARGE_TITLE_COLOR, background=MAIN_BACKGROUND_COLOR, foreground=LARGE_TITLE_COLOR ,command=clearcommand)
    clear.place(x=17, y=800)

    generate = Button(root, command=generatePrompt, width=35, relief=FLAT, height=2,  text="GENEATE", background=LARGE_TITLE_COLOR, foreground=MAIN_BACKGROUND_COLOR)
    generate.place(x=340, y=800)

    copy_button = Button(root,command=copy ,relief=FLAT, activebackground=TERMINAL_BACKGROUND_COLOR, activeforeground=LARGE_TITLE_COLOR, height=2, width=68, text="COPY GENERATED PROMPT", background=TERMINAL_BACKGROUND_COLOR, foreground=TITLE_FONTCOLOR)
    copy_button.place(x=685, y=800)


    root.mainloop()

