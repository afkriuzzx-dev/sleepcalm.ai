# Deploy Sleep Calm Premium AI Live

## Fastest path: Railway

1. Put this project in a GitHub repo, or use the Railway CLI from this folder.
2. In Railway, create a new project and deploy from GitHub **or** run `railway init` then `railway up`.
3. In the service Variables tab, paste these variables:

```env
APP_ENV=production
APP_BASE_URL=https://YOUR_DOMAIN
JWT_SECRET=replace-with-a-long-random-secret
JWT_EXPIRE_MINUTES=1440
DATABASE_URL=sqlite:///./sleepcalm_premium.db
OPENAI_API_KEY=
OPENAI_MODEL=gpt-4.1-mini
STRIPE_SECRET_KEY=
STRIPE_PRICE_ID=
```

4. After deploy, open **Settings -> Networking -> Generate Domain**.
5. Set `APP_BASE_URL` to the generated public URL and redeploy.

## Important production note

SQLite is fine for demos, but cloud filesystems are often ephemeral. For a real launch, move to Postgres and update `DATABASE_URL`.

## Render alternative

1. Push the code to GitHub.
2. In Render, create a new Web Service from the repo.
3. Runtime: Docker.
4. Add the same environment variables.
5. Use a persistent disk or Postgres if you want data to survive restarts.
