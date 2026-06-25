from google import genai
from google.genai.errors import ServerError
import os
import time
from dotenv import load_dotenv
news="Anthropic's Latest Models: Anthropic released Claude Fable 5 and Mythos 5, while the company also filed a dispute alleging that its Chinese rival Alibaba illicitly extracted data from its Claude AI model.Zhipu AI's GLM-5.2: Zhipu AI (ZAI) dropped GLM-5.2, a 753-billion parameter open-weight model with a 1 million token context window targeted specifically for long-horizon coding and agentic tasks.OpenAI & Google Talent War: OpenAI hired the co-lead of Google's Gemini project, escalating the intense competition for top-tier AI researchers.Meta & Oracle Job Changes: Meta halted an internal worker-tracking project intended to gather training data due to security and privacy concerns, while Oracle cut 21,000 employees as it significantly ramps up its overall investments in AI data centers.Tech Stock Corrections: A sudden market sell-off in major tech shares triggered broader questions regarding the long-term sustainability of the massive, hundreds-of-billion-dollar AI spending boom."
load_dotenv()
client=genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
for attempt in range(5):
    try:
        response=client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"""
         You are an AI educator and technology journalist.
         
         Your task is to summarize the following AI news article for undergraduate engineering students.
         
         Instructions:
         - Explain technical concepts in simple language.
         - Keep the summary between 150 and 250 words.
         - Do not add information that is not present in the article.
         - Keep the explanation accurate and neutral.
         - If a technical term is used, briefly explain it.
         - End with 3-5 key takeaways as bullet points.

         Article:
         
         {news}
        """,
        config={
            "temperature":0.3,
            "max_output_tokens":512
        }
        )
        print(response.text)
        break
    except ServerError:
        print(f"Attempt {attempt+1} failed.Retrying ....")
        time.sleep(5)
else:
    print("failed after 5 attempts")
