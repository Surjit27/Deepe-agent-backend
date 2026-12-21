RETRYABLE_STATUS = {429, 502, 503, 504}


def is_retryable_http_status(status: int) -> bool:
  return status in RETRYABLE_STATUS