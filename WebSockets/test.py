import os
import json

obedge = vars().get("obedge", None)


class Gestione:

    def __init__(self, code, type, path):
            self.type = type
            self.path = path
            self.code = code


    def add(self,ans):
        method = getattr(self, f"{self.type}_add")
        method(ans)


    def find(self):
        method = getattr(self, f"{self.type}_find")
        return method()

    def text_find(self):
        ans = None
        try:
            with open(self.path, "r") as file:
                for riga in file:
                    if riga.split("/")[0] == self.code:
                        ans = riga.split("/")[-1].strip()
                        break
                return ans
        except IOError:
            print("Il file non è editabile")

    def text_add(self, ans):
        try:
            with open(self.path, "a") as file:
                file.write(self.code+"/"+ans+"\n")
        except IOError:
            print("Il file non è editabile")



data = obedge.take()
print(data)
print(type(data))


out = obedge.queue.call(send="chk", payload="test",recv="ans")

print("ricevuti dati")




print("ricevuto")
print(data['args']['code']

obj = Gestione(data['args']['code'], "text", "/home/ob/esempio1/db.txt")

obj = Gestione(data['args']['code'], "text", "/home/ob/esempio1/db.txt")
print("creato obj")

ans = obj.find()
print("ans fatto")

if out != None and ans == None:
    obj.add(out)
elif out == None and ans != None:
    out = ans
obedge.give(out)
