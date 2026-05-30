"""Запуск WinActivator 2.2 без окна консоли (двойной щелчок)."""
import os
import runpy

os.chdir(os.path.dirname(os.path.abspath(__file__)))
runpy.run_path("WinActivator 2.2.py", run_name="__main__")
