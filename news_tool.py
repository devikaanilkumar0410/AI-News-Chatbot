# import os
# import requests
# from pathlib import Path

# from dotenv import load_dotenv
# from langchain.tools import tool
# from langchain_community.document_loaders import WebBaseLoader


# # Load .env
# load_dotenv()

# API_KEY = os.getenv(
#     "GNEWS_API_KEY"
# )

# # Create data folder
# Path(
#     "data"
# ).mkdir(
#     exist_ok=True
# )


# @tool
# def get_news(query: str):
#     """
#     Fetch news using GNews API,
#     scrape article content using LangChain,
#     and save into data/news.txt
#     """

#     url = (
#         f"https://gnews.io/api/v4/search"
#         f"?q={query}"
#         f"&lang=en"
#         f"&max=5"
#         f"&apikey={API_KEY}"
#     )

#     try:

#         response = requests.get(
#             url,
#             timeout=10
#         )

#         response.raise_for_status()

#     except Exception as e:

#         return (
#             f"API Error: {e}"
#         )

#     news = response.json()

#     if "articles" not in news:

#         return (
#             "No articles found"
#         )

#     all_text = ""

#     for article in news.get(
#         "articles",
#         []
#     ):

#         try:

#             title = article.get(
#                 "title",
#                 "No Title"
#             )

#             article_url = article.get(
#                 "url"
#             )

#             print(
#                 f"Scraping: {title}"
#             )

#             loader = WebBaseLoader(
#                 article_url
#             )

#             docs = loader.load()

#             all_text += (
#                 "\n\n"
#                 + "=" * 60
#                 + "\n"
#             )

#             all_text += (
#                 f"TITLE: {title}\n"
#             )

#             all_text += (
#                 f"URL: {article_url}\n"
#             )

#             all_text += (
#                 "=" * 60
#                 + "\n"
#             )

#             for doc in docs:

#                 all_text += (
#                     doc.page_content
#                 )

#         except Exception as e:

#             print(
#                 f"Skipping article: {e}"
#             )

#     file_path = (
#         "data/news.txt"
#     )

#     with open(
#         file_path,
#         "w",
#         encoding="utf-8"
#     ) as file:

#         file.write(
#             all_text
#         )

#     return (
#         f"News stored in {file_path}"
#     )


# # Run manually

# if __name__ == "__main__":

#     query = input(
#         "Enter topic: "
#     )

#     result = get_news.invoke(
#         query
#     )

#     print(
#         result
#     )



# import os
# import requests
# from dotenv import load_dotenv
# from langchain.tools import tool
# from langchain_community.document_loaders import WebBaseLoader

# # Load environment variables
# load_dotenv()

# API_KEY = os.getenv("GNEWS_API_KEY")

# # Fix scraping warning
# os.environ["USER_AGENT"] = "news-chatbot/1.0"


# @tool
# def get_news(query: str):
#     """
#     Fetch latest news using GNews API,
#     scrape full article content from URLs,
#     and return structured article data
#     (title, url, content).
#     """

#     url = (
#         f"https://gnews.io/api/v4/search"
#         f"?q={query}"
#         f"&lang=en"
#         f"&max=5"
#         f"&apikey={API_KEY}"
#     )

#     try:
#         response = requests.get(url, timeout=10)
#         response.raise_for_status()
#     except Exception as e:
#         return {"error": str(e), "articles": []}

#     data = response.json()

#     if "articles" not in data:
#         return {"articles": []}

#     articles_data = []

#     for article in data.get("articles", []):
#         try:
#             title = article.get("title", "No Title")
#             url = article.get("url")

#             print(f"Scraping: {title}")

#             # Scrape full article content
#             loader = WebBaseLoader(url)
#             docs = loader.load()

#             content = "\n".join(doc.page_content for doc in docs)

#             articles_data.append({
#                 "title": title,
#                 "url": url,
#                 "content": content
#             })

#         except Exception as e:
#             print(f"Skipping article: {e}")

#     return {
#         "articles": articles_data
#     }


# # Optional manual test
# if __name__ == "__main__":
#     query = input("Enter topic: ")
#     result = get_news.invoke(query)
#     print(result)



# import os
# import requests
# from dotenv import load_dotenv
# from langchain.tools import tool

# load_dotenv()

# API_KEY = os.getenv("GNEWS_API_KEY")


# @tool
# def get_news(query: str):
#     """
#     Fetch latest news from GNews API and return structured article data.
#     No web scraping (avoids Access Denied issues).
#     """

#     url = (
#         f"https://gnews.io/api/v4/search"
#         f"?q={query}"
#         f"&lang=en"
#         f"&max=5"
#         f"&apikey={API_KEY}"
#     )

#     try:
#         response = requests.get(url, timeout=10)
#         response.raise_for_status()
#         news = response.json()

#     except Exception as e:
#         return {"articles": [], "error": str(e)}

#     if "articles" not in news:
#         return {"articles": []}

#     articles = []

#     for article in news.get("articles", []):
#         title = article.get("title", "No Title")
#         url = article.get("url", "")
#         description = article.get("description", "")

        
#         content = description if description else title

#         articles.append({
#             "title": title,
#             "url": url,
#             "content": content
#         })

#     return {"articles": articles}




# import os
# import requests
# from dotenv import load_dotenv
# from langchain.tools import tool
# from langchain_google_genai import ChatGoogleGenerativeAI

# # Load environment variables
# load_dotenv()

# API_KEY = os.getenv("GNEWS_API_KEY")
# GEMINI_KEY = os.getenv("GEMINI_API_KEY")

# # Initialize Gemini (for query rewriting)
# llm = ChatGoogleGenerativeAI(
#     model="gemini-2.5-flash",
#     google_api_key=GEMINI_KEY
# )


# # 🧠 STEP 1: Convert user query → clean search keyword
# def rewrite_query(query: str) -> str:
#     prompt = f"""
# You are a news search assistant.

# Convert the user input into a SHORT GNews search keyword.

# Rules:
# - Return ONLY keywords
# - No sentences
# - No explanations
# - Examples:
#   "today's news" → world news
#   "about AI in healthcare" → AI healthcare
#   "sports news today" → sports

# User input: {query}
# """

#     response = llm.invoke(prompt)
#     return response.content.strip()


# # 📰 STEP 2: Fetch news from GNews
# @tool
# def get_news(query: str):
#     """
#     Fetch latest news from GNews API and return structured articles.
#     Accepts natural language queries and converts them into search keywords.
#     """

#     # Convert messy query → clean keyword
#     query = rewrite_query(query)

#     url = (
#         f"https://gnews.io/api/v4/search"
#         f"?q={query}"
#         f"&lang=en"
#         f"&max=5"
#         f"&apikey={API_KEY}"
#     )

#     try:
#         response = requests.get(url, timeout=10)
#         response.raise_for_status()
#         news = response.json()

#     except Exception as e:
#         return {"articles": [], "error": str(e)}

#     if "articles" not in news:
#         return {"articles": []}

#     articles = []

#     for article in news.get("articles", []):
#         title = article.get("title", "No Title")
#         url = article.get("url", "")
#         description = article.get("description", "")

#         content = description if description else title

#         articles.append({
#             "title": title,
#             "url": url,
#             "content": content
#         })

#     return {"articles": articles}





 