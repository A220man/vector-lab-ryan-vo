from typing import Dict, Any, Optional
import os


async def chat_completion(
    message: str,
    context: str = "",
    model: Optional[str] = None,
) -> tuple[str, Dict[str, Any]]:
    """
    Chat completion with usage tracking.
    In production, this would call an LLM API.
    For now, returns a mock response with simulated usage.
    """
    # Check if we have an API key configured
    api_key = os.getenv("LLM_API_KEY")

    if not api_key:
        # Demo mode - return mock response
        response = (
            f"Based on the document context, here's my response to: '{message}'\n\n"
            f"Context summary: {context[:200]}..." if context else "No document context provided."
        )

        usage = {
            "model": model or "demo-model",
            "input_tokens": len((message + context).split()) * 1.3,
            "output_tokens": len(response.split()) * 1.3,
            "cache_read_tokens": 0,
            "cache_write_tokens": 0,
            "reasoning_tokens": 0,
            "complete": 1,  # 1=complete, 0=partial, -1=unknown
        }
        # Round to integers
        usage = {k: int(v) if isinstance(v, float) else v for k, v in usage.items()}
        return response, usage

    # Real LLM call with httpx
    api_base = os.getenv("LLM_API_BASE", "http://localhost:8000")
    llm_model = model or os.getenv("LLM_MODEL", "default")

    try:
        import httpx

        payload = {
            "model": llm_model,
            "messages": [{"role": "user", "content": message}],
            "stream": False,
        }

        timeout = float(os.getenv("LLM_TIMEOUT", "30.0"))
        async with httpx.AsyncClient(timeout=timeout) as client:
            resp = await client.post(
                f"{api_base}/v1/chat/completions",
                json=payload,
            )
            resp.raise_for_status()
            data = resp.json()

        choice = data["choices"][0]
        response = choice["message"]["content"]

        usage = {
            "model": llm_model,
            "input_tokens": data.get("usage", {}).get("prompt_tokens", 0),
            "output_tokens": data.get("usage", {}).get("completion_tokens", 0),
            "cache_read_tokens": 0,
            "cache_write_tokens": 0,
            "reasoning_tokens": 0,
            "complete": 1,
        }
        # Round to integers
        usage = {k: int(v) if isinstance(v, float) else v for k, v in usage.items()}
        return response, usage
    except Exception as e:
        # Fallback to mock on failure
        response = (
            f"Based on the document context, here's my response to: '{message}'\n\n"
            f"Context summary: {context[:200]}..." if context else "No document context provided."
        )

        usage = {
            "model": model or 'demo-model',
            "input_tokens": len((message + context).split()) * 1.3,
            "output_tokens": len(response.split()) * 1.3,
            "cache_read_tokens": 0,
            "cache_write_tokens": 0,
            "reasoning_tokens": 0,
            "complete": -1,  # unknown
        }
        # Round to integers
        usage = {k: int(v) if isinstance(v, float) else v for k, v in usage.items()}
        return response, usage
