TOPSIS Assignment – Command Line Tool, Python Package and Web Application

This project implements the TOPSIS (Technique for Order Preference by Similarity to Ideal Solution) method as part of the course assignment. The main objective of this 
assignment was to understand the mathematical working of TOPSIS and then build practical implementations of the same in different formats such as a command line program,
a Python package and a simple web application.

In the first part of the assignment, TOPSIS was implemented as a command line program. The program takes an input data file along with weights and impacts for each criterion 
and produces an output file containing the TOPSIS score and rank for each alternative. The program performs proper validation such as checking the number of parameters, 
handling file not found errors, verifying numeric values in criteria columns and ensuring that the number of weights and impacts matches the number of criteria.
This part helped in understanding how TOPSIS works at a practical level and how to build a reusable command line utility in Python.

In the second part, the same TOPSIS logic was structured in a reusable manner so that it can be packaged as a Python module. This allows the functionality to be reused 
in different applications without rewriting the logic again. The idea behind this part was to understand how real-world Python packages are created and how a piece of logic 
can be converted into a reusable software component.

In the third part, a simple web application was developed using Flask. A web interface is provided where the user can upload the input file, enter the weights and impacts 
and provide an email address. After submission, the backend processes the data using the same TOPSIS logic implemented in Part-I and sends the result file to the user via 
email. This part demonstrates how a command line based solution can be extended into a web-based service and deployed for real-world usage.

The web application was deployed using a cloud platform by pushing the code to a GitHub repository and connecting it to a deployment service. This made the application 
accessible through a public URL. Email functionality was implemented using Gmail SMTP with app passwords for secure authentication.

Overall, this assignment helped in understanding both the theoretical and practical aspects of TOPSIS, along with giving hands-on experience in building command line tools, 
modular Python code, basic web applications and deploying them on the cloud.

Author:
Name:Harshit Chugh
