# AI Study Buddy Agent with Quiz Retry Loop

## 1. Agent Description
AI Study Buddy is a LangGraph-powered learning assistant for students. The student enters a topic, the agent explains it in simple words, generates a quiz, checks the answer, and if the answer is wrong, the agent explains again and asks a new quiz question.

## 2. Domain
Education

## 3. Workflow Type
**Iterative + Conditional Workflow**

Why this workflow?
- The agent does not just run in a straight line.
- It makes a decision after checking the student's answer.
- If the answer is wrong, it loops back to re-explain and generate a new quiz.
- If the answer is correct, it ends with a final summary.

## 4. LangGraph Features Used

| Feature | Where Used |
|---|---|
| State management with TypedDict | `StudyBuddyState` in `agent.py` |
| At least 3 meaningful nodes | validate, explain, calculator tool, generate quiz, evaluate answer, remediate, final summary |
| Conditional edges | `route_after_validation()` and `route_after_evaluation()` |
| Loop | Wrong answer → remediate explanation → generate quiz again |
| Tool use | `calculator` tool in `calculator_tool_node()` |
| Memory / Persistence | `MemorySaver()` with `thread_id` in `build_graph()` and `app.py` |
| Structured output | Pydantic models `QuizQuestion` and `AnswerEvaluation` with `with_structured_output()` |
| Streamlit interface | `app.py` |

## 5. Graph Flow

```mermaid
flowchart TD
    A([Start]) --> B[Validate Topic]
    B --> C{Valid topic?}
    C -- No --> Z[Error Response] --> END([End])
    C -- Yes, no answer yet --> D[Explain Topic]
    D --> E[Calculator Tool Node]
    E --> F[Generate Quiz]
    F --> G[Await Student Answer]
    G --> END
    C -- User submitted answer --> H[Evaluate Answer]
    H --> I{Correct or attempts finished?}
    I -- Correct --> J[Final Summary] --> END
    I -- Max attempts reached --> J
    I -- Wrong, retry left --> K[Remediate Explanation]
    K --> F
```

## 6. Project Structure

```text
AI_Study_Buddy_LangGraph_Project/
├── README.md
├── agent.py
├── agent.ipynb
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
├── flowchart/
│   └── study_buddy_flowchart.png
├── slides/
│   └── AI_Study_Buddy_Presentation.pptx
└── presentation_script_roman_urdu.md
```

## 7. Setup Instructions

### Step 1: Create virtual environment

```bash
python -m venv .venv
source .venv/bin/activate   # Mac/Linux
# .venv\Scripts\activate    # Windows
```

### Step 2: Install packages

```bash
pip install -r requirements.txt
```

### Step 3: Add API key

Create a file named `.env` in the project folder:

```bash
OPENAI_API_KEY=your-real-api-key-here
```

Important: Do not upload your real `.env` file to GitHub.

### Step 4: Run Streamlit app

```bash
streamlit run app.py
```

## 8. Demo Inputs

Use these during presentation:

### Demo 1: Correct-answer path
Topic:
```text
SQL Injection
```
Answer the quiz correctly to show the agent ending with a final summary.

### Demo 2: Retry loop path
Topic:
```text
Binary Search
```
Give a wrong answer first. The agent will re-explain and generate a new quiz.

### Demo 3: Tool-use path
Topic:
```text
Explain 12 / 3
```
The calculator tool node will detect and solve the expression.

## 9. Presentation Plan

| Time | Speaker | What to Say |
|---|---|---|
| 0:00–1:00 | Member 1 | Problem and idea |
| 1:00–2:30 | Member 2 | Workflow type, graph, nodes, conditional edge, loop |
| 2:30–4:30 | Member 3 | Live demo on Streamlit with 2 inputs |
| 4:30–5:00 | All | Q/A |

## 10. GitHub Submission Checklist

- [ ] README.md added
- [ ] agent.py added
- [ ] agent.ipynb added with graph visualization
- [ ] app.py runs with `streamlit run app.py`
- [ ] flowchart image added
- [ ] slides added
- [ ] requirements.txt added
- [ ] .env.example added
- [ ] Real `.env` not committed
