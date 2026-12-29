from config import db, ma

class Location(db.Model):
    __tablename__ = "Location"
    __table_args__ = {"schema": "CW2"}

    LocationID = db.Column(db.Integer, primary_key=True)
    LocationName = db.Column(db.String(50), nullable=False, unique=True)

class UserProfile(db.Model):
    __tablename__ = "User_Profile"
    __table_args__ = {"schema": "CW2"}

    UserID = db.Column(db.Integer, primary_key=True)
    Username = db.Column(db.String(50), nullable=False, unique=True)
    FirstName = db.Column(db.String(20), nullable=True)
    LastName = db.Column(db.String(25), nullable=True)
    Bio = db.Column(db.String(125), nullable=True)
    AccountCreated = db.Column(db.DateTime, nullable=False)
    AccountUpdated = db.Column(db.DateTime, nullable=False)
    Email = db.Column(db.String(50), nullable=True)
    LocationID = db.Column(
        db.Integer,
        db.ForeignKey("CW2.Location.LocationID"),
        nullable=True
    )

class UserProfileSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = UserProfile
        load_instance = True
        sqla_session = db.session

user_profile_schema = UserProfileSchema()
user_profiles_schema = UserProfileSchema(many=True)