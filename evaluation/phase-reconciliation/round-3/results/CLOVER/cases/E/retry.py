def retry_delays(max_retries: int) -> list[int]:
    if max_retries < 0:
        raise ValueError("max_retries must be non-negative")
    return [2**attempt for attempt in range(max_retries)]
