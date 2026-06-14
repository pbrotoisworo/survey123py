from pathlib import Path
import re

from setuptools import find_packages, setup


ROOT = Path(__file__).parent


def read_version() -> str:
    init_path = ROOT / "survey123py" / "__init__.py"
    match = re.search(
        r'^__version__\s*=\s*["\']([^"\']+)["\']',
        init_path.read_text(encoding="utf-8"),
        re.MULTILINE,
    )
    if not match:
        raise RuntimeError("Unable to find package version.")
    return match.group(1)


setup(
    name="survey123py",
    version=read_version(),
    description="YAML-first tooling for generating and publishing Survey123 forms.",
    long_description=(ROOT / "README.md").read_text(encoding="utf-8"),
    long_description_content_type="text/markdown",
    author="Panji Brotoisworo",
    url="https://github.com/pbrotoisworo/survey123py",
    packages=find_packages(),
    py_modules=["main"],
    include_package_data=True,
    package_data={
        "survey123py": [
            "template/*.json",
            "template/*.xlsx",
            "docs/img/*.png",
        ],
    },
    install_requires=[
        "openpyxl",
        "pandas",
        "PyYAML",
        "pyxform",
    ],
    extras_require={
        "publish": [
            "arcgis",
            "arcgis-mapping",
        ],
    },
    entry_points={
        "console_scripts": [
            "survey123py=main:main",
        ],
    },
    python_requires=">=3.12",
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.12",
        "Operating System :: OS Independent",
    ],
)
