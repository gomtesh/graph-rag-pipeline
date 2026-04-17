from langchain import OpenAI
from langchain.chains import ConversationalRetrievalChain
from langchain.prompts import PromptTemplate
from .retrieval import load_vector_store
from .graph_retriever import GraphRetriever


def build_rag_chain(openai_api_key: str, vector_store_path: str):
    llm = OpenAI(openai_api_key=openai_api_key, temperature=0)
    vector_store = load_vector_store(vector_store_path)
    graph_retriever = GraphRetriever()

    # use ConversationalRetrievalChain combining vector_store and graph results externally
    prompt = PromptTemplate(
        input_variables=["question", "context"],
        template="Answer using the context when relevant:\n\n{context}\n\nQuestion: {question}",
    )

    chain = ConversationalRetrievalChain.from_llm(llm=llm, retriever=vector_store.as_retriever())
    return chain
