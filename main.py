#%%
import redis
import time

#%%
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


# expire command in redis and 
r.set("otp","9393")
r.expire(name='otp', time=10)
print(f"token expires in 10 sec: {r.get('otp')}")
time.sleep(15)
print("accessing token after 15 sec:",r.get("otp"))


# ttl command check how much time is remaining to expire
#%% first_cell
r.set("otp1","9398")
r.expire(name='otp1', time=10)
print(f"token expires in 10 sec: {r.get('otp1')}")
time.sleep(2)
print(f"time remaining to expire:{r.ttl('otp1')}")
time.sleep(2)
print(f"time remaining to expire:{r.ttl('otp1')}")
time.sleep(2)
print(f"time remaining to expire:{r.ttl('otp1')}")
time.sleep(2)
print(f"time remaining to expire:{r.ttl('otp1')}")
time.sleep(2)
print(f"time remaining to expire:{r.ttl('otp1')}")
time.sleep(2)
print("accessing token after 10 sec:",r.get("otp1"))



# redis support multiple database
# %%
print("by default redis use default database i.e 0")
# for changing the database 
r.select(1) # use database 1
r.select(2) # use database 2
print("writing content to data base 2")
r.set("course","datascience")
print(f"course is :{r.get('course')}")
print("now moving to database 3")
r.select(3)
print(f"course is:{r.get('course')}")
print("now we get none because it is empty")




# MOVE command is used to move keys from one database to another
# %%
print(f"moveing key `course` from database 2 to database 3")
r.select(2)
if r.move("course", 3):
        print("course moved successfully to database 3")
        
        print("once we move key we find none i.e move means transfer not copy")
        print(f"course is:{r.get("course")}")
else:
        print("course was not moved (key missing or already exists in database 3)")
r.select(3)
print(f"course is:{r.get('course')}")

# %%

