# Jazz Guitarist Quiz App for Join39

A simple Flask app that serves jazz guitarist trivia questions for the Join39 platform.

## What It Does

- Generates random questions about famous jazz guitarists
- Provides multiple-choice answers
- Checks answers and provides feedback with hints

## Local Testing

```bash
pip install -r requirements.txt
python app.py
```

Visit `http://localhost:5000/health` to verify it's running.

Test the quiz endpoint:
```bash
curl -X POST http://localhost:5000/api/jazz-quiz \
  -H "Content-Type: application/json" \
  -d '{"action":"get_question"}'
```

## Deploy to Railway

1. Push this repo to GitHub
2. Go to https://railway.app
3. Click "New Project" → "Deploy from GitHub"
4. Select this repo
5. Railway auto-detects Flask and deploys
6. Your app URL will be shown (e.g., `https://jazz-quiz-app-production.up.railway.app`)

## Join39 Integration

Once deployed, use the manifest in `join39-manifest.json` to submit to Join39.
Replace `https://YOUR_RAILWAY_URL` with your actual Railway deployment URL.
