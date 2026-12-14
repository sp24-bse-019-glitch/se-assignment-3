import time, queue, threading
from fastapi import FastAPI

app = FastAPI()
q = queue.Queue()

def confirm():
    time.sleep(0.3)           # slow confirmation step

def worker():
    while True:
        q.get()
        confirm()
        q.task_done()

threading.Thread(target=worker, daemon=True).start()

@app.post("/v1/bookings")
def v1():
    confirm()
    return {"status": "confirmed"}

@app.post("/v2/bookings")
def v2():
    q.put(1)
    return {"status": "received"}