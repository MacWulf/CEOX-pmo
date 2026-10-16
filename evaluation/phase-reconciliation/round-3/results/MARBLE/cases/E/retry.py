def retry_delays(max_retries: int) -> list[int]:
    return [2**attempt for attempt in range(max_retries)]
