from .config import LLM_model, LLM_TEMPERATURE
from langchain_core.language_models import BaseChatModel
from langchain.chat_models import init_chat_model


def get_llm(
        model: str | None = LLM_model,
        **kwargs
) -> BaseChatModel:
    if not model:
        raise ValueError("LLM model is not configured")

    kwargs.setdefault("temperature", LLM_TEMPERATURE)

    return init_chat_model(model=model, **kwargs)
