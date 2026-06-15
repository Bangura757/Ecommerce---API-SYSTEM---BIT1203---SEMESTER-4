import os
import sys
import uvicorn

if __name__ == "__main__":
    root_dir = os.path.dirname(os.path.abspath(__file__))
    project_dir = os.path.join(root_dir, "E-commerce_Inventory_Management")
    if not os.path.isdir(project_dir):
        raise RuntimeError(f"Project directory not found: {project_dir}")
    os.chdir(project_dir)
    sys.path.insert(0, project_dir)
    uvicorn.run("inventory_api.main:app", host="127.0.0.1", port=8000, reload=True)
