import redis

redis_client = redis.Redis(
    host="localhost",
    port=6379,
    db=0,
    decode_responses=True
)


if __name__ == "__main__":
    try:
        redis_client.set("test_key", "Hello Redis")
        value = redis_client.get("test_key")

        print("Redis connection successful!")
        print("Value:", value)

    except Exception as e:
        print("Redis connection failed:", e)