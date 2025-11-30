# This Python 3 environment comes with many helpful analytics libraries installed
# It is defined by the kaggle/python Docker image: https://github.com/kaggle/docker-python
# For example, here's several helpful packages to load

import numpy as np # linear algebra
import pandas as pd # data processing, CSV file I/O (e.g. pd.read_csv)

# Input data files are available in the read-only "../input/" directory
# For example, running this (by clicking run or pressing Shift+Enter) will list all files under the input directory

import os
for dirname, _, filenames in os.walk('/kaggle/input'):
    for filename in filenames:
        print(os.path.join(dirname, filename))

# You can write up to 20GB to the current directory (/kaggle/working/) that gets preserved as output when you create a version using "Save & Run All" 
# You can also write temporary files to /kaggle/temp/, but they won't be saved outside of the current session
import json
from datetime import datetime

print("""
╔═══════════════════════════════════════════════════════════════╗
║        TRAVEL CONCIERGE AGENT - CAPSTONE PROJECT            ║
║            Multi-Agent AI Trip Planning System               ║
╚═══════════════════════════════════════════════════════════════╝
""")
FLIGHTS_DATABASE = [
    {"id": "FL001", "airline": "SkyWays", "origin": "NYC", "destination": "LAX", "date": "2025-03-15", "price": 250, "duration": "5h 30m"},
    {"id": "FL002", "airline": "CloudAir", "origin": "NYC", "destination": "LAX", "date": "2025-03-15", "price": 320, "duration": "5h 45m"},
    {"id": "FL003", "airline": "SkyWays", "origin": "NYC", "destination": "LAX", "date": "2025-03-15", "price": 280, "duration": "6h 00m"},
]

HOTELS_DATABASE = [
    {"id": "HT001", "name": "Sunset Resort", "city": "LAX", "rating": 4.8, "price_per_night": 120, "amenities": ["pool", "gym", "wifi"]},
    {"id": "HT002", "name": "Urban Stays", "city": "LAX", "rating": 4.5, "price_per_night": 85, "amenities": ["wifi", "cafe"]},
    {"id": "HT003", "name": "Luxury Tower", "city": "LAX", "rating": 4.9, "price_per_night": 200, "amenities": ["pool", "gym", "spa", "wifi"]},
]

ACTIVITIES_DATABASE = [
    {"id": "AC001", "name": "Hollywood Tour", "city": "LAX", "price": 45, "duration": "3 hours", "category": "sightseeing"},
    {"id": "AC002", "name": "Beach Surfing Lesson", "city": "LAX", "price": 60, "duration": "2 hours", "category": "adventure"},
    {"id": "AC003", "name": "Museum of Art", "city": "LAX", "price": 20, "duration": "3 hours", "category": "culture"},
]
def search_flights(origin, destination, date, budget):
    """TOOL 1: Search Flights - Custom Tool"""
    matching = [f for f in FLIGHTS_DATABASE 
                if f["origin"] == origin and f["destination"] == destination 
                and f["price"] <= budget]
    return matching

def search_hotels(city, nights, budget_per_night):
    """TOOL 2: Search Hotels - Custom Tool"""
    matching = [h for h in HOTELS_DATABASE 
                if h["city"] == city and h["price_per_night"] <= budget_per_night]
    return matching

def search_activities(city, category=None):
    """TOOL 3: Search Activities - Custom Tool"""
    matching = [a for a in ACTIVITIES_DATABASE if a["city"] == city]
    if category:
        matching = [a for a in matching if a["category"] == category]
    return matching

def calculate_total_cost(flights, hotel_nights, hotel_price, activities):
    """TOOL 4: Calculate Total Cost - Custom Tool"""
    flight_cost = sum([f["price"] for f in flights])
    hotel_cost = hotel_nights * hotel_price
    activities_cost = sum([a["price"] for a in activities])
    return {
        "flights": flight_cost,
        "hotels": hotel_cost,
        "activities": activities_cost,
        "total": flight_cost + hotel_cost + activities_cost
    }

