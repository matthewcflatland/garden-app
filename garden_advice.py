def season_advice(season):
    """Determine advice based on the season."""
    if season == "summer":
        return "Water your plants regularly and provide some shade.\n"
    elif season == "winter":
        return "Protect your plants from frost with covers.\n"
    else:
        return "No advice for this season.\n"


def plant_advice(plant_type):
    """Determine advice based on the plant type."""
    if plant_type == "flower":
        return "Use fertilizer to encourage blooms."
    elif plant_type == "vegetable":
        return "Keep an eye out for pests!"
    else:
        return "No advice for this type of plant."


try:
    choice = input(
        "Would you like to get gardening advice? (yes/no): ").strip().lower()
    if choice == "yes":

        # Get user input for season and plant type
        season = input(
            "Enter the current season (spring, summer, autumn, winter): "
            ).strip().lower()

        # Get user input for plant type
        plant_type = input(
            "Enter the type of plant (flower, vegetable): "
            ).strip().lower()

        # Variable to hold gardening advice
        advice = ""

        # Get advice based on the season and plant type
        advice += season_advice(season)
        advice += plant_advice(plant_type)

        print(advice)

    elif choice == "no":
        print("Thank you for using the gardening advice program. Goodbye!")
    else:
        print("Invalid input. Please enter 'yes' or 'no'.")
except Exception as e:
    print(f"An error occurred: {e}. Please try again.")
