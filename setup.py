#!/usr/bin/env python3
"""
Setup script for Markdown Editor & Viewer
"""

from setuptools import setup, find_packages
import os

# Read the README file
def read_file(filename):
    with open(filename, encoding='utf-8') as f:
        return f.read()

setup(
    name='markdown-editor-viewer',
    version='1.0.0',
    description='간단하고 우아한 마크다운 편집기 및 뷰어',
    long_description=read_file('README.md') if os.path.exists('README.md') else '',
    long_description_content_type='text/markdown',
    author='Markdown Editor Team',
    author_email='',
    url='',
    license='MIT',

    # Package configuration
    py_modules=['md_editor'],
    packages=find_packages(),

    # Dependencies
    install_requires=[
        'markdown>=3.4.0',
    ],

    # Python version requirement
    python_requires='>=3.6',

    # Entry points for creating executable commands
    entry_points={
        'console_scripts': [
            'md-editor=md_editor:main',
        ],
        'gui_scripts': [
            'md-editor-gui=md_editor:main',
        ],
    },

    # Classifiers
    classifiers=[
        'Development Status :: 4 - Beta',
        'Intended Audience :: Developers',
        'Intended Audience :: End Users/Desktop',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.6',
        'Programming Language :: Python :: 3.7',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Topic :: Text Editors',
        'Topic :: Office/Business',
        'Topic :: Software Development :: Documentation',
    ],

    # Additional metadata
    keywords='markdown editor viewer gui tkinter',
    project_urls={
        'Source': '',
        'Bug Reports': '',
    },
)
