import redis

r=redis.Redis(
        host='localhost',
        port=6379,
        decode_responses=True
        )

r.set("name","pappu")

print(r.get("name"))

r.set("college","khwopa engineering college")

print(r.get("college"))

# override name key
r.set("name","ram")
print(r.get("name"))

# if key dont exist
print("when key dont exist:",r.get("roll"))

# del command is used to delete key
r.delete("name")
print(r.get("name"))

# to check whether key exits or not
# return 1 if exists otherwise 0

print(f"college key exist: {r.exists('college')}")