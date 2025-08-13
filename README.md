# Retro Video Filter App

## Why I Built This
I wanted a simple way to apply retro video filters to my iPhone videos, but most iPhone apps I found required monthly or yearly subscriptions. So, I decided to build my own, open-source app in Python.

## How It Works
Run the executable on your computer to launch a local web server. Then, open the app in your computer or your phone’s web browser to upload videos and apply retro filters based on decades (1900s to 1990s). No subscriptions, no credit cards, just a lightweight tool for retro video editing. 

# Building Retro Ero Video Filters as Windows Executable

## Prerequisites

1. **Python 3.8+** installed on Windows
2. **FFmpeg** installed and added to PATH
3. **Git** (for cloning/distributing)

## Step-by-Step Build Process

### 1. Setup Development Environment

```bash
# Clone your repository
git clone https://github.com/yourusername/mikeflix-retro-filters.git
cd mikeflix-retro-filters

# Create virtual environment
python -m venv venv
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Prepare Files

Create these files in your project directory:

- `app_desktop.py` - Main desktop application
- `retro_filters.py` - Filter functions module  
- `build_exe.py` - Build script
- `requirements.txt` - Dependencies
- `icon.ico` - App icon (optional)

### 3. Build the Executable

```bash
# Activate virtual environment (if not already)
venv\Scripts\activate

# Run the build script
python build_exe.py
```

### 4. Test the Executable

```bash
# Test the built executable
cd dist
RetroEraVideoFilters.exe
```

## File Structure

```
your-project/
├── app_desktop.py          # Main desktop app
├── retro_filters.py        # Video filter functions
├── build_exe.py           # Build script
├── requirements.txt       # Python dependencies
├── icon.ico              # App icon (optional)
├── build/                # Build artifacts (temp)
├── dist/                 # Final executable output
│   └── RetroEraVideoFilters.exe
└── README.md            # User instructions
```


