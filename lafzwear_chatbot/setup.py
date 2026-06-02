"""
setup.py — Run this ONCE to set up the LafzWear Chatbot project.
Usage: python setup.py
"""

import os
import sys
import subprocess
import shutil

BASE = os.path.dirname(os.path.abspath(__file__))


def run(cmd, **kwargs):
    result = subprocess.run(cmd, shell=True, cwd=BASE, **kwargs)
    if result.returncode != 0:
        print(f"  ❌ Command failed: {cmd}")
        sys.exit(1)


def main():
    print("\n🚀 Setting up LafzWear Chatbot...\n")

    # 1. Check Python version
    if sys.version_info < (3, 9):
        print("❌ Python 3.9+ required.")
        sys.exit(1)
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor}")

    # 2. Create virtual environment
    if not os.path.exists(os.path.join(BASE, 'venv')):
        print("📦 Creating virtual environment...")
        run(f"{sys.executable} -m venv venv")
        print("✅ Virtual environment created")
    else:
        print("✅ Virtual environment already exists")

    # 3. Determine pip/python paths
    if sys.platform == 'win32':
        pip    = os.path.join(BASE, 'venv', 'Scripts', 'pip')
        python = os.path.join(BASE, 'venv', 'Scripts', 'python')
    else:
        pip    = os.path.join(BASE, 'venv', 'bin', 'pip')
        python = os.path.join(BASE, 'venv', 'bin', 'python')

    # 4. Install requirements
    print("\n📦 Installing dependencies...")
    run(f'"{pip}" install --upgrade pip -q')
    run(f'"{pip}" install -r requirements.txt -q')
    print("✅ Dependencies installed")

    # 5. Copy .env if not present
    env_file    = os.path.join(BASE, '.env')
    env_example = os.path.join(BASE, '.env.example')
    if not os.path.exists(env_file):
        shutil.copy(env_example, env_file)
        print("\n⚠️  .env file created from .env.example")
        print("   👉  IMPORTANT: Open .env and add your GROQ_API_KEY before running!")
    else:
        print("✅ .env already exists")

    # 6. Ensure directories
    for d in ['logs', 'dataset', 'staticfiles']:
        os.makedirs(os.path.join(BASE, d), exist_ok=True)
    print("✅ Directories ready")

    # 7. Django migrations
    print("\n⚙️  Running Django setup...")
    run(f'"{python}" manage.py migrate --run-syncdb -v 0')
    print("✅ Database ready")

    # 8. Collect static files
    run(f'"{python}" manage.py collectstatic --noinput -v 0')
    print("✅ Static files collected")

    print("\n" + "═" * 50)
    print("🎉  Setup complete!")
    print("═" * 50)
    print("\n📝  Next steps:")
    print("   1. Add your GROQ_API_KEY to .env")

    if sys.platform == 'win32':
        activate = r"venv\Scripts\activate"
        run_cmd  = r"venv\Scripts\python manage.py runserver"
    else:
        activate = "source venv/bin/activate"
        run_cmd  = "venv/bin/python manage.py runserver"

    print(f"   2. {activate}")
    print(f"   3. python manage.py runserver")
    print("\n   Then open: http://127.0.0.1:8000/\n")


if __name__ == '__main__':
    main()
