import os

from setuptools import find_packages, setup

def get_requirements(file_path):
    requirements = []
    with open(file_path) as f:
        requirements = f.read().splitlines()
        requirements = [req for req in requirements if req and not req.startswith("-e")]
    return requirements

setup(
    name="multiagent",
    version="0.1.0",
    packages=find_packages(),
    install_requires= get_requirements("requirements.txt"),
    include_package_data=True,
    description="A multi-agent system for AI applications",
    author="Phanidhar Reddy"
)