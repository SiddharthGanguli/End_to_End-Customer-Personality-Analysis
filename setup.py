from setuptools import setup , find_packages 

setup(
    name='Personality_Analysis',
    version='1.0.0',
    description="Customer Personality Analysis is a detailed analysis of a company's ideal customers. It helps a business to better understand its customers and makes it easier for them to modify products according to the specific needs, behaviors and concerns of different types of customers.",

    author='Siddhartha Ganguli',
    author_email='siddharthaganguli0093@gmail.com',

    package_dir={'': 'src'},
    packages=find_packages(where='src'),

    include_package_data=True


)