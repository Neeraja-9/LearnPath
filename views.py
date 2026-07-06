from django.shortcuts import render
from django.contrib.auth.decorators import login_required


def home(request):
    return render(request, "home.html")


@login_required
def dashboard(request):
    return render(request, "dashboard.html")


@login_required
def python_course(request):
    return render(request, "python.html")


@login_required
def html_course(request):
    return render(request, "html.html")


@login_required
def javascript_course(request):
    return render(request, "javascript.html")


@login_required
def django_course(request):
    return render(request, "django.html")


@login_required
def topic(request, course, topic):

    topics = {

        "python":{

            "variables":{
                "title":"Variables",
                "description":"Variables are used to store data in Python.",
                "example":"name='Neeraja'\nage=21\nprint(name)\nprint(age)",
                "practice":"Create variables for your name, age and college and print them."
            },

            "datatypes":{
                "title":"Data Types",
                "description":"Python supports int, float, str, bool and more.",
                "example":"age=21\nname='Neeraja'\nprice=99.5",
                "practice":"Create one variable of each data type."
            },

            "loops":{
                "title":"Loops",
                "description":"Loops repeat a block of code.",
                "example":"for i in range(5):\n    print(i)",
                "practice":"Print numbers from 1 to 10."
            },

            "functions":{
                "title":"Functions",
                "description":"Functions help reuse code.",
                "example":"def greet():\n    print('Hello')",
                "practice":"Create a function to print your name."
            },
            "oop":{
                "title":"Object Oriented Programming",
                "description":"OOP uses classes and objects.",
                "example":"class Student:\n    pass",
                "practice":"Create a Student class."
            },

            "introduction":{
                "title":"Introduction to Python",
                "description":"Python is a simple and powerful programming language.",
                "example":"print('Hello World')",
                "practice":"Write a program to print Hello World."
            },
            "operators":{
                "title":"Operators",
                "description":"Operators perform calculations and comparisons.",
                "example":"a=10\nb=5\nprint(a+b)\nprint(a>b)",
                "practice":"Use arithmetic and comparison operators."
            },

            "conditions":{
                "title":"Conditional Statements",
                "description":"Conditions help make decisions using if, elif and else.",
                "example":"age=18\nif age>=18:\n    print('Eligible')",
                "practice":"Check whether a number is even or odd."
            },
            "exception":{
                "title":"Exception Handling",
                "description":"Exceptions prevent the program from crashing.",
                "example":"try:\n    print(10/0)\nexcept:\n    print('Error')",
                "practice":"Handle division by zero."
            },

            "filehandling":{
                "title":"File Handling",
                "description":"Read and write data using files.",
                "example":"file=open('demo.txt','w')\nfile.write('Hello')\nfile.close()",
                "practice":"Create a text file and write your name."
            },

            "numpy":{
                "title":"NumPy",
                "description":"NumPy is used for numerical computing.",
                "example":"import numpy as np\narr=np.array([1,2,3])\nprint(arr)",
                "practice":"Create a NumPy array."
            },

            "pandas":{
                "title":"Pandas",
                "description":"Pandas is used for data analysis.",
                "example":"import pandas as pd\ndata={'Name':['A','B']}\ndf=pd.DataFrame(data)\nprint(df)",
                "practice":"Create a simple DataFrame."
            }

        },

        "html":{

            "introduction":{
                "title":"HTML Introduction",
                "description":"HTML is used to create web pages.",
                "example":"<h1>Hello World</h1>",
                "practice":"Create a webpage with one heading."
            },

            "headings":{
                "title":"Headings & Paragraphs",
                "description":"HTML provides six heading tags and paragraph tags.",
                "example":"<h1>Title</h1>\n<p>Hello</p>",
                "practice":"Create a page using h1, h2 and p."
            },

            "lists":{
                "title":"Lists",
                "description":"Lists organize information.",
                "example":"<ul><li>Apple</li></ul>",
                "practice":"Create an unordered list."
            },

            "links":{
                "title":"Links",
                "description":"Links connect web pages.",
                "example":"<a href='https://google.com'>Google</a>",
                "practice":"Create a link to your college website."
            },

            "images":{
                "title":"Images",
                "description":"Images are added using the img tag.",
                "example":"<img src='image.jpg'>",
                "practice":"Display one image."
            },

            "tables":{
                "title":"Tables",
                "description":"Tables display rows and columns.",
                "example":"<table><tr><td>A</td></tr></table>",
                "practice":"Create a student marks table."
            },

            "forms":{
                "title":"Forms",
                "description":"Forms collect user input.",
                "example":"<input type='text'>",
                "practice":"Create a registration form."
            },

            "css":{
                "title":"CSS Basics",
                "description":"CSS styles HTML pages.",
                "example":"h1{color:blue;}",
                "practice":"Change the background color."
            },

            "boxmodel":{
                "title":"Box Model",
                "description":"Every HTML element follows the box model.",
                "example":"div{padding:20px;}",
                "practice":"Add padding and margin."
            },

            "flexbox":{
                "title":"Flexbox",
                "description":"Flexbox helps arrange items.",
                "example":"display:flex;",
                "practice":"Create a horizontal menu."
            },

            "grid":{
                "title":"Grid",
                "description":"CSS Grid creates layouts.",
                "example":"display:grid;",
                "practice":"Create a 2-column layout."
            },

            "responsive":{
                "title":"Responsive Design",
                "description":"Responsive pages work on all devices.",
                "example":"@media(max-width:768px){}",
                "practice":"Make your page mobile-friendly."
            }

        },

        "javascript":{
            
            "introduction":{
                "title":"JavaScript Introduction",
                "description":"JavaScript adds interactivity to web pages.",
                "example":"console.log('Hello World');",
                "practice":"Print Hello World in the browser console."
            },

            "variables":{
                "title":"Variables",
                "description":"Variables store data.",
                "example":"let name='Lucky';",
                "practice":"Create variables for your name and age."
            },

            "operators":{
                "title":"Operators",
                "description":"Operators perform calculations.",
                "example":"let c=10+20;",
                "practice":"Add two numbers."
            },

            "conditions":{
                "title":"Conditions",
                "description":"Use if, else and switch.",
                "example":"if(a>10){alert('Hi');}",
                "practice":"Check whether a number is positive."
            },

            "loops":{
                "title":"Loops",
                "description":"Loops repeat code.",
                "example":"for(let i=1;i<=5;i++){console.log(i);}",
                "practice":"Print numbers from 1 to 10."
            },

            "functions":{
                "title":"Functions",
                "description":"Functions organize reusable code.",
                "example":"function greet(){alert('Hello');}",
                "practice":"Create a function to greet the user."
            },

            "arrays":{
                "title":"Arrays",
                "description":"Arrays store multiple values.",
                "example":"let fruits=['Apple','Mango'];",
                "practice":"Create an array of 5 subjects."
            },

            "objects":{
                "title":"Objects",
                "description":"Objects store key-value pairs.",
                "example":"let student={name:'Lucky',age:21};",
                "practice":"Create a student object."
            },

            "dom":{
                "title":"DOM Manipulation",
                "description":"DOM lets JavaScript modify HTML.",
                "example":"document.getElementById('demo').innerHTML='Hello';",
                "practice":"Change a paragraph using JavaScript."
            },

            "events":{
                "title":"Events",
                "description":"Events respond to user actions.",
                "example":"button.onclick=function(){alert('Clicked');}",
                "practice":"Display an alert when a button is clicked."
            }

        },
        "django":{
            
            "introduction":{
                "title":"Django Introduction",
                "description":"Django is a Python web framework used to build web applications.",
                "example":"django-admin startproject myproject",
                "practice":"Create a new Django project."
            },

            "project":{
                "title":"Project Creation",
                "description":"A Django project contains settings and configuration.",
                "example":"django-admin startproject learnpath",
                "practice":"Create a project named learnpath."
            },

            "app":{
                "title":"App Creation",
                "description":"Apps organize different features of a Django project.",
                "example":"python manage.py startapp roadmap",
                "practice":"Create a new app."
            },

            "urls":{
                "title":"URL Routing",
                "description":"URLs connect web addresses to views.",
                "example":"path('home/', views.home)",
                "practice":"Create a URL for a home page."
            },

            "views":{
                "title":"Views",
                "description":"Views process requests and return responses.",
                "example":"def home(request):\n    return render(request,'home.html')",
                "practice":"Create a view that displays Hello World."
            },

            "templates":{
                "title":"Templates",
                "description":"Templates create dynamic HTML pages.",
                "example":"{{ title }}",
                "practice":"Display dynamic text in a template."
            },

            "staticfiles":{
                "title":"Static Files",
                "description":"Static files include CSS, JavaScript and images.",
                "example":"{% load static %}",
                "practice":"Link a CSS file."
            },

            "models":{
                "title":"Models",
                "description":"Models define database tables.",
                "example":"class Student(models.Model):",
                "practice":"Create a Student model."
            },

            "crud":{
                "title":"CRUD Operations",
                "description":"CRUD means Create, Read, Update and Delete.",
                "example":"Student.objects.create(name='Lucky')",
                "practice":"Create a CRUD page."
            },

            "authentication":{
                "title":"Authentication",
                "description":"Authentication manages user login and logout.",
                "example":"from django.contrib.auth import authenticate",
                "practice":"Implement login functionality."
            },

            "api":{
                "title":"REST API",
                "description":"REST APIs allow applications to exchange data.",
                "example":"from rest_framework import serializers",
                "practice":"Create a simple API endpoint."
            },

            "deployment":{
                "title":"Deployment",
                "description":"Deployment publishes the project online.",
                "example":"python manage.py collectstatic",
                "practice":"Deploy your project to Render or PythonAnywhere."
            }

        }
     
    }

    data = topics.get(course, {}).get(topic)

    if not data:
        return render(request, "notfound.html")

    return render(request, "topic.html", data)