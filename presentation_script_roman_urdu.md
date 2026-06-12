# 5 Minute Presentation Script — Roman Urdu

## Member 1: Problem & Idea (0:00–1:00)
Assalam-o-Alaikum. Hamara project **AI Study Buddy Agent** hai. Iska purpose students ko kisi bhi topic ko easy way mein samjhana hai. Student topic enter karta hai, agent us topic ko simple words mein explain karta hai, phir quiz leta hai. Agar student ka answer wrong ho, to agent dobara easy explanation deta hai aur retry karwata hai. Isliye yeh normal chatbot nahi, balkay learning loop wala LangGraph agent hai.

## Member 2: Architecture (1:00–2:30)
Hamara workflow type **Iterative + Conditional** hai. Ismein pehle topic validate hota hai. Agar topic valid na ho to error response aata hai. Agar topic valid ho to agent explanation generate karta hai, calculator tool use karta hai agar calculation needed ho, phir quiz generate karta hai. Jab user answer submit karta hai to evaluation node check karti hai. Agar answer correct ho to final summary. Agar wrong ho aur attempts baqi hon to graph loop back karta hai: re-explain karta hai aur new quiz generate karta hai. Yeh conditional edge aur loop dono show karta hai.

LangGraph features mein humne TypedDict state, multiple meaningful nodes, conditional edges, retry loop, tool use, MemorySaver with thread_id, Pydantic structured output, aur Streamlit interface use kiya hai.

## Member 3: Live Demo (2:30–4:30)
Ab hum Streamlit app run karenge. Pehle topic **SQL Injection** enter karte hain. Agent explanation aur quiz generate karega. Correct answer dene par final summary show hogi. Ab second demo mein hum **Binary Search** enter karenge aur intentionally wrong answer denge. Agent feedback dega, re-explain karega, aur new quiz generate karega. Isse hamara branching aur looping behaviour clearly demonstrate hota hai.

## Q/A (4:30–5:00)
Thank you. Any questions?
