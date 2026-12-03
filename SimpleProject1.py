"""
MARS EXPLORER 2040
Advanced Mars Mission & Scientific Research System

University project: beginner-friendly scientific simulation.
Real Mars research facts are separated from simulated rover readings.

Install:
    python -m pip install matplotlib

Run:
    python mars_explorer_2040.py
"""

import math
import random
from datetime import datetime, timedelta
import matplotlib.pyplot as plt


class MarsMission:

    def __init__(self):

        # 1. MISSION SETTINGS AND CONSTANTS

        self.astronaut_name = "Student Researcher"
        self.mission_name = "MARS EXPLORER 2040"

        self.MARS_GRAVITY = 3.71
        self.EARTH_GRAVITY = 9.81
        self.SPEED_OF_LIGHT = 299792.458  # km/s

        # Approximate Earth-Mars distances in kilometres
        self.average_distance = 225_000_000
        self.minimum_distance = 54_600_000
        self.maximum_distance = 401_000_000

        # Simplified hypothetical spacecraft parameters
        self.dry_mass = 120_000
        self.payload_mass = 100_000
        self.specific_impulse = 380

        # Mars exploration locations
        self.locations = {
            "1": "Jezero Crater",
            "2": "Utopia Planitia",
            "3": "Gale Crater"
        }

        self.current_location = None

        # Data storage
        self.temperature_readings = []
        self.temperature_locations = []

        self.water_readings = []
        self.water_locations = []

        self.ice_readings = []

        self.samples = []

    # ------------------------------------------------
    # 2. INTRODUCTION
    # ------------------------------------------------

    def welcome(self):

        print("\n" + "=" * 66)
        print("                 MARS EXPLORER 2040")
        print("       ADVANCED MARS MISSION & RESEARCH SYSTEM")
        print("=" * 66)

        print("Mission objective: Travel to Mars and investigate its surface,")
        print("possible water/ice deposits, and soil (regolith) samples.")

        print("Researcher:", self.astronaut_name)

        print("=" * 66)

    # ------------------------------------------------
    # 3. SPACE TRAVEL CALCULATIONS
    # ------------------------------------------------

    def calculate_travel_time(self, velocity_km_s, distance=None):

        """Calculate ideal travel time at a constant average speed."""

        if distance is None:
            distance = self.average_distance

        if velocity_km_s <= 0:
            raise ValueError("Velocity must be greater than zero.")

        seconds = distance / velocity_km_s

        return seconds / 86400

    def communication_delay(self, distance_km):

        """Calculate one-way and round-trip communication delay."""

        one_way_seconds = distance_km / self.SPEED_OF_LIGHT

        one_way_minutes = one_way_seconds / 60

        round_trip_minutes = (2 * one_way_seconds) / 60

        return one_way_minutes, round_trip_minutes

    def rocket_equation(self, delta_v):

        """
        Ideal Tsiolkovsky rocket equation.

        This simplified calculation ignores staging,
        gravity losses and real engine limitations.
        """

        g0 = 9.81

        final_mass = self.dry_mass + self.payload_mass

        initial_mass = final_mass * math.exp(
            delta_v / (self.specific_impulse * g0)
        )

        fuel_mass = initial_mass - final_mass

        return fuel_mass, initial_mass

    def energy_estimate(self, velocity_km_s):

        """
        Calculate ideal kinetic energy.

        This is not the total real-world energy
        needed for a Mars mission.
        """

        total_mass = self.dry_mass + self.payload_mass

        velocity_m_s = velocity_km_s * 1000

        energy_joules = 0.5 * total_mass * velocity_m_s ** 2

        energy_kwh = energy_joules / 3.6e6

        return energy_joules, energy_kwh

    def show_space_mission_analysis(self):

        print("\n" + "=" * 58)
        print("             SPACE MISSION ANALYSIS")
        print("=" * 58)

        velocity = 20.0

        travel_days = self.calculate_travel_time(velocity)

        one_way, round_trip = self.communication_delay(
            self.average_distance
        )

        fuel_mass, launch_mass = self.rocket_equation(12000)

        energy_j, energy_kwh = self.energy_estimate(velocity)

        launch_date = datetime(2040, 7, 15)

        arrival_date = launch_date + timedelta(days=travel_days)

        print("\n1. TRAVEL TIME")

        print(f"Assumed average speed: {velocity:.1f} km/s")

        print(
            f"Average Earth-Mars distance: "
            f"{self.average_distance:,.0f} km"
        )

        print(f"Ideal travel time: {travel_days:.1f} days")

        print("\n2. PROPULSION")

        print("Assumed delta-v: 12,000 m/s")

        print(
            f"Assumed specific impulse: "
            f"{self.specific_impulse} seconds"
        )

        print(f"Estimated propellant: {fuel_mass:,.0f} kg")

        print(f"Initial spacecraft mass: {launch_mass:,.0f} kg")

        print("\n3. EARTH-MARS COMMUNICATION")

        print(f"One-way light time: {one_way:.2f} minutes")

        print(f"Round-trip light time: {round_trip:.2f} minutes")

        print("\n4. IDEAL KINETIC ENERGY")

        print(f"Energy: {energy_j:.3e} joules")

        print(f"Equivalent: {energy_kwh:,.0f} kWh")

        print("\n5. MISSION TIMELINE")

        print("Launch date:", launch_date.strftime("%d %B %Y"))

        print(
            "Idealised arrival:",
            arrival_date.strftime("%d %B %Y")
        )

        print(
            "Note: Real Mars trajectories require orbital mechanics "
            "and manoeuvres."
        )

        print("=" * 58)

    # ------------------------------------------------
    # 4. ROVER NAVIGATION
    # ------------------------------------------------

    def travel_to_location(self):

        print("\nAVAILABLE MARS EXPLORATION LOCATIONS")

        for number, name in self.locations.items():

            print(number + ".", name)

        choice = input("Select a location (1-3): ").strip()

        if choice not in self.locations:

            print("Invalid selection. Please enter 1, 2 or 3.")

            return

        self.current_location = self.locations[choice]

        print("\nRover travelling to", self.current_location, "...")

        print("Destination reached.")

        print("Rover is ready for scientific research.")

    def check_location(self):

        if self.current_location is None:

            print(
                "Please select a Mars location first "
                "(menu option 2)."
            )

            return False

        return True

    # ------------------------------------------------
    # 5. TEMPERATURE SENSOR
    # ------------------------------------------------

    def measure_temperature(self):

        if not self.check_location():

            return

        # Simulated surface temperature
        temperature = random.uniform(-90, 5)

        self.temperature_readings.append(temperature)

        self.temperature_locations.append(self.current_location)

        print("\nMARTIAN TEMPERATURE REPORT")

        print("Location:", self.current_location)

        print(
            f"Simulated surface temperature: "
            f"{temperature:.2f} °C"
        )

        print(
            "Note: This is a simulated sensor reading, "
            "not live Mars data."
        )

    # ------------------------------------------------
    # 6. UNDERGROUND WATER AND ICE SCANNER
    # ------------------------------------------------

    def water_detection(self):

        if not self.check_location():

            return

        depth = random.uniform(0.5, 5.0)

        hydration_signal = random.uniform(0, 100)

        ice_signal = random.uniform(0, 100)

        self.water_readings.append(hydration_signal)

        self.ice_readings.append(ice_signal)

        self.water_locations.append(self.current_location)

        print("\nUNDERGROUND SCANNER REPORT")

        print("Location:", self.current_location)

        print(f"Simulated scan depth: {depth:.2f} metres")

        print(
            f"Hydration signal: "
            f"{hydration_signal:.2f} relative units"
        )

        print(
            f"Ice signal: "
            f"{ice_signal:.2f} relative units"
        )

        if ice_signal >= 70 and hydration_signal >= 60:

            print(
                "Interpretation: Strong simulated "
                "water/ice indicators."
            )

        elif ice_signal >= 40 or hydration_signal >= 40:

            print(
                "Interpretation: Possible simulated "
                "water-related indicators."
            )

        else:

            print(
                "Interpretation: Weak simulated "
                "water-related indicators."
            )

        print(
            "Important: Signal values are invented "
            "for this simulation."
        )

        print(
            "They are NOT percentages of water "
            "and are NOT real Mars readings."
        )

    # ------------------------------------------------
    # 7. PUBLISHED MARS RESEARCH
    # ------------------------------------------------

    def show_real_research(self):

        print("\n" + "=" * 62)

        print("             PUBLISHED MARS RESEARCH")

        print("=" * 62)

        print(
            "These are published research summaries, "
            "not rover readings."
        )

        if self.current_location == "Utopia Planitia":

            print("\nUTOPIA PLANITIA")

            print(
                "* NASA Mars Reconnaissance Orbiter research "
                "identified a substantial buried water-ice "
                "deposit in a studied region."
            )

            print(
                "* The ice-rich material was estimated to contain "
                "roughly 50-85% water ice by volume in that "
                "particular deposit."
            )

            print(
                "* A separate study at the southern Utopia Planitia "
                "Zhurong landing region found no evidence for a "
                "water-rich layer in the upper ~80 metres "
                "at that landing area."
            )

            print(
                "\nThese findings concern different areas "
                "and instruments."
            )

            print(
                "They should not be treated as measurements "
                "of one location."
            )

            print(
                "Source leads: NASA/JPL, 'Mars Ice Deposit Holds "
                "as Much Water as Lake Superior'; Nature, "
                "Zhurong subsurface radar study."
            )

        elif self.current_location == "Jezero Crater":

            print("\nJEZERO CRATER")

            print(
                "* NASA's Perseverance mission has documented "
                "geological evidence of an ancient lake "
                "environment and river delta."
            )

            print(
                "* These landforms indicate that liquid water "
                "shaped this region in Mars' distant past."
            )

            print(
                "Source lead: NASA/JPL Perseverance rover "
                "mission updates."
            )

        elif self.current_location == "Gale Crater":

            print("\nGALE CRATER")

            print(
                "* NASA's Curiosity rover has studied "
                "sedimentary rocks and minerals that formed "
                "in ancient watery environments."
            )

            print(
                "* The observations provide evidence that "
                "liquid water existed in Gale Crater "
                "in the ancient past."
            )

            print(
                "Source lead: NASA/JPL Curiosity mission "
                "science results."
            )

        else:

            print(
                "\nSelect a location first to view "
                "the related research summary."
            )

        print(
            "\nScientific note: Past water evidence does not mean "
            "liquid water is currently present at the rover's "
            "exact position."
        )

        print("=" * 62)

    # ------------------------------------------------
    # 8. SOIL / REGOLITH SAMPLE COLLECTION
    # ------------------------------------------------

    def collect_soil_sample(self):

        if not self.check_location():

            return

        print("\nSOIL SAMPLE COLLECTION")

        try:

            mass_g = float(
                input(
                    "Enter collected sample mass in grams "
                    "(e.g. 250): "
                )
            )

            if mass_g <= 0:

                print("Mass must be greater than zero.")

                return

        except ValueError:

            print("Please enter a valid number.")

            return

        sample = {

            "location": self.current_location,

            "mass_g": mass_g,

            "water_percent": random.uniform(0, 10)

        }

        self.samples.append(sample)

        print("Sample collected successfully.")

        print(f"Sample mass: {mass_g:.2f} g")

        print("Sample material: simulated Martian regolith")

        print("Sample number:", len(self.samples))

    def analyse_samples(self):

        if not self.samples:

            print(
                "No samples collected yet. "
                "Use menu option 6 first."
            )

            return

        print("\nREGOLITH SAMPLE ANALYSIS")

        for i, sample in enumerate(self.samples, start=1):

            water_mass = (
                sample["mass_g"] *
                sample["water_percent"] / 100
            )

            dry_mass = sample["mass_g"] - water_mass

            print(
                f"\nSample {i} - {sample['location']}"
            )

            print(
                f"Total mass: {sample['mass_g']:.2f} g"
            )

            print(
                f"Simulated water/ice estimate: "
                f"{sample['water_percent']:.2f}%"
            )

            print(
                f"Estimated water/ice mass: "
                f"{water_mass:.2f} g"
            )

            print(
                f"Estimated dry regolith mass: "
                f"{dry_mass:.2f} g"
            )

        print(
            "\nNote: Composition values are simulated assumptions, "
            "not laboratory measurements of actual Martian soil."
        )

    # ------------------------------------------------
    # 9. MASS AND WEIGHT CALCULATIONS
    # ------------------------------------------------

    def show_sample_weights(self):

        if not self.samples:

            print(
                "Collect a sample first "
                "(menu option 6)."
            )

            return

        print("\nSAMPLE MASS AND WEIGHT")

        for i, sample in enumerate(self.samples, start=1):

            mass_kg = sample["mass_g"] / 1000

            mars_weight = mass_kg * self.MARS_GRAVITY

            earth_weight = mass_kg * self.EARTH_GRAVITY

            print(
                f"\nSample {i} ({sample['location']})"
            )

            print(
                f"Mass: {sample['mass_g']:.2f} g "
                f"({mass_kg:.3f} kg)"
            )

            print(
                f"Weight on Mars: {mars_weight:.3f} N"
            )

            print(
                f"Weight on Earth: {earth_weight:.3f} N"
            )

        print(
            "\nFormula: Weight (N) = mass (kg) "
            "x gravitational acceleration (m/s^2)"
        )

        print(
            "Mass stays the same; weight changes with gravity."
        )

    # ------------------------------------------------
    # 10. SCIENTIFIC GRAPHS
    # ------------------------------------------------

    def plot_temperature(self):

        if not self.temperature_readings:

            print(
                "No temperature data yet. "
                "Measure temperature first."
            )

            return

        plt.figure(figsize=(9, 5))

        plt.plot(
            range(1, len(self.temperature_readings) + 1),
            self.temperature_readings,
            marker="o"
        )

        plt.xticks(
            range(1, len(self.temperature_locations) + 1),
            self.temperature_locations,
            rotation=20
        )

        plt.title("Simulated Martian Surface Temperature")

        plt.xlabel("Exploration location / reading")

        plt.ylabel("Temperature (°C)")

        plt.grid(True)

        plt.tight_layout()

        plt.show()

    def plot_water(self):

        if not self.water_readings:

            print(
                "No scanner data yet. "
                "Run the water scanner first."
            )

            return

        x = range(1, len(self.water_readings) + 1)

        plt.figure(figsize=(9, 5))

        plt.plot(
            x,
            self.water_readings,
            marker="o",
            label="Hydration signal"
        )

        plt.plot(
            x,
            self.ice_readings,
            marker="s",
            label="Ice signal"
        )

        plt.title("Simulated Underground Scanner Signals")

        plt.xlabel("Scan number")

        plt.ylabel("Relative signal (0-100)")

        plt.ylim(0, 100)

        plt.legend()

        plt.grid(True)

        plt.tight_layout()

        plt.show()

    def plot_weight_comparison(self):

        if not self.samples:

            print(
                "No samples yet. "
                "Collect a soil sample first."
            )

            return

        labels = [
            f"Sample {i}"
            for i in range(1, len(self.samples) + 1)
        ]

        masses = [
            sample["mass_g"] / 1000
            for sample in self.samples
        ]

        mars = [
            mass * self.MARS_GRAVITY
            for mass in masses
        ]

        earth = [
            mass * self.EARTH_GRAVITY
            for mass in masses
        ]

        positions = list(range(len(labels)))

        width = 0.35

        plt.figure(figsize=(9, 5))

        plt.bar(
            [p - width / 2 for p in positions],
            mars,
            width,
            label="Mars"
        )

        plt.bar(
            [p + width / 2 for p in positions],
            earth,
            width,
            label="Earth"
        )

        plt.xticks(positions, labels)

        plt.title("Weight of Collected Samples: Mars vs Earth")

        plt.xlabel("Collected sample")

        plt.ylabel("Weight (N)")

        plt.legend()

        plt.grid(axis="y")

        plt.tight_layout()

        plt.show()

    def plot_mission_analysis(self):

        # Travel time graph
        velocities = [
            v for v in range(10, 41, 2)
        ]

        travel_days = [
            self.calculate_travel_time(v)
            for v in velocities
        ]

        # Rocket propellant graph
        delta_vs = [
            v for v in range(4000, 16001, 500)
        ]

        fuel_tonnes = [
            self.rocket_equation(dv)[0] / 1000
            for dv in delta_vs
        ]

        # Communication delay graph
        distances_million = [
            v for v in range(50, 401, 10)
        ]

        delays = [
            self.communication_delay(
                v * 1_000_000
            )[0]
            for v in distances_million
        ]

        # Uranium-238 radioactive decay
        days = list(range(0, 301, 5))

        half_life_days = 4.468e9 * 365.25

        activities = [
            math.exp(
                -math.log(2) * day / half_life_days
            )
            for day in days
        ]

        # Display four graphs
        fig, axes = plt.subplots(
            2, 2, figsize=(12, 8)
        )

        axes[0, 0].plot(
            velocities,
            travel_days
        )

        axes[0, 0].set_title(
            "Travel Time vs Average Speed"
        )

        axes[0, 0].set_xlabel(
            "Speed (km/s)"
        )

        axes[0, 0].set_ylabel(
            "Travel time (days)"
        )

        axes[0, 0].grid(True)

        axes[0, 1].plot(
            delta_vs,
            fuel_tonnes
        )

        axes[0, 1].set_title(
            "Ideal Propellant vs Delta-v"
        )

        axes[0, 1].set_xlabel(
            "Delta-v (m/s)"
        )

        axes[0, 1].set_ylabel(
            "Propellant (tonnes)"
        )

        axes[0, 1].grid(True)

        axes[1, 0].plot(
            distances_million,
            delays
        )

        axes[1, 0].set_title(
            "One-way Communication Light Time"
        )

        axes[1, 0].set_xlabel(
            "Earth-Mars distance (million km)"
        )

        axes[1, 0].set_ylabel(
            "Delay (minutes)"
        )

        axes[1, 0].grid(True)

        axes[1, 1].plot(
            days,
            activities
        )

        axes[1, 1].set_title(
            "Uranium-238 Relative Activity"
        )

        axes[1, 1].set_xlabel(
            "Mission time (days)"
        )

        axes[1, 1].set_ylabel(
            "Fraction of initial activity"
        )

        axes[1, 1].grid(True)

        fig.suptitle(
            "Mars Mission Engineering Analysis",
            fontsize=15
        )

        fig.tight_layout()

        plt.show()

    # ------------------------------------------------
    # 11. MISSION REPORT
    # ------------------------------------------------

    def mission_report(self):

        print("\n" + "=" * 58)

        print("                 MISSION REPORT")

        print("=" * 58)

        print("Mission:", self.mission_name)

        print(
            "Current rover location:",
            self.current_location or "Not selected"
        )

        print(
            "Temperature readings:",
            len(self.temperature_readings)
        )

        print(
            "Underground scans:",
            len(self.water_readings)
        )

        print(
            "Soil samples collected:",
            len(self.samples)
        )

        if self.temperature_readings:

            average_temp = (
                sum(self.temperature_readings) /
                len(self.temperature_readings)
            )

            print(
                f"Average simulated temperature: "
                f"{average_temp:.2f} °C"
            )

        if self.samples:

            total_mass = sum(
                sample["mass_g"]
                for sample in self.samples
            )

            print(
                f"Total collected regolith mass: "
                f"{total_mass:.2f} g"
            )

        print(
            "\nData is stored only while this program is running."
        )

        print(
            "All sensor and sample-composition readings "
            "are simulated."
        )

        print("=" * 58)

    # ------------------------------------------------
    # 12. MAIN MENU
    # ------------------------------------------------

    def run(self):

        self.welcome()

        while True:

            print("\n============== MISSION CONTROL ==============")

            print("1.  View Space Mission Analysis")

            print("2.  Travel to a Mars Location")

            print("3.  Measure Martian Temperature")

            print("4.  Search for Underground Water / Ice")

            print("5.  View Published Mars Research")

            print("6.  Collect a Regolith Sample")

            print("7.  Analyse Collected Samples")

            print("8.  Calculate Sample Weight (Mars vs Earth)")

            print("9.  Show Temperature Graph")

            print("10. Show Water Scanner Graph")

            print("11. Show Sample Weight Graph")

            print("12. Show Space Mission Graphs")

            print("13. View Complete Mission Report")

            print("0.  Exit")

            print("=============================================")

            choice = input("Enter your choice: ").strip()

            if choice == "1":

                self.show_space_mission_analysis()

            elif choice == "2":

                self.travel_to_location()

            elif choice == "3":

                self.measure_temperature()

            elif choice == "4":

                self.water_detection()

            elif choice == "5":

                self.show_real_research()

            elif choice == "6":

                self.collect_soil_sample()

            elif choice == "7":

                self.analyse_samples()

            elif choice == "8":

                self.show_sample_weights()

            elif choice == "9":

                self.plot_temperature()

            elif choice == "10":

                self.plot_water()

            elif choice == "11":

                self.plot_weight_comparison()

            elif choice == "12":

                self.plot_mission_analysis()

            elif choice == "13":

                self.mission_report()

            elif choice == "0":

                print(
                    "\nMission ended. "
                    "Thank you for exploring Mars!"
                )

                break

            else:

                print(
                    "Invalid choice. "
                    "Please enter a number from 0 to 13."
                )


# ------------------------------------------------
# 13. START THE PROGRAM
# ------------------------------------------------

if __name__ == "__main__":

    mission = MarsMission()

    mission.run()
