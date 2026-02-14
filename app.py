from signals.city_signal import CitySignal
from signals.highway_signal import HighwaySignal
from controller.controller import SignalController
from app_logger import logger


"""
Main module to simulate traffic signal operations
for city and highway environments.
"""


logger.info("Traffic Simulation Started")

controller: SignalController = SignalController()

city_vehicle = int(input("Enter the number of vehicle for the City: "))
highway_vehicle = int(input("Enter the number of vehicle for the Highway: "))

citySignal: CitySignal = CitySignal(city_vehicle)
highwaySignal: HighwaySignal = HighwaySignal(highway_vehicle)

controller.operate(citySignal)
controller.operate(highwaySignal)

logger.info("Simulation Completed")