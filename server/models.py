from sqlalchemy.orm import validates
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy_serializer import SerializerMixin
from sqlalchemy.ext.associationproxy import association_proxy

db=SQLAlchemy()

class Episode_model(db.Model, SerializerMixin):
    __tablename__="episodes"
    id=db.Column(db.Integer, primary_key=True)
    date=db.Column(db.String, nullable=False)
    number=db.Column(db.Integer, nullable=False)
    appearances=db.relationship("Appearance_model", back_populates="episode", cascade="all, delete-orphan")
    guests=association_proxy("appearances","guest")
    serialize_rules=("-appearances.episode",)

class Guest_model(db.Model, SerializerMixin):
    __tablename__="guests"
    id=db.Column(db.Integer, primary_key=True)
    name=db.Column(db.String, nullable=False)
    occupation=db.Column(db.String, nullable=False)
    appearances=db.relationship("Appearance_model",back_populates="guest",cascade="all, delete-orphan")
    episodes=association_proxy("appearances","episode")
    serialize_rules=("-appearances.guest",)

class Appearance_model(db.Model,SerializerMixin):
    __tablename__="appearances"
    id=db.Column(db.Integer, primary_key=True)
    rating=db.Column(db.Integer, nullable=False)
    episode_id=db.Column(db.Integer, db.ForeignKey("episodes.id"), nullable=False)
    guest_id=db.Column(db.Integer, db.ForeignKey("guests.id"),nullable=False)
    episode=db.relationship("Episode_model", back_populates="appearances")
    guest=db.relationship("Guest_model", back_populates="appearances")
    serialize_rules=("-guest.appearances","-episode.appearances")

    @validates("rating")
    def validate_rating(self,key,value):
        if value is None:
            raise ValueError('rating is required')
        if not isinstance(value,int):
            raise ValueError("rating must be an integer")
        if value <1 or value > 5:
            raise ValueError("Rating must be between 1 and 5")
        return value