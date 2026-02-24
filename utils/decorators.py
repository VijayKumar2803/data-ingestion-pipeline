import time

def log_execution(logger):
    def decorator(func):
        def wrapper(*args, **kwargs):
            start = time.time()
            logger.info(f"Starting {func.__name__}")
            try:
                result = func(*args, **kwargs)
                return result
            finally:
                end = time.time()
                logger.info(
                    f"Finished {func.__name__} in {round(end-start, 2)}s"
                )
        return wrapper
    return decorator
