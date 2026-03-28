from setuptools import setup, find_packages

setup(
    name="copernicus_marine_integrity",
    version="0.1.0",
    author="Votre Nom",
    author_email="votre.email@exemple.com",
    description="A utility to validate and recover corrupted Copernicus Marine NetCDF/HDF5 data.",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/votre-user/copernicus-marine-integrity",
    packages=find_packages(),
    py_modules=["copernicus_integrity"],  # Si votre code est dans un seul fichier
    install_requires=[
        "xarray",
        "netCDF4",
        "numpy",
        "copernicusmarine",
    ],
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Topic :: Scientific/Engineering",
    ],
    python_requires='>=3.8',
    entry_points={
        'console_scripts': [
            'cmems-check=copernicus_integrity:main', # Permet de lancer 'cmems-check' dans le terminal
        ],
    },
)
