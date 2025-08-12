
# Railway Deployment Guide

## Quick Deploy to Railway

1. **Connect Repository**: Go to Railway.app and connect your GitHub repository
2. **Automatic Detection**: Railway will automatically detect the `Procfile` and `requirements.txt`
3. **Environment Variables** (if needed):
   - `SESSION_SECRET`: Your Flask session secret
   - `FLASK_ENV`: Set to `production`
4. **Deploy**: Railway will automatically build and deploy your app

## File Structure for Railway
- `Procfile`: Tells Railway how to run your app
- `requirements.txt`: Python dependencies
- `runtime.txt`: Python version specification
- `main.py`: Entry point with dynamic port handling

## Domain
Railway will provide a `.railway.app` domain automatically.

## Notes
- Your app will work on both Replit and Railway
- Port is automatically set by Railway via `$PORT` environment variable
- File uploads work with Railway's ephemeral filesystem
