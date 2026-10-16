def retry_delays(max_retries: int) -> list[int]:
    if max_retries < 0:
        raise ValueError
    return [2**attempt for attempt in range(max_retries)]
