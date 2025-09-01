# Modified DSR algorithm with optimisations
"""
Optimised DSR Algorithm Simulation
- Route caching
- Intermediate node reply
- Local repair on link break
"""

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
    print("--- Optimised DSR ---")
    optimised = OptimisedDSR()
    optimised.discover_route('A', 'C')
    optimised.send_data('A', 'C', 'OptimisedData')
    optimised.handle_link_break('A', 'C')
    optimised.send_data('A', 'C', 'AfterRepair')

if __name__ == "__main__":
    main()
