# COMP2001 ProfileService

## Overview
This projects shows how I added a RESTful ProfileService API for Trail Application.
The purpose of this project was to allow for user profiles to be created, retrieved, updated and deleted and also manage relationships between users, locations and activites by using a SQL Server database.
To do this the API uses authentication and role-based authorisation to help control access.

## Technologies Used
- Python
- Flask
- Connexion
- Swagger
- SQLAlchemy
- Marshmallow
- Microsoft SQL Server
- pyodbc
- Docker

## Database
The project uses a Microsoft SQL Server database and it has these tabkes:
- CW2.User_Profiles
- CW2.Location
- CW2.Activity
- CW2.User_Activity

With a database view called CW2.UserActivityView

## API Endpoints
- GET - this retrieves all profiles but can only be used by Admins or a specific profile
- POST - this will create a profile
- PUT - this will update a profile
- DELETE - this will delete a profile

To help protect these endpoints I used authentication so that users can only access and update their own profiles and only admins can extra permissions.

## To run locally
1. Clone a GitHub repository
2. Create a Python environment
3. Install dependencies
4. Add the required database environment variables in a .env file
5. Start the application
6. Open Swagger

## Security
This project implemets:
- Authentication by using the university API
- Role-based authorisation
- Protection against unauthorised profile updates
- Environment variables for database credentials
- Not including the .env file from Git and Docker Images