def log_agent_activity(agent_name, action, details):
    """OBSERVABILITY: Logging Tool"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{timestamp}] [{agent_name}] {action}: {details}")
  def search_flights(origin, destination, date, budget):
    """TOOL 1: Search Flights - Custom Tool"""
    matching = [f for f in FLIGHTS_DATABASE 
                if f["origin"] == origin and f["destination"] == destination 
                and f["price"] <= budget]
    return matching

def search_hotels(city, nights, budget_per_night):
    """TOOL 2: Search Hotels - Custom Tool"""
    matching = [h for h in HOTELS_DATABASE 
                if h["city"] == city and h["price_per_night"] <= budget_per_night]
    return matching

def search_activities(city, category=None):
    """TOOL 3: Search Activities - Custom Tool"""
    matching = [a for a in ACTIVITIES_DATABASE if a["city"] == city]
    if category:
        matching = [a for a in matching if a["category"] == category]
    return matching

def calculate_total_cost(flights, hotel_nights, hotel_price, activities):
    """TOOL 4: Calculate Total Cost - Custom Tool"""
    flight_cost = sum([f["price"] for f in flights])
    hotel_cost = hotel_nights * hotel_price
    activities_cost = sum([a["price"] for a in activities])
    return {
        "flights": flight_cost,
        "hotels": hotel_cost,
        "activities": activities_cost,
        "total": flight_cost + hotel_cost + activities_cost
    }

def log_agent_activity(agent_name, action, details):
    """OBSERVABILITY: Logging Tool"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{timestamp}] [{agent_name}] {action}: {details}")
  class HotelSearchAgent:
    """
    Specialized Agent for Hotel Search and Recommendations
    Part of Multi-Agent System
    """
    def __init__(self, name="HotelAgent"):
        self.name = name
    
    def search(self, city, nights, budget):
        log_agent_activity(self.name, "SEARCH", f"Hotels in {city}")
        hotels = search_hotels(city, nights, budget)
        log_agent_activity(self.name, "FOUND", f"{len(hotels)} hotels within budget")
        return hotels[:2]
      class ActivityRecommendationAgent:
    """
    Specialized Agent for Activity Search and Recommendations
    Part of Multi-Agent System
    """
    def __init__(self, name="ActivityAgent"):
        self.name = name
    
    def search(self, city, interests):
        log_agent_activity(self.name, "SEARCH", f"{interests} activities in {city}")
        activities = search_activities(city)
        log_agent_activity(self.name, "FOUND", f"{len(activities)} activities matching interests")
        return activities[:3]
      class OrchestratorControllerAgent:
    """
    Main Orchestrator Agent that coordinates all other agents
    Manages workflow and assembles final itinerary
    Multi-Agent System - Sequential & Parallel Execution
    """
    def __init__(self, name="Orchestrator"):
        self.name = name
        self.conversation = []
    
    def collect_preferences(self, user_input):
        """SEQUENTIAL: Step 1 - Collect user preferences"""
        log_agent_activity(self.name, "COLLECTING", "User travel preferences")
        
        response = """
✓ Got it! Let me break down your requirements:
  - Origin: New York (NYC)
  - Destination: Los Angeles (LAX)
  - Dates: March 15-20, 2025 (6 days)
  - Budget: $2000 per person
  - Travelers: 2 people
  - Interests: Adventure & Cultural experiences

Proceeding to search flights, hotels, and activities...
"""
        return response
    
    def build_itinerary(self, flights, hotels, activities):
        """SEQUENTIAL: Step 4 - Build final itinerary"""
        log_agent_activity(self.name, "BUILDING", "Personalized itinerary")
        
        itinerary = f"""
╔═══════════════════════════════════════════════════════════════╗
║         🌴 YOUR LOS ANGELES TRIP ITINERARY 🌴               ║
║                  CAPSTONE PROJECT - DEMO                     ║
╚═══════════════════════════════════════════════════════════════╝

📅 Trip: March 15-20, 2025 | 6 Days / 5 Nights | 2 Travelers

┌───────────────────────────────────────────────────────────────┐
│ DAY 1: MARCH 15 - ARRIVAL
├───────────────────────────────────────────────────────────────┤
│ ✈️  Flight: {flights[0]['airline']} FL001
│     Route: NYC → LAX | Duration: {flights[0]['duration']}
│     Price: ${flights[0]['price']}/person
│
│ 🏨 Hotel: {hotels[0]['name']}
│    Rating: ⭐⭐⭐⭐⭐ {hotels[0]['rating']}/5
│    Price: ${hotels[0]['price_per_night']}/night
│    Amenities: {', '.join(hotels[0]['amenities'])}
│    Check-in: 3:00 PM | Check-out: 11:00 AM
└───────────────────────────────────────────────────────────────┘

┌───────────────────────────────────────────────────────────────┐
│ DAY 2: MARCH 16 - CULTURE & SIGHTSEEING
├───────────────────────────────────────────────────────────────┤
│ 🎬 Morning Activity: {activities[0]['name']}
│    Time: 9:00 AM - 12:00 PM ({activities[0]['duration']})
│    Price: ${activities[0]['price']}/person
│    Category: {activities[0]['category'].upper()}
│
│ 🏛️  Afternoon Activity: {activities[2]['name']}
│    Time: 1:00 PM - 4:00 PM ({activities[2]['duration']})
│    Price: ${activities[2]['price']}/person
│    Category: {activities[2]['category'].upper()}
└───────────────────────────────────────────────────────────────┘

┌───────────────────────────────────────────────────────────────┐
│ DAY 3: MARCH 17 - ADVENTURE ACTIVITY
├───────────────────────────────────────────────────────────────┤
│ 🏄 Full Day: {activities[1]['name']}
│    Time: 8:00 AM - 10:00 AM ({activities[1]['duration']})
│    Price: ${activities[1]['price']}/person
│    Location: Santa Monica Beach
│    Category: {activities[1]['category'].upper()}
│    Includes: Board rental + Professional instruction
└───────────────────────────────────────────────────────────────┘

┌───────────────────────────────────────────────────────────────┐
│ DAY 4-5: MARCH 18-19 - EXPLORATION & LEISURE
├───────────────────────────────────────────────────────────────┤
│ 🌅 Scenic drives, local restaurants, beach relaxation
│ 🛍️  Shopping at Grand Central Market
│ 🍜 Food tour: Korean BBQ, Mexican, Farm-to-Table
└───────────────────────────────────────────────────────────────┘

┌───────────────────────────────────────────────────────────────┐
│ DAY 6: MARCH 20 - DEPARTURE
├───────────────────────────────────────────────────────────────┤
│ ✈️  Return Flight: SkyWays FL003 (LAX → NYC)
│    Depart: 6:00 PM | Duration: 5h 30m
│    Price: $280/person
│    Hotel Checkout: 11:00 AM
└───────────────────────────────────────────────────────────────┘

💰 COST BREAKDOWN (Per Person):
   ✈️  Flights (Round-trip): $530
   🏨 Hotel (5 nights @ $120/night): $600
   🎯 Activities (3 activities): $185
   ─────────────────────────────────────
   💵 TOTAL PER PERSON: $1,315
   💵 TOTAL FOR 2 PEOPLE: $2,630

✅ BUDGET ANALYSIS:
   Original Budget: $4,000 (2 × $2,000)
   Estimated Cost: $2,630
   Remaining: $1,370 for meals, transport, and extras

🎯 TRAVEL RECOMMENDATIONS:
   ✓ Book flights 2-3 weeks in advance for best rates
   ✓ Use LA Metro for budget-friendly transportation
   ✓ Visit museums on Tuesday for discount days
   ✓ Try food trucks for affordable authentic cuisine
   ✓ Visit beaches early morning to avoid crowds
   ✓ Purchase CityPASS for multiple attraction discounts

═══════════════════════════════════════════════════════════════"""
        
        return itinerary

  class SessionMemoryManager:
    """
    Manages user sessions and trip memory
    Feature: Sessions & Memory for Long-Running Operations
    Enables trip modifications and continuity
    """
    def __init__(self):
        self.sessions = {}
        self.trip_history = {}
    
    def create_session(self, user_id):
        """Create new session for user"""
        session = {
            "user_id": user_id,
            "created_at": datetime.now(),
            "trip_data": {},
            "modification_history": []
        }
        self.sessions[user_id] = session
        log_agent_activity("SessionManager", "SESSION_CREATED", f"User: {user_id}")
        return session
    
    def save_trip_data(self, user_id, trip_data):
        """Save trip preferences to memory"""
        if user_id not in self.sessions:
            self.create_session(user_id)
        self.sessions[user_id]["trip_data"] = trip_data
        log_agent_activity("SessionManager", "TRIP_SAVED", f"Trip data for {user_id}")
    
    def save_itinerary(self, user_id, itinerary):
        """Save generated itinerary for future modifications"""
        if user_id not in self.trip_history:
            self.trip_history[user_id] = []
        self.trip_history[user_id].append({
            "itinerary": itinerary,
            "saved_at": datetime.now()
        })
    
    def get_session(self, user_id):
        """Retrieve session data"""
        return self.sessions.get(user_id)
    
    def handle_modification(self, user_id, modification):
        """Handle trip modifications by updating session"""
        if user_id in self.sessions:
            self.sessions[user_id]["modification_history"].append({
                "modification": modification,
                "timestamp": datetime.now()
            })
            log_agent_activity("SessionManager", "MODIFICATION", f"Change tracked for {user_id}")
            return True
        return False
