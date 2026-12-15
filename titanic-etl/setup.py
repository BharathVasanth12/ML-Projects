from setuptools import find_packages, setup
from typing import List
import os

def get_requirements(file_path: str) -> List[str]:
    """Read requirements from file and return as list."""
    requirements = []
    try:
        with open(file_path, 'r') as f:
            requirements = f.read().splitlines()
            # Remove -e . if present (editable install)
            requirements = [req for req in requirements if req and not req.startswith('-e')]
    except Exception as e:
        print(f"Error reading {file_path}: {e}")
    return requirements

# Read long description from README if it exists
long_desc = ''
if os.path.exists('README.md'):
    with open('README.md', 'r', encoding='utf-8') as f:
        long_desc = f.read()

setup(
    name='titanic-etl',
    version='0.0.1',
    description='Titanic ETL pipeline for data preprocessing and feature engineering',
    long_description=long_desc,
    long_description_content_type='text/markdown',
    author='bharathvasanth12',
    author_email='bharath.vasanthkumar@gmail.com',
    maintainer='bharathvasanth12',
    maintainer_email='bharath.vasanthkumar@gmail.com',
    url='https://github.com/bharathvasanth12/titanic-etl',
    packages=find_packages(),
    python_requires='>=3.8',
    install_requires=get_requirements('requirements.txt'),
)