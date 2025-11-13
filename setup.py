from setuptools import setup, find_packages
from typing import List

def get_requirements()->List[str]:
    """
    this function will return list of requirements
    """
    requirement_lst:List[str] = []
    try:
        with open('requirements.txt','r') as file:
            #read lines from the file
            lines = file.readlines()
            #process each line
            for line in lines:
                requirement = line.strip()
                #ignore empty lines and -e.
                if requirement and requirement!='-e .':
                    requirement_lst.append(requirement)

    except FileNotFoundError:
        print("requirements.txt file not found.")

    return requirement_lst

setup(
    name='NetworkSecurity',
    version='0.1.0',
    author='Charishma',
    author_email='charishmareddy.puli@gamil.com',
    packages=find_packages(),
    install_requires=get_requirements(),
)


print(get_requirements())