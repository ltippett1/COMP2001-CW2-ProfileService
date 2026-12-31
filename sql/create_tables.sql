-- ProfileService Database Tables

--Create schema
IF NOT EXISTS (
    SELECT 1 FROM sys.schemas WHERE name = 'CW2'
)
BEGIN
    EXEC('CREATE SCHEMA CW2');
END;
GO

--Activity Table
CREATE TABLE CW2.Activity (
    ActivityID INT IDENTITY(1,1) PRIMARY KEY,
    ActivityName VARCHAR(25) NOT NULL,
    ActivityDescription VARCHAR(50) NULL
);
GO

--Location Table
CREATE TABLE CW2.Location (
    LocationID INT IDENTITY(1,1) PRIMARY KEY,
    LocationName VARCHAR(50) NOT NULL UNIQUE
);
GO

--User Profile Table
CREATE TABLE CW2.User_Profile (
    UserID INT IDENTITY(1,1) PRIMARY KEY,
    Username VARCHAR(50) NOT NULL UNIQUE,
    FirstName VARCHAR(25) NULL,
    LastName VARCHAR(25) NULL,
    Bio VARCHAR(125) NULL,
    AccountCreated DATETIME2 NOT NULL DEFAULT GETDATE(),
    AccountUpdated DATETIME2 NOT NULL DEFAULT GETDATE(),
    Email VARCHAR(50) NULL,
    LocationID INT NULL,
    Role VARCHAR(10) NOT NULL DEFAULT 'User',

    CONSTRAINT FK_User_Profile_Location
        FOREIGN KEY (LocationID)
        REFERENCES CW2.Location(LocationID)
);
GO

--User Activity table
CREATE TABLE CW2.User_Activity (
    UserID INT NOT NULL,
    ActivityID INT NOT NULL,

    CONSTRAINT PK_User_Activity
        PRIMARY KEY (UserID, ActivityID),
    
    CONSTRAINT FK_User_Activity_User
        FOREIGN KEY (UserID)
        REFERENCES CW2.User_Profile(UserID),

    CONSTRAINT FK_User_Activity_Activity
        FOREIGN KEY (ActivityID)
        REFERENCES CW2.Activity(ActivityID)
);
GO