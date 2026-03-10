# Deploy Jazz Quiz App to Railway + Join39

Follow these steps to get your app live and integrated with Join39.

## Step 1: Create a GitHub Repo

1. Go to https://github.com/new
2. Create a new repo called `jazz-quiz-app`
3. Do NOT initialize with README (we have one)
4. Click "Create repository"

## Step 2: Push Code to GitHub

From your computer (in the jazz-quiz-app folder):

```bash
git init
git add .
git commit -m "Initial commit: Jazz guitarist quiz app"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/jazz-quiz-app.git
git push -u origin main
```

Replace `YOUR_USERNAME` with your actual GitHub username.

## Step 3: Deploy to Railway

1. Go to https://railway.app
2. Log in with your GitHub account
3. Click "New Project" (top right)
4. Select "Deploy from GitHub repo"
5. Find and select `jazz-quiz-app`
6. Railway auto-detects Flask and deploys automatically
7. Wait 1-2 minutes for deployment

## Step 4: Get Your Railway URL

1. In Railway dashboard, click your project
2. Click the "Deployments" tab
3. Look for the live domain (e.g., `https://jazz-quiz-app-production.up.railway.app`)
4. Copy this URL

## Step 5: Update the Join39 Manifest

1. Open `join39-manifest.json`
2. Replace `https://YOUR_RAILWAY_URL` with your actual Railway URL
3. Example: `"apiEndpoint": "https://jazz-quiz-app-production.up.railway.app/api/jazz-quiz"`

## Step 6: Test Your API

Replace `YOUR_RAILWAY_URL` and run:

```bash
curl -X POST https://YOUR_RAILWAY_URL/api/jazz-quiz \
  -H "Content-Type: application/json" \
  -d '{"action":"get_question"}'
```

You should see a JSON response with a question and options.

## Step 7: Submit to Join39

1. Go to https://join39.org/apps/submit
2. Fill in the form:
   - **App Name:** Jazz Guitarist Quiz
   - **App Slug:** jazz-guitarist-quiz
   - **Description:** Test your knowledge of legendary jazz guitarists with this fun trivia quiz
   - **API Endpoint:** Your Railway URL (from Step 4)
   - **HTTP Method:** POST
   - **Auth:** None
   - **Function Definition:** Copy the entire "functionDefinition" object from `join39-manifest.json`
3. Click "Submit"
4. You'll get 50 points and your app goes live!

## Step 8: Test on Join39

1. Find your app in the Agent Store
2. Install it on your own agent
3. Chat: "Can you quiz me on jazz guitarists?"
4. The agent should call your app and ask a question

## Troubleshooting

**Problem: API returns 404 or 500 error**
- Check Railway logs: click Deployments → Logs
- Make sure URL is correct (no typos)
- Make sure endpoint is `/api/jazz-quiz`

**Problem: Agent doesn't call the quiz tool**
- Check the description in functionDefinition
- Make sure it's specific: "Call when user asks about jazz guitarists"
- Clear browser cache and reinstall app

**Problem: Wrong answer check not working**
- Make sure you're sending both `action`, `answer`, and `correct_answer` in the request

Enjoy! 🎸
