from setuptools import setup, find_packages

setup(
    name="crypto_analysis_ai",
    version="0.1",
    packages=find_packages(),
    install_requires=[
        "pandas",
        "loguru",
        "requests",
        "transformers>=4.24.0",
        "torch>=2.0.0",
        "ta>=0.10.0",
    ],
)