# Assignment 3 – AI-driven Software Engineering (CLO-2)

AI tool used: Claude Sonnet 5.5

## Q3: LibSeat booking (v1 vs v2)
Install: `python -m pip install locust fastapi uvicorn`
Run server: `python -m uvicorn app:app --port 8001`
Run load test: `python -m locust -f locustfile.py -H http://127.0.0.1:8001 --web-host 127.0.0.1`
Open http://127.0.0.1:8089, enter users (100 or 200), ramp up 10, press Start.

## Q4: CampusEats status (polling vs SSE)
Run server: `python -m uvicorn app:app --port 8001`
Run Locust for polling: `python -m locust -f locustfile.py -H http://127.0.0.1:8001 --web-host 127.0.0.1 Poller`
Run Locust for SSE: same command, ending in `Streamer`
Test at 50, 100 and 200 users, ramp up 10.

## Results
See results tables and screenshots in the report.
