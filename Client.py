import requests
import time
import threading

BASE_URL = "http://127.0.0.1:5000/api"


def check_function():
    response = requests.get(f"{BASE_URL}/function")
    print("Function:\n"+response.json())

def check_penaltyFunktions():
    response = requests.get(f"{BASE_URL}/penaltyFunktions")
    print("penaltyFunktions:\n"+response.json())

def new_function(newFunction):
    response = requests.post(f"{BASE_URL}/function", json=newFunction)
    print("New function:\n"+response.json())

def add_penaltyFunktion(newPenaltyFunktion, command = "add"):
    response = requests.post(f"{BASE_URL}/penaltyFunktions", json=[newPenaltyFunktion,command])
    print("New penaltyFunktion:\n"+ response.json())

def solve_Nelder(X0, eps):
    response = requests.get(f"{BASE_URL}/Nelder", params={"X0":','.join(str(x) for x in X0),"eps":eps})
    print(response.json())

if __name__ == "__main__":
    iterCount = 1000
    new_function("x^2+2*y^2+e^(x^2)+y^2-x+2*y")

    t = []
    for i in range(1,iterCount+1):
        t.append(threading.Thread(solve_Nelder([1.0, 1.0], 1/(i*10))))
    tStart = time.perf_counter()
    for i in range(iterCount):
        t[i].start()
        t[i].join()
    tEnd = time.perf_counter()
    TT1 = tEnd-tStart

    tStart = time.perf_counter()
    for i in range(1,iterCount+1):
        solve_Nelder([1.0, 1.0], 1/(i*10))
    tEnd = time.perf_counter()

    TT2 = tEnd - tStart

    print(TT1)
    print(TT2)