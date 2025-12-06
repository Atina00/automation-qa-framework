import functools
import time
import logging
from typing import Callable, Any

logger = logging.getLogger(__name__)

class RetryDecorator:
    def __init__(self, max_attempts: int = 3, initial_delay: float = 1,
                 backoff_multiplier: float = 2, max_delay: float = 10):
        self.max_attempts = max_attempts
        self.initial_delay = initial_delay
        self.backoff_multiplier = backoff_multiplier
        self.max_delay = max_delay

    def __call__(self, func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            delay = self.initial_delay
            last_exception = None

            for attempt in range(1, self.max_attempts + 1):
                try:
                    logger.info(f"Attempt {attempt}/{self.max_attempts} for {func.__name__}")
                    result = func(*args, **kwargs)
                    logger.info(f"✓ {func.__name__} succeeded on attempt {attempt}")
                    return result
                except Exception as e:
                    last_exception = e
                    logger.warning(
                        f"✗ Attempt {attempt} failed: {str(e)}\n"
                        f"  Function: {func.__name__}\n"
                        f"  Args: {args}, Kwargs: {kwargs}"
                    )

                    if attempt < self.max_attempts:
                        logger.info(f"  Retrying in {delay}s...")
                        time.sleep(delay)
                        delay = min(delay * self.backoff_multiplier, self.max_delay)
                    else:
                        logger.error(f"✗ {func.__name__} failed after {self.max_attempts} attempts")

            raise last_exception
        return wrapper