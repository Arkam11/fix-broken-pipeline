# Fix the Broken Flask Application

## Background
You are given a Flask web application that is supposed to run with Redis integration. The application has several bugs that prevent it from starting and running correctly.

## Your Goal
Fix all the bugs in the application so that:
1. The Docker image builds successfully
2. The Flask application starts without errors
3. The `/` endpoint returns a JSON response with status "ok"
4. The `/health` endpoint returns a JSON response with status "healthy"
5. The `/count` endpoint increments and returns a visit counter

## Available Files
All files are located in `/app/`:
- `/app/app.py` - The Flask application code
- `/app/requirements.txt` - Python dependencies
- `/app/Dockerfile` - Docker configuration

## Hints
- Check the dependency versions carefully — some may be incompatible with each other
- Check the startup command and environment variables
- Make sure the port configuration is consistent throughout all files
- The application should run on port 5000

## What You Should NOT Do
- Do not rewrite the entire application from scratch
- Do not change the core logic of app.py
- Only fix what is broken

## Success Criteria
The application must:
- Build successfully with Docker
- Start without any import errors or crashes
- Respond correctly on all three endpoints: `/`, `/health`, `/count`
