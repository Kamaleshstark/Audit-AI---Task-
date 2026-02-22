# Frontend Installation Fix Guide

## Problem: TailwindCSS Module Not Found

If you're getting `Error: Cannot find module 'tailwindcss'`, follow these steps:

## Step-by-Step Fix

### Step 1: Stop the Dev Server
Press `Ctrl + C` in the terminal where `npm run dev` is running.

### Step 2: Clean Installation

Open PowerShell terminal in VSCode and run:

```powershell
cd d:\task\frontend

# Remove old files
Remove-Item -Recurse -Force node_modules -ErrorAction SilentlyContinue
Remove-Item -Force package-lock.json -ErrorAction SilentlyContinue
Remove-Item -Force .next -ErrorAction SilentlyContinue
```

### Step 3: Install Dependencies

```powershell
npm install
```

**Wait for completion** - This may take 2-3 minutes.

### Step 4: Verify TailwindCSS Installation

```powershell
npm list tailwindcss
```

You should see:
```
auditai-frontend@0.1.0
└── tailwindcss@3.4.1
```

### Step 5: Start Dev Server

```powershell
npm run dev
```

## Alternative: Manual TailwindCSS Installation

If Step 3 doesn't work, install TailwindCSS manually:

```powershell
cd d:\task\frontend
npm install -D tailwindcss@3.4.1 postcss@8.4.35 autoprefixer@10.4.17
```

Then run:
```powershell
npm run dev
```

## Still Having Issues?

1. **Check Node.js version:**
   ```powershell
   node --version
   ```
   Should be 18.x or higher.

2. **Clear npm cache:**
   ```powershell
   npm cache clean --force
   ```

3. **Try with legacy peer deps:**
   ```powershell
   npm install --legacy-peer-deps
   ```

4. **Check if files exist:**
   - `tailwind.config.ts` should exist
   - `postcss.config.mjs` should exist
   - `app/globals.css` should exist

## Success Indicators

When working correctly, you should see:
- ✅ No TailwindCSS errors
- ✅ Server running on `http://localhost:3000`
- ✅ Login page displays with proper styling
