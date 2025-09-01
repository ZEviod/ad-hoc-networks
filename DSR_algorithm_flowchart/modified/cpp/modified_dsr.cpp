#include <iostream>
#include <vector>
#include <string>

// Optimised DSR Simulation
void optimisedDSR(const std::string& src, const std::string& dst, const std::string& data, bool linkBreak) {
    static std::vector<std::string> routeCache;
    if (!routeCache.empty()) {
        std::cout << "Optimised: Using cached route ";
        for (const auto& node : routeCache) std::cout << node << (node == dst ? "\n" : " -> ");
    } else {
        if (src == "A" && dst == "C") {
            std::cout << "Optimised: Intermediate node B replies with route A->B->C\n";
            routeCache = {src, "B", dst};
        } else {
            std::cout << "Optimised: Discovering route from " << src << " to " << dst << std::endl;
            routeCache = {src, "X", dst};
        }
    }
    std::cout << "Optimised: Sending '" << data << "' via ";
    for (const auto& node : routeCache) std::cout << node << (node == dst ? "\n" : " -> ");
    if (linkBreak) {
        std::cout << "Optimised: Link break detected for route " << src << "->" << dst << ". Attempting local repair...\n";
        routeCache = {src, "RepairNode", dst};
        std::cout << "Optimised: Route repaired: ";
        for (const auto& node : routeCache) std::cout << node << (node == dst ? "\n" : " -> ");
    }
}

int main() {
    std::cout << "--- Optimised DSR ---\n";
    optimisedDSR("A", "C", "OptimisedData", false);
    optimisedDSR("A", "C", "AfterRepair", true);
    return 0;
}