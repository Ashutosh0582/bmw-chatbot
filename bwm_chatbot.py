import random
import time

# BMW Car Database
bmw_data = {
    "x1": {"name": "BMW X1", "price": "₹49-52 lakh", "engine": "2.0L Petrol/Diesel", "mileage": "16-20 km/l", "type": "SUV"},
    "x3": {"name": "BMW X3", "price": "₹68-75 lakh", "engine": "2.0L Petrol/Diesel", "mileage": "13-18 km/l", "type": "SUV"},
    "x5": {"name": "BMW X5", "price": "₹95L-1.1Cr", "engine": "3.0L Petrol/Diesel", "mileage": "10-15 km/l", "type": "SUV"},
    "3 series": {"name": "BMW 3 Series", "price": "₹72 lakh", "engine": "2.0L Petrol", "mileage": "16 km/l", "type": "Sedan"},
    "5 series": {"name": "BMW 5 Series", "price": "₹68-75 lakh", "engine": "2.0L Petrol", "mileage": "15 km/l", "type": "Sedan"},
    "7 series": {"name": "BMW 7 Series", "price": "₹1.7 Cr", "engine": "3.0L Petrol", "mileage": "12 km/l", "type": "Luxury Sedan"},
    "i4": {"name": "BMW i4", "price": "₹72 lakh", "engine": "Electric", "mileage": "590 km", "type": "Electric"},
    "ix": {"name": "BMW iX", "price": "₹1.2 Cr", "engine": "Electric", "mileage": "635 km", "type": "Electric SUV"}
}

# Intent Dictionary
intent_index = {
    "price": ["price", "cost", "value"],
    "engine": ["engine", "power", "cc"],
    "mileage": ["mileage", "average", "range"],
    "type": ["type", "category", "suv", "sedan"],
    "models": ["models", "list", "all cars"]
}

# Typing Effect
def bot_print(text):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(0.01)
    print()

# Suggestions (same type priority)
def suggest_cars(current_car):
    current_type = bmw_data[current_car]["type"]
    
    same_type = []
    other = []
    
    for key in bmw_data:
        if key != current_car:
            if bmw_data[key]["type"] == current_type:
                same_type.append(bmw_data[key]["name"])
            else:
                other.append(bmw_data[key]["name"])
    
    suggestions = same_type + other
    return suggestions[:3]

# Greeting
def greeting():
    print("=" * 55)
    bot_print("🤖 BMW AI Assistant")
    print("=" * 55)
    bot_print("Welcome to the BMW Car Information System 🚗")
    bot_print("You can ask about models, price, engine, mileage, etc.")
    bot_print("Type 'exit' anytime to quit.\n")

def chatbot():
    context_car = None

    greeting()

    while True:
        print("-" * 55)
        user_input = input("👤 You: ").lower()

        if user_input == "exit":
            print("-" * 55)
            bot_print("👋 Thank you for using BMW Chatbot. Goodbye!")
            print("=" * 55)
            break

        if any(word in user_input for word in ["hi", "hello", "hey"]):
            bot_print("Hello! How can I assist you with BMW cars today?")
            continue

        # Show models
        if any(word in user_input for word in intent_index["models"]):
            print("\n📋 Available BMW Models")
            print("-" * 30)
            for car in bmw_data:
                print("•", bmw_data[car]["name"])
            print()
            continue

        # Detect car
        detected_car = None
        for key in bmw_data:
            if key in user_input:
                detected_car = key
                context_car = key
                break

        if not detected_car and context_car:
            detected_car = context_car

        if detected_car:
            car = bmw_data[detected_car]

            print("\n" + "=" * 55)
            bot_print(f"🚗 {car['name']} Details")
            print("=" * 55)

            if any(word in user_input for word in intent_index["price"]):
                print("💰 Price      :", car["price"])

            elif any(word in user_input for word in intent_index["engine"]):
                print("⚙️ Engine     :", car["engine"])

            elif any(word in user_input for word in intent_index["mileage"]):
                print("⛽ Mileage    :", car["mileage"])

            elif any(word in user_input for word in intent_index["type"]):
                print("🚘 Type       :", car["type"])

            else:
                print("🚘 Type       :", car["type"])
                print("💰 Price      :", car["price"])
                print("⚙️ Engine     :", car["engine"])
                print("⛽ Mileage    :", car["mileage"])

            print("\n💡 Recommended Cars")
            print("-" * 30)
            for sug in suggest_cars(detected_car):
                print("👉", sug)

            print("=" * 55)

        else:
            bot_print("❌ Please mention a valid BMW model or type 'all models'.")

if __name__ == "__main__":
    chatbot()