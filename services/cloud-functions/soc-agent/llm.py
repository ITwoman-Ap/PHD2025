from langchain_openai import ChatOpenAI
import os

OPENAI_ADAPTER_URL = os.getenv("OPENAI_ADAPTER_URL", "")
FOLDER_ID = os.getenv("FOLDER_ID", "")
LLM_API_TOKEN = os.getenv("LLM_API_TOKEN", "")
BASE_URL = f"{OPENAI_ADAPTER_URL}/v1"
API_KEY = f"{FOLDER_ID}@{LLM_API_TOKEN}"

big_model = ChatOpenAI(
    base_url=BASE_URL,
    api_key=API_KEY,
    model='yandexgpt-32k',
    temperature=0.0,
)

small_model = ChatOpenAI(
    base_url=BASE_URL,
    api_key=API_KEY,
    model='yandexgpt',
    temperature=0.0
)


if __name__ == "__main__":
    print(small_model.invoke("How are you today? What is your version?"))