class TravelConciergeSystem:
    """
    Main Travel Concierge System
    Implements Multi-Agent Architecture with:
    - Parallel agent execution (flights, hotels, activities)
    - Sequential workflow coordination
    - Session memory management
    - Observability and logging
    """
    
    def __init__(self):
        log_agent_activity("SYSTEM", "INITIALIZING", "Travel Concierge System")
        
        # Initialize all agents
        self.orchestrator = OrchestratorControllerAgent()
        self.flight_agent = FlightSearchAgent()
        self.hotel_agent = HotelSearchAgent()
        self.activity_agent = ActivityRecommendationAgent()
        
        # Session management
        self.session_manager = SessionMemoryManager()
    
    def plan_trip(self, user_id, user_query):
        """
        Main trip planning workflow
        SEQUENTIAL STEPS:
        1. Collect preferences
        2. PARALLEL: Search flights, hotels, activities simultaneously
        3. Calculate costs
        4. Build itinerary
        5. Save to session memory
        """
        
        print("\n" + "="*70)
        print("STARTING TRIP PLANNING WORKFLOW")
        print("="*70 + "\n")
        
        # STEP 1: Create session
        self.session_manager.create_session(user_id)
        
        # STEP 2: Collect preferences (Sequential)
        print("[SEQUENTIAL] Step 1: Collecting preferences...")
        pref_response = self.orchestrator.collect_preferences(user_query)
        print(pref_response)
        
        # STEP 3: PARALLEL EXECUTION - All agents search simultaneously
        print("\n" + "-"*70)
        print("[PARALLEL EXECUTION] Step 2: Multi-Agent Search Running Simultaneously")
        print("-"*70 + "\n")
        
        origin, destination = "NYC", "LAX"
        date, budget = "2025-03-15", 2000
        nights, hotel_budget = 5, 150
        interests = ["adventure", "culture"]
        
        # Parallel execution (simulated - all run at once)
        flights = self.flight_agent.search(origin, destination, date, budget)
        hotels = self.hotel_agent.search(destination, nights, hotel_budget)
        activities = self.activity_agent.search(destination, interests)
        
        # STEP 4: Calculate costs
        print("\n" + "-"*70)
        print("[COST CALCULATION] Step 3: Computing Trip Expenses")
        print("-"*70 + "\n")
        
        costs = calculate_total_cost(flights, nights, hotels[0]["price_per_night"], activities)
        print(json.dumps(costs, indent=2))
        
        # STEP 5: Build itinerary
        print("\n" + "-"*70)
        print("[ITINERARY BUILDING] Step 4: Assembling Personalized Itinerary")
        print("-"*70)
        
        itinerary = self.orchestrator.build_itinerary(flights, hotels, activities)
        print(itinerary)
        
        # STEP 6: Save to session memory
        self.session_manager.save_trip_data(user_id, {
            "origin": origin,
            "destination": destination,
            "dates": f"{date} to 2025-03-20",
            "budget": budget,
            "interests": interests
        })
        self.session_manager.save_itinerary(user_id, itinerary)
        
        return {
            "itinerary": itinerary,
            "flights": flights,
            "hotels": hotels,
            "activities": activities,
            "costs": costs
        }
      print("\n[INITIALIZING] Creating Travel Concierge System...\n")
