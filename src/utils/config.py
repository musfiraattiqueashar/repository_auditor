import os
import sys
import yaml

def find_project_root():
    """Find project root by looking for config.yaml"""
    current_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Keep going up directories until we find config.yaml
    while current_dir != os.path.dirname(current_dir):  # Stop at filesystem root
        config_path = os.path.join(current_dir, 'config.yaml')
        if os.path.exists(config_path):
            return current_dir
        current_dir = os.path.dirname(current_dir)
    
    raise FileNotFoundError("Could not find config.yaml in any parent directory")

def load_config(config_path=None):
    """Load configuration from YAML file
    
    Args:
        config_path (str, optional): Path to config file. If None, searches for config.yaml in project root.
    
    Returns:
        dict: Configuration dictionary
    """
    if config_path is None:
        project_root = find_project_root()
        config_path = os.path.join(project_root, 'config.yaml')
    
    with open(config_path, 'r') as f:
        return yaml.safe_load(f)

# Add src directory to Python path so imports work
src_dir = os.path.join(os.path.dirname(__file__), '..')
src_dir = os.path.abspath(src_dir)
if src_dir not in sys.path:
    sys.path.insert(0, src_dir)

# Global config instance
config = load_config()