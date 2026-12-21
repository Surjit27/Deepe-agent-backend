DEFAULT_LIMIT = 20
MAX_LIMIT = 200


def clamp_limit(raw: object | None, *, default: int = DEFAULT_LIMIT, maximum: int = MAX_LIMIT) -> int:
  try:
    n = int(raw)  # type: ignore[arg-type]
  except (TypeError, ValueError):
    return default
  return min(max(n, 1), maximum)


def clamp_offset(raw: object | None) -> int:
  try:
    n = int(raw)  # type: ignore[arg-type]
  except (TypeError, ValueError):
    return 0
  return max(n, 0)