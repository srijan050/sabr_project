from setuptools import setup, find_packages

setup(
    name='sabr_model',
    version='0.1.0',
    author='Srijan Anand',
    author_email='srijan.anand.4674@gmail.com',
    description='A production-quality SABR model implementation.',
    packages=find_packages(),
    install_requires=[
        'numpy',
        'scipy',
        'matplotlib',
        'pandas',
    ],
)