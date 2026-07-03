from abc import ABC, abstractmethod


class PhysicsConstraintError(Exception):
    # I use this when the train gets too heavy to move safely
    pass


class RollingStock(ABC):
    def __init__(self, id_str, weight):
        self.id_str = id_str
        self.weight = float(weight)

    @property
    @abstractmethod
    def effective_weight(self):
        pass


class Locomotive(RollingStock):
    def __init__(self, id_str, weight, pull_capacity, fuel_rate):
        super().__init__(id_str, weight)
        self.pull_capacity = float(pull_capacity)
        self.fuel_rate = float(fuel_rate)

    @property
    def effective_weight(self):
        return self.weight


class FreightCar(RollingStock):
    def __init__(self, id_str, empty_weight, cargo_weight, destination):
        super().__init__(id_str, empty_weight)
        self.cargo_weight = float(cargo_weight)
        self.destination = destination

    @property
    def total_weight(self):
        # This is the real weight the train has to pull for this car
        return self.weight + self.cargo_weight

    @property
    def effective_weight(self):
        return self.total_weight


class Train:
    def __init__(self):
        self.stocks = []

    def couple(self, stock):
        self.stocks.append(stock)

    def uncouple(self, stock_id):
        for stock in self.stocks:
            if stock.id_str == stock_id:
                self.stocks.remove(stock)
                return stock

        return None

    def get_total_weight(self):
        return sum(stock.effective_weight for stock in self.stocks)

    def get_total_pull(self):
        return sum(
            stock.pull_capacity
            for stock in self.stocks
            if isinstance(stock, Locomotive)
        )

    def get_average_fuel_rate(self):
        fuel_rates = [
            stock.fuel_rate
            for stock in self.stocks
            if isinstance(stock, Locomotive)
        ]

        if not fuel_rates:
            return 0.0

        return sum(fuel_rates) / len(fuel_rates)

    def validate_physics(self):
        if self.get_total_weight() > self.get_total_pull():
            raise PhysicsConstraintError(
                "Train weight exceeds locomotive pull capacity."
            )


class RailwayNetwork:
    def __init__(self):
        self.links = {}

    def add_link(self, station_a, station_b, distance):
        self.links.setdefault(station_a, {})
        self.links.setdefault(station_b, {})

        self.links[station_a][station_b] = float(distance)
        self.links[station_b][station_a] = float(distance)

    def get_distance(self, station_a, station_b):
        try:
            return self.links[station_a][station_b]

        except KeyError as error:
            raise ValueError(
                f"No railway link exists between {station_a} and {station_b}."
            ) from error


def uncouple_delivered_cars(train, station_name):
    done_ids = [
        stock.id_str
        for stock in train.stocks
        if isinstance(stock, FreightCar)
        and stock.destination == station_name
    ]

    for stock_id in done_ids:
        train.uncouple(stock_id)


def run_delivery_schedule(train, network, route_list):
    total_fuel = 0.0

    # If no route is given, there is nothing to simulate
    if not route_list:
        return total_fuel

    for i in range(len(route_list) - 1):
        current_station = route_list[i]
        next_station = route_list[i + 1]

        uncouple_delivered_cars(train, current_station)

        train.validate_physics()

        distance = network.get_distance(current_station, next_station)

        fuel_used = (
            train.get_total_weight()
            * distance
            * train.get_average_fuel_rate()
        )

        total_fuel += fuel_used

    uncouple_delivered_cars(train, route_list[-1])

    return total_fuel


def main():
    network = RailwayNetwork()

    link_count = int(input("Enter number of railway links: "))

    for i in range(link_count):
        print(f"\nLink {i + 1}:")

        station_a = input("Enter first station: ")
        station_b = input("Enter second station: ")
        distance = float(input("Enter distance between them: "))

        network.add_link(station_a, station_b, distance)

    train = Train()

    loco_count = int(input("\nEnter number of locomotives: "))

    for i in range(loco_count):
        print(f"\nLocomotive {i + 1}:")

        locomotive = Locomotive(
            input("ID: "),
            float(input("Weight: ")),
            float(input("Pull Capacity: ")),
            float(input("Fuel Rate: ")),
        )

        train.couple(locomotive)

    car_count = int(input("\nEnter number of freight cars: "))

    for i in range(car_count):
        print(f"\nFreight Car {i + 1}:")

        freight_car = FreightCar(
            input("ID: "),
            float(input("Empty Weight: ")),
            float(input("Cargo Weight: ")),
            input("Destination Station: "),
        )

        train.couple(freight_car)

    route_input = input(
        "\nEnter route stations in order separated by commas: "
    )

    route_list = [
        station.strip()
        for station in route_input.split(",")
        if station.strip()
    ]

    try:
        total_fuel = run_delivery_schedule(
            train,
            network,
            route_list,
        )

        print("\nTotal Fuel Consumed:", total_fuel)

    except (PhysicsConstraintError, ValueError) as error:
        print(f"\nError: {error}")


if __name__ == "__main__":
    main()
