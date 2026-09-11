#   Step 1: Python AI Agent

-- Create Virtual Environment
cd ~/Project/github/siri-assistant-ext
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

# Steps 4: How to create Shortcut


# Step 5: Run the agent from daemon (MacOS)
- ensure the plist has no syntax error

- load plist
  # launchctl load ~/Library/LaunchAgents/com.python.siri.llm.plist

- unload plist
  # launchctl unload ~/Library/LaunchAgents/com.python.siri.llm.plist

- ensure the program running fine
  # launchctl list |grep com.python
  -	1	com.python.siri.llm   << This is incorrect - shows there is no parent process

  # launchctl list |grep com.python
  16821	0	com.python.siri.llm  << This is correct

- Check logs
tail -f ~/Library/Logs/siri-local-llm.err
