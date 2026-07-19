from fastapi import Request
from fastapi.responses import JSONResponse
import time


LIMIT = 100


async def rate_limit_middleware(
    request: Request,
    call_next
):

    user_id = request.state.user.id


    # Get count from Redis/database/cache
    count = get_request_count(user_id)

    remaining = LIMIT - count

    reset_time = int(time.time()) + 60


    # Limit exceeded
    if count >= LIMIT:

        response = JSONResponse(
            status_code=429,
            content={
                "success": False,
                "data": {},
                "message": "Too many requests",
                "errors": [
                    "Rate limit exceeded"
                ]
            }
        )


        response.headers["X-RateLimit-Limit"] = str(LIMIT)

        response.headers["X-RateLimit-Remaining"] = "0"

        response.headers["X-RateLimit-Reset"] = str(reset_time)


        return response



    # Continue API execution
    response = await call_next(request)


    # Add headers to normal responses also
    response.headers["X-RateLimit-Limit"] = str(LIMIT)

    response.headers["X-RateLimit-Remaining"] = str(
        remaining
    )

    response.headers["X-RateLimit-Reset"] = str(
        reset_time
    )


    return response