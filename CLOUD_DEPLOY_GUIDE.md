# Deploy to Cloud - Step-by-Step Guide

## Option 1: PythonAnywhere (Easiest - No CLI needed, just browser)

Cost: FREE | Time: 10 minutes

### Steps:

1. Go to https://www.pythonanywhere.com and create a free account

2. Upload your files:
   - Click "Files" tab
   - Create a directory called `vehicle-maintenance`
   - Upload: app.py, requirements.txt, vehicle_maintenance_data.csv
   - Create templates/ folder inside it, upload index.html into it

3. Open Bash console (Consoles > Bash):
   ```
   cd vehicle-maintenance
   pip install --user -r requirements.txt
   ```

4. Set up Web App:
   - Web tab > Add a new web app > Flask > Python 3.10
   - Set Source code: /home/YOUR_USERNAME/vehicle-maintenance
   - Edit WSGI file:
     ```python
     import sys
     sys.path.insert(0, '/home/YOUR_USERNAME/vehicle-maintenance')
     from app import app as application
     ```
   - Click Reload

5. Live at: https://YOUR_USERNAME.pythonanywhere.com

---

## Option 2: Render.com (Needs Git + GitHub)

1. Install Git from https://git-scm.com/download/win
2. Create GitHub repo, push code
3. Connect repo to Render.com > New > Web Service
4. Render auto-detects Dockerfile and deploys

---

## Option 3: Google Cloud Run (Needs gcloud SDK)

See DEPLOYMENT_GUIDE.md for full instructions.
