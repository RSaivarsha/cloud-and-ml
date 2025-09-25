from flask import Flask
application = Flask(__name__)
@application.get("/")
def hi():
    return "Hello from Beanstalk"