import os
import sys

# Add backend to path
sys.path.insert(0, os.path.abspath('backend'))

from app import create_app
from extensions import db
from models.trip import Trip
from routes.trips import generate_trip
from utils.auth import get_current_user_id

app = create_app()

with app.app_context():
    # Find any trip
    trip = Trip.query.first()
    if not trip:
        print("No trips in database")
    else:
        print(f"Testing generation for trip {trip.id}")
        
        # We need to bypass the @jwt_required decorator and get_current_user_id
        # Let's call the services directly like generate_trip does
        from services.flight_service import FlightService
        from services.hotel_service import HotelService
        from services.transport_service import TransportService
        from services.sightseeing_service import SightseeingService
        from services.tripadvisor_service import TripAdvisorService
        from services.ai_service import AIService
        
        start_str = trip.start_date.isoformat()
        return_str = trip.return_date.isoformat()
        
        print("1. Flights...")
        try:
            flights = FlightService.search_flights(
                trip_id=trip.id,
                departure=trip.departure_place,
                destination=trip.destination_place,
                outbound_date=start_str,
                return_date=return_str,
                travel_class=trip.travel_class,
                num_travelers=trip.num_travelers,
                currency=trip.budget_currency,
            )
            print("OK")
        except Exception as e:
            print("Flights failed:", e)
            import traceback; traceback.print_exc()
            
        print("2. Hotels...")
        try:
            hotels = HotelService.search_hotels(
                trip_id=trip.id,
                destination=trip.destination_place,
                check_in=start_str,
                check_out=return_str,
                num_guests=trip.num_travelers,
                currency=trip.budget_currency,
            )
            print("OK")
        except Exception as e:
            print("Hotels failed:", e)
            import traceback; traceback.print_exc()

        print("3. Transport...")
        try:
            transport = TransportService.get_recommendations(trip.id)
            print("OK")
        except Exception as e:
            print("Transport failed:", e)
            import traceback; traceback.print_exc()
            
        print("4. Sightseeing...")
        try:
            sightseeing = SightseeingService.get_attractions(trip.id)
            print("OK")
        except Exception as e:
            print("Sightseeing failed:", e)
            import traceback; traceback.print_exc()
            
        print("5. Reviews...")
        try:
            reviews = TripAdvisorService.get_reviews(
                trip_id=trip.id,
                destination=trip.destination_place,
                entity_type="attraction",
            )
            print("OK")
        except Exception as e:
            print("Reviews failed:", e)
            import traceback; traceback.print_exc()
            
        print("6. AI...")
        try:
            itinerary = AIService.generate_itinerary(trip.id)
            print("OK")
        except Exception as e:
            print("AI failed:", e)
            import traceback; traceback.print_exc()
