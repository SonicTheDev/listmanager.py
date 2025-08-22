import re
from setuptools import setup, find_packages

with open('listmanager/__init__.py', 'r') as f:
    version = re.search(r'^__version__\s*=\s*[\'"]([^\'"]*)[\'"]', f.read(), re.MULTILINE).group(1)

setup(
    name='listmanager',
    version=version,
    description='A package for interacting with the botlist.app API.',
    author='SonicTheDev',
    license='MIT',
    url="https://gitlab.com/shadowbotlist/listmanager.py",
    python_requires='>=3.8',
    packages=find_packages(),
    install_requires=[
        'discord.py',
        'discord',
        'aiohttp',
        'requests'
    ],
    classifiers=[
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Programming Language :: Python :: 3.12',
        'Programming Language :: Python :: 3.13',
        'Natural Language :: English',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
    ],
)
