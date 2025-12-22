from fastapi import Request, HTTPException, status
from collections import defaultdict
from datetime import datetime, timedelta
from typing import Dict
import time

class RateLimiter:
    """Simple in-memory rate limiter for API endpoints."""

    def __init__(self, requests: int = 100, window: int = 60):
        """
        Initialize rate limiter.

        Args:
            requests: Number of requests allowed per window
            window: Time window in seconds
        """
        self.requests = requests
        self.window = window
        self.requests_log: Dict[str, list] = defaultdict(list)

    def check_limit(self, identifier: str) -> bool:
        """
        Check if the identifier has exceeded the rate limit.

        Args:
            identifier: Unique identifier for the client (e.g., IP address)

        Returns:
            True if within limit, False if exceeded
        """
        now = time.time()
        # Remove old requests outside the window
        self.requests_log[identifier] = [
            req_time for req_time in self.requests_log[identifier]
            if now - req_time < self.window
        ]

        # Check if within limit
        if len(self.requests_log[identifier]) < self.requests:
            self.requests_log[identifier].append(now)
            return True

        return False

# Global rate limiter instance
rate_limiter = RateLimiter(requests=100, window=60)  # 100 requests per minute per IP

async def rate_limit_middleware(request: Request, call_next):
    """Rate limiting middleware."""
    # Use client's IP address as identifier
    client_ip = request.client.host if request.client else "unknown"

    if not rate_limiter.check_limit(client_ip):
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail="Rate limit exceeded. Please try again later."
        )

    response = await call_next(request)
    return response