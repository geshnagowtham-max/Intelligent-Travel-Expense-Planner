import os
import sys
import datetime
import traceback

print("Script started...")

try:
    # Add backend to path
    sys.path.insert(0, os.path.abspath('backend'))
    
    from app import create_app
    from extensions import db
    from models.trip import Trip
    from models.flight import TripFlight
    from models.hotel import TripHotel
    from services.flight_service import FlightService
    from services.hotel_service import HotelService
    from services.budget_service import BudgetService
    
    print("Imports completed successfully.")
    
    app = create_app()
    print("Flask app created.")
    
    with app.app_context():
        print("Entered app context.")
        
        # Check if user 5 exists, if not, find or create a user
        from models.user import User
        user = db.session.query(User).filter_by(id=5).first()
        if not user:
            user = db.session.query(User).first()
            if not user:
                user = User(
                    id=5,
                    full_name="Test User",
                    email="test_user@example.com",
                    password_hash="pbkdf2:sha256:...",
                    preferred_currency="INR"
                )
                db.session.add(user)
                db.session.commit()
                print("Created user 5.")
            else:
                print(f"Using existing user ID: {user.id}")
        else:
            print("User 5 exists.")
            
        uid = user.id
        
        # Create a new test trip with a low budget
        trip = Trip(
            user_id=uid,
            departure_place="Hyderabad",
            destination_place="Goa",
            start_date=datetime.date(2026, 7, 10),
            return_date=datetime.date(2026, 7, 13),
            num_travelers=1,
            travel_class="economy",
            budget=10000.0,  # 10,000 INR
            budget_currency="INR",
            travel_preference="budget",
            status="draft"
        )
        db.session.add(trip)
        db.session.commit()
        
        print(f"Created trip ID: {trip.id}")
        
        # Generate flights
        print("Generating flights...")
        flights = FlightService.search_flights(
            trip_id=trip.id,
            departure=trip.departure_place,
            destination=trip.destination_place,
            outbound_date="2026-07-10",
            return_date="2026-07-13",
            travel_class=trip.travel_class,
            num_travelers=trip.num_travelers,
            currency=trip.budget_currency,
        )
        
        # Generate hotels
        print("Generating hotels...")
        hotels = HotelService.search_hotels(
            trip_id=trip.id,
            destination=trip.destination_place,
            check_in="2026-07-10",
            check_out="2026-07-13",
            num_guests=trip.num_travelers,
            currency=trip.budget_currency,
        )
        
        # Check budget summary
        summary = BudgetService.get_budget_summary(trip.id)
        print("\nBudget Summary:")
        for k, v in summary.items():
            print(f"  {k}: {v}")
            
        print("\nAll flights for this trip in DB:")
        all_flights = db.session.query(TripFlight).filter_by(trip_id=trip.id).all()
        for f in all_flights:
            print(f"  {f.id} - {f.direction} - {f.airline} - {f.price} {f.currency}")
            
        print("\nAll hotels for this trip in DB:")
        all_hotels = db.session.query(TripHotel).filter_by(trip_id=trip.id).all()
        for h in all_hotels:
            print(f"  {h.id} - {h.name} - {h.price_per_night} {h.currency} (total: {h.total_price})")

except Exception as e:
    print("An error occurred:")
    traceback.print_exc()
