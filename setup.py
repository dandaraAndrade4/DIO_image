from setuptools import setup, find_packages

setup(
    name='image_processing_package',
    version='0.1.0',
    packages=find_packages(),
    install_requires=[
        'numpy',
        'scikit-image',
        'matplotlib'
    ],
    description='Pacote para processamento de imagens',
    author='Seu Nome',
    author_email='seuemail@example.com',
    url='https://github.com/seuusuario/image-processing-package'
)