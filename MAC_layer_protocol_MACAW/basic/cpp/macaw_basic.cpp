// Basic MACAW Protocol Simulation in C++
#include <iostream>
#include <fstream>
#include <string>
#include <vector>
#include <thread>
#include <chrono>
#include <cstdlib>

#ifdef _WIN32
#include <windows.h>
#endif

using namespace std;
using namespace std::chrono;

class MACAWNode {
public:
    MACAWNode(const std::string& name) : name(name), backoff(1) {}

    std::string sense_channel() {
        return (rand() % 2 == 0) ? "idle" : "busy";
    }

    bool send_rts() {
        log.push_back(name + ": Sending RTS...");
        return true;
    }

    bool receive_cts() {
        return (rand() % 2 == 0);
    }

    bool send_data() {
        log.push_back(name + ": Sending DATA...");
        return true;
    }

    bool receive_ack() {
        return (rand() % 2 == 0);
    }

    void backoff_wait() {
        log.push_back(name + ": Backing off for " + std::to_string(backoff) + " seconds...");
    #ifdef _WIN32
    Sleep(backoff * 1000);
    #else
    std::this_thread::sleep_for(std::chrono::seconds(backoff));
    #endif
        backoff = std::min(backoff * 2, 16);
    }

    void reset_backoff() {
        backoff = 1;
    }

    void transmit() {
        while (true) {
            std::string channel = sense_channel();
            log.push_back(name + ": Channel is " + channel);
            if (channel == "idle") {
                if (send_rts()) {
                    if (receive_cts()) {
                        if (send_data()) {
                            if (receive_ack()) {
                                log.push_back(name + ": Transmission successful!\n");
                                reset_backoff();
                                break;
                            } else {
                                log.push_back(name + ": No ACK received.");
                                backoff_wait();
                            }
                        } else {
                            log.push_back(name + ": DATA not sent.");
                            backoff_wait();
                        }
                    } else {
                        log.push_back(name + ": No CTS received.");
                        backoff_wait();
                    }
                } else {
                    log.push_back(name + ": RTS not sent.");
                    backoff_wait();
                }
            } else {
                log.push_back(name + ": Channel busy.");
                backoff_wait();
            }
        }
        save_log();
    }

    void save_log() {
        std::ofstream file(name + "_macaw_log.txt");
        for (const auto& entry : log) {
            file << entry << std::endl;
        }
        file.close();
    }

private:
    std::string name;
    int backoff;
    std::vector<std::string> log;
};

int main() {
    srand((unsigned)time(0));
    MACAWNode node("NodeA");
    node.transmit();
    std::cout << "Basic MACAW simulation complete. Log saved." << std::endl;
    return 0;
}
