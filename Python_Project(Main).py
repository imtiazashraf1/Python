import random
import matplotlib.pyplot as plt

# Scientific constants
mars_gravity = 3.71
earth_gravity = 9.81

# Store data
locations = []
temperatures = []
water_data = []
masses = []

current_location = ""

# Welcome
print("================================")
print("       MARS EXPLORER 2026")
print("================================")

planet = input("Enter destination planet: ")

if planet.lower() == "mars":

    print("\nWelcome to Mars!")

    print("\nChoose your location:")
    print("1. Jezero Crater")
    print("2. Utopia Planitia")
    print("3. Gale Crater")

    choice = input("Enter 1, 2 or 3: ")

    places = {
        "1": "Jezero Crater",
        "2": "Utopia Planitia",
        "3": "Gale Crater"
    }

    if choice in places:
        current_location = places[choice]
        print("You reached", current_location)

    else:
        print("Invalid location.")

else:
    print("This mission only supports Mars.")


# Main menu
while current_location != "" :

    print("\n========== MISSION CONTROL ==========")
    print("1. Measure Temperature")
    print("2. Search for Water")
    print("3. Collect Soil")
    print("4. Calculate Sample Weight")
    print("5. Show Temperature Graph")
    print("6. Show Water Graph")
    print("7. Show Weight Graph")
    print("0. Exit")

    choice = input("Enter your choice: ")

    # Temperature
    if choice == "1":

        temp = random.uniform(-80, 5)

        temperatures.append(temp)
        locations.append(current_location)

        print("Temperature:", round(temp, 2), "°C")

    # Water detection
    elif choice == "2":

        water = random.uniform(0, 100)

        water_data.append(water)

        print("Water detection signal:", round(water, 2))

        if water >= 70:
            print("Strong possible water signal!")
        elif water >= 40:
            print("Possible water signal.")
        else:
            print("Weak water signal.")

        print("Note: This is a simulated reading.")

    # Soil collection
    elif choice == "3":

        mass = float(input("Enter soil mass in grams: "))

        if mass > 0:
            masses.append(mass)
            print("Soil sample collected!")
        else:
            print("Mass must be positive.")

    # Weight calculation
    elif choice == "4":

        if len(masses) == 0:
            print("Collect a sample first.")

        else:
            for mass in masses:

                kg = mass / 1000

                mars_weight = kg * mars_gravity
                earth_weight = kg * earth_gravity

                print("\nSample mass:", mass, "g")
                print("Weight on Mars:", round(mars_weight, 3), "N")
                print("Weight on Earth:", round(earth_weight, 3), "N")

    # Temperature graph
    elif choice == "5":

        if temperatures:
            plt.plot(locations, temperatures, marker="o")
            plt.title("Temperature on Mars")
            plt.xlabel("Location")
            plt.ylabel("Temperature (°C)")
            plt.grid()
            plt.show()
        else:
            print("No temperature data available.")

    # Water graph
    elif choice == "6":

        if water_data:
            plt.plot(water_data, marker="o")
            plt.title("Underground Water Detection")
            plt.xlabel("Scan Number")
            plt.ylabel("Detection Signal")
            plt.grid()
            plt.show()
        else:
            print("No water data available.")

    # Weight graph
    elif choice == "7":

        if masses:
            mars = [m / 1000 * mars_gravity for m in masses]
            earth = [m / 1000 * earth_gravity for m in masses]

            x = range(len(masses))

            plt.bar(x, mars, width=0.4, label="Mars")
            plt.bar([i + 0.4 for i in x], earth,
                    width=0.4, label="Earth")

            plt.title("Sample Weight Comparison")
            plt.xlabel("Sample")
            plt.ylabel("Weight (N)")
            plt.legend()
            plt.show()
        else:
            print("Collect a sample first.")

    elif choice == "0":

        print("Mars mission completed!")
        break
