"""
DSR Algorithm Simulations
- Simple: Basic route discovery and data transmission
- Detailed: Includes route cache and error handling
- Optimised: Adds local repair and intermediate node reply
"""

# Simple DSR Simulation
class SimpleDSR:
    def __init__(self):
        self.route = None
    def discover_route(self, src, dst):
        print(f"Simple: Discovering route from {src} to {dst}")
        self.route = [src, dst]
    def send_data(self, data):
        if self.route:
            print(f"Simple: Sending '{data}' via {self.route}")
        else:
            print("Simple: No route available")

# Detailed DSR Simulation
class DetailedDSR:
    def __init__(self):
        self.route_cache = {}
    def discover_route(self, src, dst):
        if (src, dst) in self.route_cache:
            print(f"Detailed: Using cached route {self.route_cache[(src, dst)]}")
        else:
            print(f"Detailed: Discovering route from {src} to {dst}")
            route = [src, 'NodeX', dst]
            self.route_cache[(src, dst)] = route
    def send_data(self, src, dst, data):
        route = self.route_cache.get((src, dst))
        if route:
            print(f"Detailed: Sending '{data}' via {route}")
        else:
            print("Detailed: No route available")
    def handle_link_break(self, src, dst):
        print(f"Detailed: Link break detected for route {src}->{dst}. Removing from cache.")
        self.route_cache.pop((src, dst), None)

# Optimised DSR Simulation
class OptimisedDSR:
    def __init__(self):
        self.route_cache = {}
    def discover_route(self, src, dst):
        if (src, dst) in self.route_cache:
            print(f"Optimised: Using cached route {self.route_cache[(src, dst)]}")
            return self.route_cache[(src, dst)]
        # Simulate intermediate node reply
        if src == 'A' and dst == 'C':
            print("Optimised: Intermediate node B replies with route A->B->C")
            route = [src, 'B', dst]
        else:
            print(f"Optimised: Discovering route from {src} to {dst}")
            route = [src, 'X', dst]
        self.route_cache[(src, dst)] = route
        return route
    def send_data(self, src, dst, data):
        route = self.route_cache.get((src, dst))
        if route:
            print(f"Optimised: Sending '{data}' via {route}")
        else:
            print("Optimised: No route available")
    def handle_link_break(self, src, dst):
        print(f"Optimised: Link break detected for route {src}->{dst}. Attempting local repair...")
        # Simulate local repair
        repaired_route = [src, 'RepairNode', dst]
        self.route_cache[(src, dst)] = repaired_route
        print(f"Optimised: Route repaired: {repaired_route}")

def main():
    print("--- Simple DSR ---")
    simple = SimpleDSR()
    simple.discover_route('A', 'B')
    simple.send_data('Hello')

    print("\n--- Detailed DSR ---")
    detailed = DetailedDSR()
    detailed.discover_route('A', 'C')
    detailed.send_data('A', 'C', 'Data1')
    detailed.handle_link_break('A', 'C')
    detailed.send_data('A', 'C', 'Data2')

    print("\n--- Optimised DSR ---")
    optimised = OptimisedDSR()
    optimised.discover_route('A', 'C')
    optimised.send_data('A', 'C', 'OptimisedData')
    optimised.handle_link_break('A', 'C')
    optimised.send_data('A', 'C', 'AfterRepair')

if __name__ == "__main__":
    main()
