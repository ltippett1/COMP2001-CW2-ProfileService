--Create
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE PROCEDURE [CW2].[CREATEUserProfile]
    @Username VARCHAR(50)
AS
BEGIN
    SET NOCOUNT ON;

    INSERT INTO CW2.User_Profile (Username)
    VALUES (@Username);

END;
GO

--Read
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE PROCEDURE [CW2].[ReadUserProfile]
    @UserID INT
AS
BEGIN
    SET NOCOUNT ON;

    SELECT
        UserID,
        Username,
        FirstName,
        LastName,
        Bio,
        Email,
        LocationID,
        AccountCreated,
        AccountUpdated
    FROM CW2.User_Profile
    WHERE UserID = @UserID;
END;
GO

--Update
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE PROCEDURE [CW2].[UpdateUserProfile]
    @UserID INT,
    @Username VARCHAR(50),
    @FirstName VARCHAR(20),
    @LastName VARCHAR(25),
    @Bio VARCHAR(125),
    @Email VARCHAR(50),
    @LocationID INT
AS
BEGIN
    SET NOCOUNT ON;

    UPDATE CW2.User_Profile
    SET
        Username = @Username,
        FirstName = @FirstName,
        LastName = @LastName,
        Bio = @Bio,
        Email = @Email,
        LocationID = @LocationID,
        AccountUpdated = GETDATE()
    WHERE UserID = @UserID;
END;
GO

--Delete
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE PROCEDURE [CW2].[DeleteUserProfile]
    @UserID INT
AS
BEGIN
    SET NOCOUNT ON;

    BEGIN TRANSACTION;

    DELETE FROM CW2.User_Activity
    WHERE UserID = @UserID;

    DELETE FROM CW2.User_Profile
    WHERE UserID = @UserID;

    COMMIT TRANSACTION;
END;
GO

