"""
Holiday Cost Calculator
This program calculates the total cost of a holiday including
flight, hotel, and car rental expenses.
"""

# Define available cities and their flight costs
CITY_FLIGHT_PRICES = {
    "london": 500,
    "paris": 450,
    "new york": 800,
    "tokyo": 1200,
    "dubai": 700,
    "rome": 550
}

# Define prices
HOTEL_PRICE_PER_NIGHT = 150
CAR_RENTAL_PRICE_PER_DAY = 50


def hotel_cost(num_nights):
    """
    Calculate the total cost for hotel stay.
    
    Args:
        num_nights: Number of nights staying at the hotel
    
    Returns:
        Total cost for hotel stay
    """
    return num_nights * HOTEL_PRICE_PER_NIGHT


def plane_cost(city_flight):
    """
    Calculate the cost of the flight based on the destination city.
    
    Args:
        city_flight: The city the user will fly to
    
    Returns:
        Cost of the flight
    """
    city = city_flight.lower()
    
    if city == "london":
        return CITY_FLIGHT_PRICES["london"]
    elif city == "paris":
        return CITY_FLIGHT_PRICES["paris"]
    elif city == "new york":
        return CITY_FLIGHT_PRICES["new york"]
    elif city == "tokyo":
        return CITY_FLIGHT_PRICES["tokyo"]
    elif city == "dubai":
        return CITY_FLIGHT_PRICES["dubai"]
    elif city == "rome":
        return CITY_FLIGHT_PRICES["rome"]
    else:
        return 0


def car_rental(rental_days):
    """
    Calculate the total cost of car rental.
    
    Args:
        rental_days: Number of days for car rental
    
    Returns:
        Total cost of car rental
    """
    return rental_days * CAR_RENTAL_PRICE_PER_DAY


def holiday_cost(num_nights, city_flight, rental_days):
    """
    Calculate the total cost of the holiday.
    
    Args:
        num_nights: Number of nights staying at the hotel
        city_flight: The city the user will fly to
        rental_days: Number of days for car rental
    
    Returns:
        Total holiday cost
    """
    flight = plane_cost(city_flight)
    hotel = hotel_cost(num_nights)
    car = car_rental(rental_days)
    
    return flight + hotel + car


def get_valid_city():
    """
    Get a valid city input from the user.
    
    Returns:
        A valid city name from the available options
    """
    print("\nAvailable destinations:")
    for city, price in CITY_FLIGHT_PRICES.items():
        print(f"  - {city.title()}: ${price}")
    
    while True:
        city = input("\nEnter your destination city: ").strip().lower()
        if city in CITY_FLIGHT_PRICES:
            return city
        print(f"Invalid city. Please choose from: {', '.join(CITY_FLIGHT_PRICES.keys())}")


def get_valid_integer(prompt, min_value=1):
    """
    Get a valid positive integer from the user.
    
    Args:
        prompt: The message to display to the user
        min_value: The minimum acceptable value
    
    Returns:
        A valid positive integer
    """
    while True:
        try:
            value = int(input(prompt))
            if value >= min_value:
                return value
            print(f"Please enter a number greater than or equal to {min_value}.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")


# Main program
def main():
    print("=" * 50)
    print("       HOLIDAY COST CALCULATOR")
    print("=" * 50)
    
    # Get user inputs
    city_flight = get_valid_city()
    num_nights = get_valid_integer("Enter the number of nights you'll stay: ")
    rental_days = get_valid_integer("Enter the number of days you'll need a car: ")
    
    # Calculate costs
    flight_cost = plane_cost(city_flight)
    hotel_cost_total = hotel_cost(num_nights)
    car_rental_cost = car_rental(rental_days)
    total_cost = holiday_cost(num_nights, city_flight, rental_days)
    
    # Display holiday details
    print("\n" + "=" * 50)
    print("          HOLIDAY DETAILS")
    print("=" * 50)
    print(f"Destination:        {city_flight.title()}")
    print(f"Number of nights:   {num_nights}")
    print(f"Car rental days:    {rental_days}")
    print("-" * 50)
    print(f"Flight cost:        ${flight_cost:,.2f}")
    print(f"Hotel cost:         ${hotel_cost_total:,.2f} ({num_nights} nights x ${HOTEL_PRICE_PER_NIGHT}/night)")
    print(f"Car rental cost:    ${car_rental_cost:,.2f} ({rental_days} days x ${CAR_RENTAL_PRICE_PER_DAY}/day)")
    print("=" * 50)
    print(f"TOTAL HOLIDAY COST: ${total_cost:,.2f}")
    print("=" * 50)


if __name__ == "__main__":
    main()
