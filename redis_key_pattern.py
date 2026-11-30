
#%%
import redis
rr=redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)

rr.set("education","Bachelor")
rr.set("user1","pappu")
rr.set("user2","ram")
rr.set("user3","shyam")
rr.set("p12e34","raman")
rr.set("p12e35","laxman")
rr.set("p12e36","bharat")



# question marks: represent exaclty single character
#%%
print(rr.keys("ed?cation"))


# asterik(*): matches zero or more characters
# %%
print(rr.keys("user*"))



# square bracket([a,b,c]): matches one character from the given set
# %%
print(rr.keys("e[abd]ucation"))


# negation([^e]): matches any character excpet in set
# %%
print(rr.keys("e[^d]ucation"))


# character range([p-q]): match in range
# %%
print(rr.keys("ed[p-z]cation"))


# *e*: fetch all key containing e
# %%
print(rr.keys("*e*"))


# e??: search for two character
# %%
print(rr.keys("use??"))


# matching a specific key structure
# %%
print(rr.keys("p??e??"))


# fetch all keys
# %%
print(rr.keys("*"))

# %%
