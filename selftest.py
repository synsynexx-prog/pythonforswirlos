import sys, os, math, json, re, time, random, collections
print("MicroPython", sys.version, sys.platform)
class P:
    def __init__(s, x): s.x = x
    def __repr__(s): return "P(%d)" % s.x
def gen(n):
    for i in range(n): yield i * i
print(list(gen(6)), P(3), math.sqrt(2), json.dumps({"a": [1, 2, {"b": None}]}))
print(re.match(r"(\w+)@(\w+)", "me@host").group(1), 1)
open("/tmp/mp_t.txt", "w").write("hello\nworld\n")
print([l.strip() for l in open("/tmp/mp_t.txt")])
print(sorted(os.listdir("/tmp"))[:3], os.getcwd(), os.stat("/tmp/mp_t.txt")[6])
os.remove("/tmp/mp_t.txt")
try:
    import nosuch
except ImportError as e:
    print("ImportError ok")
print(sum(range(1000000)), time.time() > 1e9)
d = collections.OrderedDict(); d["k"] = 1; print(d)
