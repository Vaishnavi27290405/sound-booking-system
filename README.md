# Chintamani Sound (LLOYD LEE Series • Dolby Sound Systems)

Official Web Application & Real-Time Booking Engine for **Chintamani Sound**, based in Lhasurne, Koregaon (Satara), Maharashtra. Owned and operated by **Harshal Mane**.

---

## ☁️ How to Deploy Live to Vercel (Step-by-Step)

This project has been pre-configured for **1-click Vercel Deployment** with:
- `vercel.json` (serverless WSGI build & routing)
- `build_files.sh` (automatic dependency installation & static asset collection)
- `requirements.txt` (production packages: Django, WhiteNoise, Pillow, dj-database-url)
- `whitenoise` middleware integrated for high-speed static asset delivery

### Method 1: Deploy via GitHub & Vercel Dashboard (Recommended)

1. **Initialize Git & Push to GitHub**:
   In your project terminal (or VS Code terminal):
   ```bash
   git init
   git add .
   git commit -m "Initial commit of Chintamani Sound"
   ```
   Create a new repository on [GitHub](https://github.com/new) (e.g. `chintamani-sound`) and push your code:
   ```bash
   git remote add origin https://github.com/<your-username>/chintamani-sound.git
   git branch -M main
   git push -u origin main
   ```

2. **Deploy on Vercel**:
   - Go to [vercel.com](https://vercel.com) and log in with your GitHub account.
   - Click **Add New... > Project**.
   - Select your `chintamani-sound` repository and click **Import**.
   - Leave Framework Preset as **Other**.
   - (Optional) In **Environment Variables**, you can add:
     - `SECRET_KEY`: `your-random-production-secret-key`
     - `DJANGO_DEBUG`: `False`
     - `DATABASE_URL`: *(Optional: paste your free Supabase or Neon PostgreSQL URL if you want cloud persistent storage, otherwise it uses the included database)*
   - Click **Deploy**!
   - In less than 2 minutes, your website will be live at:
     `https://chintamani-sound.vercel.app` (or your chosen domain)!

---

### Method 2: Deploy directly via Vercel CLI

1. Open your terminal in this folder and install Vercel CLI (if not already installed):
   ```bash
   npm install -g vercel
   ```
2. Run the deployment command:
   ```bash
   vercel
   ```
3. Follow the prompts:
   - *Set up and deploy?* -> `Y`
   - *Which scope?* -> Select your account
   - *Link to existing project?* -> `N`
   - *What's your project's name?* -> `chintamani-sound`
   - *In which directory is your code located?* -> `./`
4. Deploy to production:
   ```bash
   vercel --prod
   ```

---

## 💻 Local Quick Start (VS Code)

1. Open this folder in **Visual Studio Code**:
   ```bash
   code .
   ```
2. Double-click `run_server.bat` OR run in terminal:
   ```bash
   python manage.py runserver
   ```
3. Open in your browser:
   **[http://127.0.0.1:8000/](http://127.0.0.1:8000/)**

---

## 🔑 Login Credentials

### Admin Dashboard (Control Desk)
- **URL**: [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)
- **Username**: `admin`
- **Password**: `admin123`

### Demo Client Account
- **URL**: [http://127.0.0.1:8000/login/](http://127.0.0.1:8000/login/)
- **Username**: `client`
- **Password**: `client123`

---

## 💳 Real-Time Payment Setup
- **Official PhonePe QR Code**: Loaded from `static/images/payment_qr.jpg`
- **Official UPI ID**: `9175136546-2@ybl` (State Bank of India - Harshal Mane)
- **1-Click Mobile Redirects**: PhonePe (`phonepe://`), Google Pay (`tez://`), Paytm (`paytmmp://`) with actual dynamic amount prefilled.
