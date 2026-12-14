import runpy
for step in ("generate_data", "clean_load", "analyze"):
    runpy.run_path(f"src/{step}.py", run_name="__main__")
