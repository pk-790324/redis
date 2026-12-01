# %%
import redis
re=redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)


re.set("vehicles","BMW")


# %%
print(re.get("vehicles"))
# %%
