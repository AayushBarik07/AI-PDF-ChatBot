from typing import Optional, List
from langchain.chains import RetrievalQA
from langchain_openai import ChatOpenAI
from app.config import settings
from app.utils.logger import get_logger
from app.utils.constants import DEFAULT_LLM_TEMPERATURE, DEFAULT_LLM_MAX_TOKENS

logger = get_logger(__name__)


def create_qa_chain(retriever, llm=None):
    """Create a QA chain with RAG."""
    if llm is None:
        llm = ChatOpenAI(
            model="gpt-4",
            temperature=DEFAULT_LLM_TEMPERATURE,
            max_tokens=DEFAULT_LLM_MAX_TOKENS,
            api_key=settings.ANTHROPIC_API_KEY,
        )

    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=retriever,
        return_source_documents=True,
        verbose=settings.DEBUG,
    )

    logger.info("QA chain created successfully")
    return qa_chain


async def generate_response(
    qa_chain,
    query: str,
    conversation_history: Optional[List[dict]] = None
) -> dict:
    """Generate response using RAG chain."""
    try:
        formatted_query = query
        if conversation_history:
            context = "\n".join(
                [f"{msg['role']}: {msg['content']}" for msg in conversation_history[-5:]]
            )
            formatted_query = f"Context:\n{context}\n\nNew question: {query}"

        result = qa_chain({"query": formatted_query})
        return {
            "answer": result.get("result", ""),
            "sources": result.get("source_documents", [])
        }
    except Exception as e:
        logger.error(f"Error generating response: {str(e)}")
        raise
