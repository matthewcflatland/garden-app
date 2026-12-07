try:
    choice = input(
        "Would you like to get gardening advice? (yes/no): ").strip().lower()
    if choice == "yes":
        season = input(
            "Enter the current season (spring, summer, autumn, winter): "
            ).strip().lower()
        plant_type = input(
            "Enter the type of plant (flower, vegetable): "
            ).strip().lower()

        # Variable to hold gardening advice
        advice = ""

        if season == "summer":
            advice += "Water your plants regularly and provide some shade.\n"
        elif season == "winter":
            advice += "Protect your plants from frost with covers.\n"
        else:
            advice += "No advice for this season.\n"

        if plant_type == "flower":
            advice += "Use fertilizer to encourage blooms."
        elif plant_type == "vegetable":
            advice += "Keep an eye out for pests!"
        else:
            advice += "No advice for this type of plant."

        print(advice)

    elif choice == "no":
        print("Thank you for using the gardening advice program. Goodbye!")
    else:
        print("Invalid input. Please enter 'yes' or 'no'.")
except Exception as e:
    print(f"An error occurred: {e}. Please try again.")

# TODO: Examples of possible features to add:
# - Add detailed comments explaining each block of code.
# - Refactor the code into functions for better readability and modularity.
# - Store advice in a dictionary for multiple plants and seasons.
# - Recommend plants based on the entered season.
