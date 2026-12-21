import structlog


def bind_job_context(**fields: object) -> None:
  structlog.contextvars.bind_contextvars(**fields)


def clear_job_context() -> None:
  structlog.contextvars.clear_contextvars()