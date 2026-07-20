# import streamlit as st
# from news_tool import get_news


# st.set_page_config(
#     page_title="News Chatbot"
# )

# st.title(
#     "📰 News Chatbot"
# )

# query = st.chat_input(
#     "Ask for news..."
# )

# if query:

#     with st.chat_message(
#         "user"
#     ):
#         st.write(
#             query
#         )

#     result = get_news.invoke(
#         query
#     )

#     with st.chat_message(
#         "assistant"
#     ):
#         st.write(
#             result
#         )

#     try:

#         with open(
#             "data/news.txt",
#             "r",
#             encoding="utf-8"
#         ) as file:

#             content = (
#                 file.read()
#             )

#         st.text_area(
#             "Collected News",
#             content,
#             height=400
#         )

#     except:

#         st.error(
#             "No news found"
#         )




# import streamlit as st

# from news_tool import get_news
# from chatbot import ask_news


# st.set_page_config(
#     page_title="News Chatbot"
# )

# st.title(
#     "📰 News Chatbot"
# )

# if "loaded" not in st.session_state:
#     st.session_state.loaded = False


# user_message = st.chat_input(
#     "Ask anything..."
# )


# if user_message:

#     with st.chat_message(
#         "user"
#     ):
#         st.write(
#             user_message
#         )

#     lower = user_message.lower()

#     # Fetch news automatically
#     if (
#         "news" in lower
#         or "today" in lower
#         or "latest" in lower
#     ):

#         with st.spinner(
#             "Collecting latest news..."
#         ):

#             result = get_news.invoke(
#                 user_message
#             )

#             st.session_state.loaded = True

#         with st.chat_message(
#             "assistant"
#         ):
#             st.write(
#                 "Latest news collected."
#             )

#         try:

#             with open(
#                 "data/news.txt",
#                 "r",
#                 encoding="utf-8"
#             ) as file:

#                 content = file.read()

#             st.text_area(
#                 "News",
#                 content,
#                 height=350
#             )

#         except:

#             st.error(
#                 "No news available"
#             )

#     else:

#         if (
#             st.session_state.loaded
#         ):

#             answer = ask_news(
#                 user_message
#             )

#             with st.chat_message(
#                 "assistant"
#             ):
#                 st.write(
#                     answer
#                 )

#         else:

#             with st.chat_message(
#                 "assistant"
#             ):
#                 st.write(
#                     "Ask for news first."
#                 )


# import streamlit as st
# from news_tool import get_news
# from chatbot import summarize_news

# st.set_page_config(page_title="News Chatbot", layout="centered")

# st.title("📰 AI News Chatbot")

# # Store articles in memory
# if "articles" not in st.session_state:
#     st.session_state.articles = []

# if "news_loaded" not in st.session_state:
#     st.session_state.news_loaded = False


# # Chat input
# user_message = st.chat_input("Ask: today's news, latest news, tech news...")

# if user_message:

#     lower = user_message.lower()

#     # -----------------------------
#     # STEP 1: FETCH NEWS
#     # -----------------------------
#     if "news" in lower or "today" in lower or "latest" in lower:

#         with st.chat_message("user"):
#             st.write(user_message)

#         with st.chat_message("assistant"):
#             with st.spinner("Fetching latest news..."):

#                 result = get_news.invoke(user_message)

#                 if isinstance(result, dict):
#                     st.session_state.articles = result.get("articles", [])
#                     st.session_state.news_loaded = True
#                 else:
#                     st.session_state.articles = []
#                     st.session_state.news_loaded = False

#             if st.session_state.articles:
#                 st.success(f"Fetched {len(st.session_state.articles)} articles")

#                 # DISPLAY ARTICLES
#                 for i, a in enumerate(st.session_state.articles, 1):
#                     st.markdown(f"### 📰 {i}. {a['title']}")
#                     st.write(a["content"][:500] + "...")
#                     st.link_button("Read full article", a["url"])
#                     st.divider()
#             else:
#                 st.warning("No articles found.")

#     # -----------------------------
#     # STEP 2: SUMMARIZE NEWS
#     # -----------------------------
#     else:

#         with st.chat_message("user"):
#             st.write(user_message)

#         if st.session_state.news_loaded and st.session_state.articles:

#             with st.chat_message("assistant"):
#                 with st.spinner("Generating news summary..."):

#                     summary = summarize_news(st.session_state.articles)

#                     st.write(summary)

#         else:

#             with st.chat_message("assistant"):
#                 st.warning("Please ask for news first (e.g., 'today news').")



# import streamlit as st
# from news_tool import get_news
# from chatbot import summarize_news, rewrite_query

# st.set_page_config(page_title="News Chatbot", layout="centered")

# st.title("📰 AI News Chatbot")

