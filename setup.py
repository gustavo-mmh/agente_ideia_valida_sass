from setuptools import setup, find_packages

setup(
    name="agente_ideia_valida_saas",
    version="0.1.0",
    description="Micro SaaS para automação de edição de imagens e legendas com Flask e IA",
    author="Seu Nome",
    author_email="seuemail@example.com",
    packages=find_packages(exclude=["tests*"]),
    include_package_data=True,
    install_requires=[
        "flask>=2.0.0",
        "langchain>=0.1.0",
        "google-generativeai>=0.3.0",
        "cloudinary>=1.33.0",
        "ffmpeg-python>=0.2.0"
    ],
    entry_points={
        "console_scripts": [
            "agente_ideia_valida_saas=app:create_app",
        ],
    },
    python_requires=">=3.8",
)
