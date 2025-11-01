import time
import sys
import threading

def time_function(func):
    def wrapper(*args, **kwargs):
        # Check if this is the outermost call using thread-local storage
        if not hasattr(wrapper, '_active'):
            wrapper._active = threading.local()
        
        if hasattr(wrapper._active, 'running'):
            # If already running, call the original function directly without decoration
            return func(*args, **kwargs)
        
        # Mark as running and apply decoration
        wrapper._active.running = True
        try:
            start_time = time.perf_counter()
            result = func(*args, **kwargs)
            end_time = time.perf_counter()
            print(f"Function {func.__name__} took {end_time - start_time} seconds to execute")
            return result
        finally:
            wrapper._active.running = False
    return wrapper

def logger(func):
    def wrapper(*args, **kwargs):
        # Check if this is the outermost call using thread-local storage
        if not hasattr(wrapper, '_active'):
            wrapper._active = threading.local()
        
        if hasattr(wrapper._active, 'running'):
            # If already running, call the original function directly without decoration
            return func(*args, **kwargs)
        
        # Mark as running and apply decoration
        wrapper._active.running = True
        try:
            print(f"Function {func.__name__} called with args: {args} and kwargs: {kwargs}")
            return func(*args, **kwargs)
        finally:
            wrapper._active.running = False
    return wrapper

@time_function
@logger
def factorial_recursive(n):
    if n == 0:
        return 1
    return n * factorial_recursive(n-1)

@time_function
@logger
def factorial_iterative(n):
    result = 1
    for i in range(1, n+1):
        result *= i
    return result

print(factorial_recursive(10))
print(factorial_iterative(10))