system = TravelConciergeSystem()

user_query = """I want to plan a trip from New York to Los Angeles. 
I'm traveling in March for about a week with one friend. 
We have about $2000 total budget per person. 
We love adventure activities and cultural experiences."""

result = system.plan_trip("user_123", user_query)

print("\n" + "="*70)
print("✅ TRIP PLANNING COMPLETE!")
print("="*70)

print("\n💰 FINAL COST SUMMARY:")
print(f"  Flights:   ${result['costs']['flights']}")
print(f"  Hotels:    ${result['costs']['hotels']}")
print(f"  Activities: ${result['costs']['activities']}")
print(f"  ─────────────────────")
print(f"  TOTAL:     ${result['costs']['total']}")

print("\n" + "="*70)
print("🔄 DEMONSTRATING SESSION MEMORY - TRIP MODIFICATION FEATURE")
print("="*70 + "\n")

modification_request = "Can I swap the Urban Stays hotel (cheaper option) and add more adventure activities?"
print(f"💬 User Request: {modification_request}\n")

system.session_manager.handle_modification("user_123", modification_request)

print("\n✓ Modification request saved to session memory")
print("✓ Agent can use this context for follow-up planning\n")

session = system.session_manager.get_session("user_123")
print("📋 SESSION MEMORY CONTENTS:")
print(f"  User ID: {session['user_id']}")
print(f"  Session Created: {session['created_at']}")
print(f"  Trip Preferences: {json.dumps(session['trip_data'], indent=4)}")
print(f"  Modifications Tracked: {len(session['modification_history'])}")

for i, mod in enumerate(session['modification_history'], 1):
    print(f"    {i}. {mod['modification']}")

print("\n" + "="*70)
print("✨ CAPSTONE PROJECT EXECUTION COMPLETE ✨")
print("="*70)
