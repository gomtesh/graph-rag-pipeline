from langchain import OpenAI
from langchain.prompts import PromptTemplate


ENTITY_PROMPT = PromptTemplate(
    input_variables=["text"],
    template="""
Extract entities from the text. Return a JSON array of objects with 'text' and 'label' keys.

{text}
""",
)


def extract_entities(text: str, openai_api_key: str):
    llm = OpenAI(openai_api_key=openai_api_key, temperature=0)
    prompt = ENTITY_PROMPT.format(text=text)
    return llm.call_as_llm(prompt)
