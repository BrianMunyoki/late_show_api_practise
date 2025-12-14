from app import app
from models import db,Episode_model,Guest_model,Appearance_model

def seed():
    app=create_app()

    with app.app_context():
        #clear tables first
        Appearance_model.query.delete()
        Guest_model.query.delete()
        Episode_model.query.delete()
        db.session.commit()
        #create episode
        e1=Episode_model(date="2025-12-01", number=1)
        e2=Episode_model(date="2025-12-03",number=2)

        #create guests

        g1=Guest_model(name="Brian", occupation="Journalist")
        g2=Guest_model(name="Kamau", occupation="Engineer")

        db.session.add_all([e1,e2,g1,g2])
        db.session.committ()
        # Create appearances (joins Guest + Episode)
        a1 = Appearance_model(guest_id=g1.id, episode_id=e1.id, rating=4)
        a2 = Appearance_model(guest_id=g2.id, episode_id=e1.id, rating=5)
        a3 = Appearance_model(guest_id=g1.id, episode_id=e2.id, rating=3)

        db.session.add_all([a1, a2, a3])
        db.session.commit()   

        print("Seed complete.")

if __name__ == "__main__":
    seed()