# if "articles" not in st.session_state:
#     st.session_state.articles = []

# user_message = st.chat_input("Ask anything (news, sports, world, etc.)")

# if user_message:

#     st.chat_message("user").write(user_message)

#     # -----------------------------
#     # STEP 1: ALWAYS REWRITE QUERY
#     # -----------------------------
#     clean_query = rewrite_query(user_message)

#     # -----------------------------
#     # STEP 2: FETCH NEWS EVERY TIME
#     # -----------------------------
#     with st.chat_message("assistant"):
#         with st.spinner("Fetching news..."):

#             result = get_news.invoke(clean_query)

#             if isinstance(result, dict):
#                 articles = result.get("articles", [])
#                 st.session_state.articles = articles
#             else:
#                 articles = []

#         # -----------------------------
#         # STEP 3: SHOW ARTICLES
#         # -----------------------------
#         if articles:
#             st.success(f"Fetched {len(articles)} articles")

#             for i, a in enumerate(articles, 1):
#                 st.markdown(f"### 📰 {i}. {a['title']}")
#                 st.write(a["content"][:500] + "...")
#                 st.link_button("Read full article", a["url"])
#                 st.divider()

#             # -----------------------------
#             # STEP 4: SMART SUMMARY
#             # -----------------------------
#             if "vs" in user_message.lower() or "live" in user_message.lower():
#                 st.info("Showing raw live updates (no summary for sports)")
#             else:
#                 with st.spinner("Generating summary..."):
#                     summary = summarize_news(articles)
#                     st.write(summary)

#         else:
#             st.warning("No articles found.")




# import streamlit as st
# from news_tool import get_news
# from chatbot import (
#     detect_intent,
#     rewrite_query,
#     summarize_news,
#     summarize_single
# )

# st.set_page_config(page_title="News Chatbot")

# st.title("📰 AI News Chatbot")

# user_message = st.chat_input("Ask news (latest / specific topic / live match)")

# if user_message:

#     st.chat_message("user").write(user_message)

#     # STEP 1: detect intent
#     intent = detect_intent(user_message)

#     # STEP 2: rewrite query
#     clean_query = rewrite_query(user_message)

#     # STEP 3: fetch news
#     result = get_news.invoke(clean_query)
#     articles = result.get("articles", [])

#     with st.chat_message("assistant"):

#         if not articles:
#             st.warning("No news found.")
#             st.stop()

#         # -------------------------
#         # GENERAL NEWS MODE
#         # -------------------------
#         if intent == "general":
#             response = summarize_news(articles)
#             st.write(response)

#         # -------------------------
#         # SPECIFIC NEWS MODE
#         # -------------------------
#         else:
#             top_article = articles[0]

#             st.subheader(top_article["title"])

#             response = summarize_single(top_article)
#             st.write(response)



import streamlit as st
from news_tool import get_news
from chatbot import summarize_news

st.set_page_config(page_title="AI News Chatbot", layout="centered")

st.title("📰 AI News Chatbot")

# -----------------------------
# SESSION STATE
# -----------------------------
if "articles" not in st.session_state:
    st.session_state.articles = []

if "news_loaded" not in st.session_state:
    st.session_state.news_loaded = False


# -----------------------------
# CHAT INPUT
# -----------------------------
user_message = st.chat_input("Ask: today's news, sports news, AI news, etc.")

if user_message:

    st.chat_message("user").write(user_message)

    lower = user_message.lower()

    # -----------------------------
    # STEP 1: FETCH NEWS
    # -----------------------------
    if any(word in lower for word in ["news", "today", "latest", "sports", "tech", "world"]):

        with st.chat_message("assistant"):
            with st.spinner("Fetching latest news..."):

                result = get_news.invoke(user_message)

                if isinstance(result, dict):
                    st.session_state.articles = result.get("articles", [])
                    st.session_state.news_loaded = True
                else:
                    st.session_state.articles = []
                    st.session_state.news_loaded = False

            if st.session_state.articles:

                st.success(f"Fetched {len(st.session_state.articles)} articles")

                # Show articles
                for i, a in enumerate(st.session_state.articles, 1):
                    st.markdown(f"### 📰 {i}. {a['title']}")
                    st.write(a["content"])
                    st.link_button("Read full article", a["url"])
                    st.divider()

            else:
                st.warning("No articles found for this query.")

    # -----------------------------
    # STEP 2: SUMMARIZE NEWS
    # -----------------------------
    else:

        if st.session_state.news_loaded and st.session_state.articles:

            with st.chat_message("assistant"):
                with st.spinner("Generating summary using Groq..."):

                    summary = summarize_news(st.session_state.articles)

                    st.write(summary)

        else:

            with st.chat_message("assistant"):
                st.warning("Please ask for news first (e.g., 'today news').")