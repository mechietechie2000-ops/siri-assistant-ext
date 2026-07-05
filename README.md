#   Step 1: Python AI Agent

-- Create Virtual Environment
cd ~/Project/github/ai-agent-siri
uv venv

Install dependencies:
uv pip install flask


Create agent.py

Run it:
python agent.py
or 
uv run agent.py 

You should see:

* Running on http://0.0.0.0:8000


#   Step 2: Test manually

From another terminal:

curl -X POST http://localhost:8000/command \
-H "Content-Type: application/json" \
-d '{"query":"What time is it?"}'

#   Step 3: Build the Shortcut

In the Shortcuts app:

Create new Shortcut
Name it


curl -X POST http://192.168.86.22:8000/command \
  -H "Content-Type: application/json" \
  -d '{"query":"hello"}'


curl -X POST http://192.168.86.22:8000/command \
  -H "Content-Type: application/json" \
  -d '{"query":"Explain gravity in one sentence"}'