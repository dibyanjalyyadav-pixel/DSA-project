from collections import deque

class AirlineReservationSystem:
    def __init__(self):
        self.available_flights = ["AI101", "BA202", "DL303", "UA404"]
        self.passenger_bookings = {}
        self.boarding_queue = deque()
        self.next_passenger_id = 1

    def show_flights(self):
        print("Available Flights:")
        for flight in self.available_flights:
            print(f" - {flight}")

    def book_flight(self):
        name = input("Enter passenger name: ").strip()
        self.show_flights()
        flight = input("Enter flight number to book: ").strip().upper()

        if flight not in self.available_flights:
            print("Invalid flight number. Booking failed.")
            return

        passenger_id = self.next_passenger_id
        self.next_passenger_id += 1

        self.passenger_bookings[passenger_id] = {
            "name": name,
            "flight": flight
        }
        self.boarding_queue.append(passenger_id)
        print(f"Booking successful! Passenger ID: {passenger_id}, Name: {name}, Flight: {flight}")

    def show_boarding_queue(self):
        if not self.boarding_queue:
            print("No passengers in boarding queue.")
            return
        print("Boarding Sequence:")
        for pid in self.boarding_queue:
            info = self.passenger_bookings[pid]
            print(f"Passenger ID: {pid}, Name: {info['name']}, Flight: {info['flight']}")

    def board_next_passenger(self):
        if not self.boarding_queue:
            print("No passengers to board.")
            return
        passenger_id = self.boarding_queue.popleft()
        info = self.passenger_bookings[passenger_id]
        print(f"Boarding passenger {info['name']} (ID: {passenger_id}) for flight {info['flight']}.")

    def run(self):
        while True:
            print("\nAirline Reservation System Menu:")
            print("1. Show available flights")
            print("2. Book a flight")
            print("3. Show boarding queue")
            print("4. Board next passenger")
            print("5. Exit")

            choice = input("Enter your choice (1-5): ").strip()
            if choice == "1":
                self.show_flights()
            elif choice == "2":
                self.book_flight()
            elif choice == "3":
                self.show_boarding_queue()
            elif choice == "4":
                self.board_next_passenger()
            elif choice == "5":
                print("Exiting system. Goodbye!")
                break
            else:
                print("Invalid choice. Please try again.")

if __name__ == "__main__":
    system = AirlineReservationSystem()
    system.run()
