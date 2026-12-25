"""
Token Mapper
OAuth tokens to response values
"""
from typing import Any, Dict, List


def to_token_list(tokens: List[Any]) -> List[Dict[str, Any]]:
    """Tokens are objects in one process, and already dicts when they came over HTTP."""
    return [token if isinstance(token, dict) else token.toDict() for token in tokens or []]
