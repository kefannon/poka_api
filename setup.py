import setuptools

try:
    with open("README.md", "r") as fh:
        long_description = fh.read()
except:
    long_description = "Poka Api"
setuptools.setup(
    name="poka-api",
    version="0.0.5",
    author="Ryan Miller",
    author_email="",
    description="A python wrapper for the Poka API",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/prairiesnpr/poka_api",
    packages=setuptools.find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.7",
    install_requires=["asyncio", "aiohttp", "pyyaml"],
)

