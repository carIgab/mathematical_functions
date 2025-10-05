from setuptools import setup, find_packages

with open("READNE.md","r") as f:
    page_description = f.read()

with open("requirements.txt") as f:
    requirements = f.read().splitlines()

setup(
    name="mathematical_functions",
    version="0.0.1",
    author="Igor Gabriel",
    author_email="ani.car70igor@gmail.com",
    description="Mathematical functions: mean and median",
    long_description=page_description,
    url="https://github.com/carIgab/mathematical_functions.git",
    packages= find_packages(),
    install_requires = requirements,
    python_requires= 'none'
)