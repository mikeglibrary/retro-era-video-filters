# build_exe.py - Robust PyInstaller build script for Windows
import PyInstaller.__main__
import os
import sys
import shutil

def build_executable():
    """Build the standalone executable with correct paths on Windows"""

    # Get absolute project directory
    source_dir = os.path.dirname(os.path.abspath(__file__))

    # Resolve and normalize retro_filters.py path
    retro_filters_path = os.path.join(source_dir, "retro_filters.py")
    if not os.path.exists(retro_filters_path):
        print(f"ERROR: retro_filters.py not found at {retro_filters_path}")
        return False

    # Convert Windows backslashes to forward slashes for PyInstaller
    retro_filters_path = retro_filters_path.replace("\\", "/")

    # Base PyInstaller arguments
    args = [
        os.path.join(source_dir, 'app_desktop.py').replace("\\", "/"),
        '--name=RetroEraVideoFilters',
        '--onefile',
        '--windowed',
        f'--add-data={retro_filters_path};.',
        '--hidden-import=flask',
        '--hidden-import=flask_cors',
        '--hidden-import=tkinter',
        '--hidden-import=requests',
        '--collect-all=flask',
        '--distpath=./dist',
        '--workpath=./build',
        '--specpath=./build',
        '--clean',
    ]

    # Add icon if it exists
    icon_path = os.path.join(source_dir, 'icon.ico')
    if os.path.exists(icon_path):
        args.extend(['--icon', icon_path.replace("\\", "/")])

    # Detect FFmpeg on PATH
    ffmpeg_path = shutil.which("ffmpeg")
    if ffmpeg_path:
        args.extend([f'--add-binary={ffmpeg_path.replace("\\", "/")};.'])
        print(f"Including bundled FFmpeg from: {ffmpeg_path}")
    else:
        print("FFmpeg not found - users will need to install it separately")

    print("Building executable...")
    print("Arguments:", ' '.join(args))

    try:
        PyInstaller.__main__.run(args)
        print("Build completed successfully!")
    except Exception as e:
        print(f"Build failed: {e}")
        return False

    return True


if __name__ == '__main__':
    success = build_executable()

    if success:
        print("\nSUCCESS. Your executable is ready.")
    else:
        print("\nBuild failed. Check the error messages above.")
        sys.exit(1)
