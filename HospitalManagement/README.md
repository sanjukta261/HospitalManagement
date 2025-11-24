Hospital Management System

A simple Python-based Hospital Management System using file handling and modular code structure.
This project demonstrates how to organize Python programs using packages such as models, services, utils, and external data files.

Project Folder Structure
HospitalMgmt/
│
├── app.py
├── README.md
│
├── data/
│   └── patients.csv
│
├── models/
│   ├── __init__.py
│   └── patient.py
│
├── services/
│   ├── __init__.py
│   ├── loader.py
│   ├── analyzer.py
│   └── reporter.py
│
└── utils/
    ├── __init__.py
    └── grade_utils.py

Explanation of Each File & Folder
1️⃣ app.py

This is the main entry point of the project.
It:

Loads patient data

Generates a report

Counts total patients

Calls functions from the services module

Run this file to execute the project:

python app.py

📁 data/

Contains all external data files used by the system.

patients.csv

A CSV file storing patient information in this format:

id,name,age,disease
1,John Doe,30,Flu
2,Jane Roe,45,Diabetes

📦 models/

Contains Python classes representing data structures.

patient.py

Defines the Patient class with attributes:

id

name

age

disease

This class is used to store each patient’s information as an object.

__init__.py

Marks the folder as a Python package.

⚙️ services/

Contains the main logic of the system.

loader.py

Loads patient data from patients.csv and converts each row into Patient objects.

analyzer.py

Contains analysis functions such as:

counting total patients

reporter.py

Prints a formatted patient report to the console.

__init__.py

Marks the folder as a package.

🔧 utils/

Contains helper functions and reusable utilities.

grade_utils.py

A placeholder utility file for future calculations (not required for basic functionality).

__init__.py

Marks the folder as a package.

🚀 How to Run the Project

Make sure Python is installed.

Open a terminal inside the project folder.

Run:

python app.py


You will see:

A list of patients

A simple report

Total number of patients