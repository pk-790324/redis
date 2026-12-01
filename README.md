# Redis Learning with Python

This repository contains beginner Redis examples written in Python using `redis-py`. The examples demonstrate basic key operations, expiration, logical databases, key patterns, and Redis object inspection.

## Prerequisites

- Python 3.11 or newer
- A Redis server running at `localhost:6379`
- `redis-py` installed

The Redis server can be started with Docker:

```bash
docker run --name redis-learning -p 6379:6379 -d redis
```

For a local Windows installation, start the Redis service or server and verify it is available:

```bash
redis-cli ping
```

A working server should return `PONG`.

## Installation

Create or activate the existing virtual environment:

```powershell
.venv\Scripts\Activate.ps1
```

Install the Redis Python package:

```powershell
python -m pip install redis
```

Or install the requirements file:

```powershell
python -m pip install -r requirements.txt
```

## Project Files

| File | Purpose |
| --- | --- |
| [main.py](main.py) | Key creation, retrieval, deletion, expiration, TTL, databases, and key movement |
| [redis_key_management_2.py](redis_key_management_2.py) | Basic Redis connection and key storage example |
| [redis_key_pattern_1.py](redis_key_pattern_1.py) | Key-pattern matching, millisecond expiration, and object inspection |
| [pyproject.toml](pyproject.toml) | Python project and package metadata |
| [requirements.txt](requirements.txt) | Python runtime dependency |
| [.python-version](.python-version) | Requested Python version (3.11) |
| [LICENSE](LICENSE) | Apache License 2.0 |

## Redis Connection

All examples create a Redis client and enable string decoding:

```python
import redis

r = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True,
)
```

`decode_responses=True` converts Redis byte responses into Python strings.

## Basic String Commands

### Set and get values

```python
r.set("name", "pappu")
print(r.get("name"))
```

If a key already exists, `SET` overwrites its value:

```python
r.set("name", "ram")
```

`GET` returns `None` when a key does not exist.

### Delete and check keys

```python
r.delete("name")
```

`EXISTS` returns `1` when the key exists and `0` otherwise:

```python
print(r.exists("college"))
```

## Key Expiration

Redis can automatically remove a key after a period of time.

### Seconds

```python
r.set("otp", "9393")
r.expire("otp", 10)
print(r.ttl("otp"))
```

- `EXPIRE` sets the lifetime in seconds.
- `TTL` returns the remaining lifetime in seconds.

### Milliseconds

```python
rr.set("laptop", "hp")
rr.pexpire("laptop", 5000)
print(rr.pttl("laptop"))
```

- `PEXPIRE` sets the lifetime in milliseconds.
- `PTTL` returns the remaining lifetime in milliseconds.
- `-1` means the key exists but has no expiration.
- `-2` means the key does not exist.

### Expire at an exact time

```python
rr.pexpireat("offer", 1798761600000)
```

`PEXPIREAT` accepts an expiration time as a Unix timestamp in milliseconds.

## Logical Redis Databases

Redis supports multiple numbered logical databases. Database `0` is used by default.

```python
r.select(1)
r.select(2)
r.set("course", "datascience")
```

A key stored in one database is not visible in another database unless it is moved:

```python
r.select(2)
r.move("course", 3)

r.select(3)
print(r.get("course"))
```

`MOVE` transfers a key to another database. It does not copy the key.

## Key Pattern Matching

Redis key patterns can be inspected with `KEYS`.

| Pattern | Meaning | Example |
| --- | --- | --- |
| `?` | Exactly one character | `ed?cation` |
| `*` | Zero or more characters | `user*` |
| `[abc]` | One character from the set | `e[abd]ucation` |
| `[^abc]` | A character not in the set | `e[^d]ucation` |
| `[p-z]` | A character in the range | `ed[p-z]cation` |

Examples:

```python
rr.keys("user*")
rr.keys("*e*")
rr.keys("p??e??")
rr.keys("*")
```

`*` is also used to retrieve every key matching the pattern, although `SCAN` is preferred for key discovery in large production databases.

## Redis Object Inspection

The `OBJECT` command provides metadata about how Redis stores a key.

### Reference count

```python
rr.object("refcount", "cow")
```

### Internal encoding

```python
rr.object("encoding", "number")
rr.object("encoding", "engineering")
```

Redis may encode small integers, strings, and larger values differently based on type and content.

### Idle time

```python
rr.object("idletime", "education")
```

This shows how long the key has remained unused, in seconds.

## Running the Examples

Run a script after starting Redis:

```powershell
python main.py
python redis_key_management_2.py
python redis_key_pattern_1.py
```

## What I Learned

- Creating a Redis client in Python with `redis-py`
- Setting, getting, overwriting, deleting, and checking keys
- Understanding `None` for missing keys
- Expiring keys with seconds or milliseconds
- Checking expiration with `TTL` and `PTTL`
- Setting an exact expiration timestamp
- Using Redis logical databases
- Moving keys between databases
- Searching keys with wildcard and character patterns
- Inspecting reference count, encoding, and idle time
- Running Redis examples in a local Python environment

## Important Notes

- Example scripts use fixed keys and values; rerunning them can overwrite existing values.
- `KEYS` is useful for learning and small datasets but may block Redis in production.
- Expiration can cause a key to return `None` after the requested time.
- The examples use Redis database numbers, but applications commonly keep a related dataset in one logical database.
