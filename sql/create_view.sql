SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE VIEW [CW2].[UserActivityView] AS
SELECT
    u.userID,
    u.Username,
    u.FirstName,
    u.LastName,
    a.ActivityID,
    a.ActivityName,
    a.ActivityDescription
FROM CW2.User_Profile u  
JOIN CW2.User_Activity ua  
    ON u.UserID = ua.UserID 
JOIN CW2.Activity a   
    ON ua.ActivityID = a.ActivityID;
GO
