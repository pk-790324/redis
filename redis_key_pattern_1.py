
#%%
import time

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




# PEXPIRE: set expire in millisecond
# %%
rr.set("laptop","hp")
print(f"key expire in 5000 millisecond:{rr.get("laptop")}")
rr.pexpire("laptop",5000)

print(f"time remaining to expire:{rr.pttl("laptop")}")
time.sleep(1)
print(f"time remaining to expire:{rr.pttl("laptop")}")
time.sleep(1)
print(f"time remaining to expire:{rr.pttl("laptop")}")
time.sleep(1)
print(f"time remaining to expire:{rr.pttl("laptop")}")
time.sleep(1)
print(f"fetching key when time exists:{rr.get("laptop")}")
print(f"time remaining to expire:{rr.pttl("laptop")}")
time.sleep(1)
print(f"fetching key after time collapse:{rr.get("laptop")}")

print("Important: Redis may return -1 if a key exists without expiration and -2 if the key doesn't exist.")




# PEXPIRE: specifies how long a key should live from now.
# PEXPIREAT: specifies the exact time when a key should expire.
# %%
rr.set("offer","blackfriday")
rr.pexpireat("offer",1798761600000) # expire at:January 1, 2027, at 00:00:00


# OBJECT command:
# 1.OBJECT REFCOUNT helps inspect the reference count of an object
# %%
rr.set("cow","animal")
rr.set("buffalo","animal")
ref_count=rr.object("refcount","cow")
print(ref_count)



# 2. OBJECT ENCODING:This command tells us how Redis internally represents a value.
# %%
rr.set("number",22)
obj_enc=rr.object("encoding","number")
print("object encoding for 22:",obj_enc)
rr.set("number_fl",22.33)
obj_enc_fl=rr.object("encoding","number_fl")
print("object encoding for 22.5:",obj_enc_fl)
rr.set("engineering","computer")
obj_enc_eng=rr.object("encoding","engineering")
print("object encoding for engineering:",obj_enc_eng)
rr.set("larger","python is programming language which is also interpreter language")
obj_lar_st=rr.object("encoding","larger")
print("object encoding for larger string:",obj_lar_st)


# 3.OBJECT IDLETIME:How can you find out how long the key has remained unused?
# %%
idle_time=rr.object("idletime","education")
print("education key remained unused for:",idle_time,"sec")
# %%
