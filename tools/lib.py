import re,sys
class P:
    def __init__(s,path):
        s.path=path;s.t=open(path,encoding='utf8').read()
    def R(s,old,new,count=1):
        c=s.t.count(old)
        if c!=count: raise Exception(f"expected {count} got {c} for: {old[:90]}")
        s.t=s.t.replace(old,new)
    def save(s): open(s.path,'w',encoding='utf8').write(s.t)
