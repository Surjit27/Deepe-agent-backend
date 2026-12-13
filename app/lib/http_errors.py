"""HTTP-oriented errors for internal routes."""


class ProviderConfigError(ValueError):
  """Missing API key or provider configuration for decode."""


def public_message(status: int, detail: str | None) -> str:
  if status >= 500:
    return "Internal server error"
  return detail or "Request failed"