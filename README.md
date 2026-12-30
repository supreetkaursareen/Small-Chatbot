# ADK + A2A Travel Planning Demo

A Python demo that shows how a coordinator can work with two specialist agents to plan a trip. The project was inspired by a [Google Agent Development Kit tutorial](https://www.youtube.com/watch?v=OA6y5JoEjGs).

## How it works

The **travel coordinator** receives a trip request and sends it to two specialists. The **itinerary agent** creates a day-by-day outline, and the **budget agent** estimates costs for accommodation, food, transport, and activities. The coordinator combines their replies into one plan.

```text
Client → Travel coordinator :9100
             ├─ Itinerary agent :9101
             └─ Budget agent    :9102
```

In the manual demo, the services exchange A2A-style JSON-RPC messages over HTTP. Each service exposes an Agent Card at `/.well-known/agent-card.json` and accepts `tasks/send` requests at `/`.

## Run the browser demo in GitHub Codespaces

With `web_demo.py` and `a2a_demo.py` in the same folder, run:

```bash
python3 web_demo.py
```

Open **Ports → 8080** in Codespaces and click the globe icon. Enter a trip request and click **Plan trip**. The page shows the combined plan and each specialist's completion status.

The local demo runs without an API key. The budget uses sample rates.

## Run the terminal demo on Windows

With Python 3.11 or newer, run this from the project folder in PowerShell:

```powershell
.\start-demo.ps1
```

The script starts all three services and sends a sample trip request. While the services are running, you can inspect their Agent Cards in another PowerShell terminal:

```powershell
Invoke-RestMethod http://127.0.0.1:9100/.well-known/agent-card.json
Invoke-RestMethod http://127.0.0.1:9101/.well-known/agent-card.json
Invoke-RestMethod http://127.0.0.1:9102/.well-known/agent-card.json
```

### Start the services manually

Run one command in each of three terminals:

```bash
python a2a_demo.py --role itinerary --port 9101
python a2a_demo.py --role budget --port 9102
python a2a_demo.py --role coordinator --port 9100
```

Then send a request from a fourth terminal:

```bash
python demo_client.py "Plan a 3 day trip to Hyderabad for 2 people with a ₹35,000 budget"
```

## Optional Google ADK mode

In ADK mode, Gemini coordinates the trip plan by calling two custom Python tools. Those tools contact the same itinerary and budget services.

With Google ADK installed and `GOOGLE_API_KEY` set in your terminal, run:

```bash
python web_demo.py --adk --no-search
```

For a Google project with Search grounding access, run `python web_demo.py --adk` to enable destination research with Google Search. Keep your API key out of GitHub.