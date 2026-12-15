from setuptools import find_packages, setup
from typing import List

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

setup(
    name='anime-recommendation-system',
    version='0.0.1',
    description='Anime Recommendation System using Machine Learning',
    long_description=open('README.md', 'r', encoding='utf-8').read() if __name__ == '__main__' else '',
    long_description_content_type='text/markdown',
    author='bharathvasanth12',
    author_email='bharath.vasanthkumar@gmail.com',
    maintainer='bharathvasanth12',
    maintainer_email='bharath.vasanthkumar@gmail.com',
    url='https://github.com/bharathvasanth12/anime-recommendation',
    packages=find_packages(),
    python_requires='>=3.8',
    install_requires=get_requirements('requirements.txt'),
)