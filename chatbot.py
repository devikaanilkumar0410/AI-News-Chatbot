# import os

# from dotenv import load_dotenv
# from langchain_google_genai import ChatGoogleGenerativeAI

# load_dotenv()

# llm = ChatGoogleGenerativeAI(
#     model="gemini-2.5-flash",
#     google_api_key=os.getenv(
#         "GEMINI_API_KEY"
#     )
# )


# def ask_news(question):

#     try:

#         with open(
#             "data/news.txt",
#             "r",
#             encoding="utf-8"
#         ) as file:

#             news = file.read()

#     except:

#         return (
#             "No news loaded"
#         )

#     prompt = f"""
# You are a news chatbot.

# Answer ONLY from the collected article text.

# NEWS:
# {news}

# QUESTION:
# {question}

# If answer not found,
# say:
# 'Information not available in collected news.'
# """

#     response = llm.invoke(
#         prompt
#     )

#     return response.content





# from langchain_google_genai import ChatGoogleGenerativeAI
# import os
# from dotenv import load_dotenv

# load_dotenv()

# llm = ChatGoogleGenerativeAI(
#     model="gemini-2.5-flash",
#     google_api_key=os.getenv("GEMINI_API_KEY")
# )


# def summarize_news(articles):
#     """
#     Convert multiple news articles into a single daily news digest.
#     """

#     if not articles:
#         return "No news available."

#     combined = ""

#     for i, a in enumerate(articles, 1):
#         combined += f"""
# ARTICLE {i}
# TITLE: {a['title']}
# CONTENT: {a['content'][:2000]}
# URL: {a['url']}
# """

#     prompt = f"""
# You are a professional news editor.

# Create a DAILY NEWS DIGEST from these articles.

# Rules:
# - Group similar news (Tech, World, Business, Sports, etc.)
# - Remove duplicates
# - Keep it short and readable
# - Use bullet points
# - End with "Top 5 Key Insights"

# ARTICLES:
# {combined}
# """

#     response = llm.invoke(prompt)
#     return response.content



# from langchain_google_genai import ChatGoogleGenerativeAI
# import os
# from dotenv import load_dotenv

# load_dotenv()

# llm = ChatGoogleGenerativeAI(
#     model="gemini-2.5-flash",
#     google_api_key=os.getenv("GEMINI_API_KEY")
# )

# # ----------------------------
# # 1. QUERY REWRITER (FIXED)
# # ----------------------------
# def rewrite_query(query: str):
#     prompt = f"""
# You are a news search query optimizer.

# Convert the user query into a precise search query for a news API.

# RULES:
# - Keep ALL important names (teams, people, events)
# - Do NOT generalize topics
# - For sports, ALWAYS include both teams and "match" or "live updates"
# - Do NOT remove event context (World Cup, IPL, etc.)
# - Return ONLY keywords (no sentences)

# EXAMPLES:
# User: Netherlands vs Japan LIVE FIFA World Cup 2026
# → Netherlands vs Japan World Cup 2026 match live updates

# User: today's news
# → world news today

# User: AI in healthcare
# → AI healthcare latest news

# User input: {query}
# """

#     response = llm.invoke(prompt)
#     return response.content.strip()


# # ----------------------------
# # 2. FILTER FUNCTION (IMPORTANT FIX)
# # ----------------------------
# def filter_articles(articles, query):
#     if not articles:
#         return []

#     query_words = query.lower().split()
#     filtered = []

#     for a in articles:
#         text = (a["title"] + " " + a["content"]).lower()

#         # keep article only if it matches query keywords
#         if any(word in text for word in query_words):
#             filtered.append(a)

#     # fallback: if filtering removes everything, return top 3
#     return filtered if filtered else articles[:3]


# # ----------------------------
# # 3. SUMMARIZER (UNCHANGED BUT CLEAN)
# # ----------------------------
# def summarize_news(articles):
#     if not articles:
#         return "No news available."

#     combined = ""

#     for i, a in enumerate(articles, 1):
#         combined += f"""
# ARTICLE {i}
# TITLE: {a['title']}
# CONTENT: {a['content'][:2000]}
# URL: {a['url']}
# """

#     prompt = f"""
# You are a professional news editor.

# Create a DAILY NEWS DIGEST.

# RULES:
# - Group similar news (Sports, World, Tech, etc.)
# - Remove duplicates
# - Keep it short and readable
# - Use bullet points
# - End with "Top 5 Key Insights"

# ARTICLES:
# {combined}
# """

#     response = llm.invoke(prompt)
#     return response.content




from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def summarize_news(articles):

    if not articles:
        return "No news available."

    combined = ""

    for i, a in enumerate(articles, 1):
        combined += f"""
ARTICLE {i}
TITLE: {a['title']}
CONTENT: {a['content']}
URL: {a['url']}
"""

    prompt = f"""
You are a professional AI news assistant.

Create a DAILY NEWS DIGEST:

Rules:
- Group similar news (World, Sports, Tech, Business)
- Remove duplicates
- Keep it short and clear
- Use bullet points
- End with "Top 5 Key Insights"
- Maximum 150 words

ARTICLES:
{combined}
"""

    response = client.chat.completions.create(
        model="llama-3.1-70b-versatile",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content



