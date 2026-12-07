"""
App Settings
============

Shared runtime objects for the platform.
"""

from dataclasses import dataclass, field
from os import getenv

from agno.models.anthropic import Claude
from agno.models.openai import OpenAIResponses
from anthropic import Anthropic, AsyncAnthropic, DefaultAsyncHttpxClient, DefaultHttpxClient
from httpx2 import AsyncHTTPTransport, HTTPTransport


@dataclass
class RaineClaude(Claude):
    """Recreate the local proxy clients when Agno copies the model for memory runs."""

    proxy_socket: str = field(kw_only=True)

    def get_client(self) -> Anthropic:
        if self.client is None or self.client.is_closed():
            self.client = Anthropic(
                **self._get_client_params(),
                http_client=DefaultHttpxClient(transport=HTTPTransport(uds=self.proxy_socket), trust_env=False),
            )
        return self.client

    def get_async_client(self) -> AsyncAnthropic:
        if self.async_client is None or self.async_client.is_closed():
            self.async_client = AsyncAnthropic(
                **self._get_client_params(),
                http_client=DefaultAsyncHttpxClient(
                    transport=AsyncHTTPTransport(uds=self.proxy_socket), trust_env=False
                ),
            )
        return self.async_client


def default_model() -> OpenAIResponses | Claude:
    """Fresh model instance per agent — avoids shared-state footguns."""
    model_id = getenv("OPENAI_MODEL", "gpt-6.1-sol")
    proxy_socket = getenv("RAINE_PROXY_SOCKET")
    if not proxy_socket:
        return OpenAIResponses(id=model_id)

    # Raine's Messages endpoint handles both streaming and non-streaming Codex tool calls.
    base_url = getenv("OPENAI_BASE_URL", "http://127.0.0.1:18765/v1").rstrip("/").removesuffix("/v1")
    api_key = getenv("OPENAI_API_KEY", "unused")
    return RaineClaude(
        id=model_id,
        api_key=api_key,
        client_params={"base_url": base_url},
        proxy_socket=proxy_socket,
    )


def manager_model() -> OpenAIResponses | Claude:
    """Model for OS Manager and Company Product Manager."""
    return default_model()
