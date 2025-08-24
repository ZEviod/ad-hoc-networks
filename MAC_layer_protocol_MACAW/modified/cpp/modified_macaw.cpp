// Modified MACAW Protocol Simulation in C++
// Features: Node priority, channel reservation, and action logging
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

class ModifiedMACAWNode {
public:
    ModifiedMACAWNode(const std::string& name, int priority = 1)
        : name(name), priority(priority), reserved(false) {
        base_backoff = std::max(1, 5 - priority); // Higher priority, shorter backoff
        backoff = base_backoff;
    }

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
        backoff = base_backoff;
    }

    void reserve_channel() {
        reserved = true;
        log.push_back(name + ": Channel reserved for next transmission!");
    }

    void release_channel() {
        reserved = false;
        log.push_back(name + ": Channel released.");
    }

    void transmit(int packets = 3) {
        int sent = 0;
        while (sent < packets) {
            if (reserved) {
                log.push_back(name + ": Using reserved channel.");
                if (send_data() && receive_ack()) {
                    log.push_back(name + ": Reserved transmission successful!\n");
                    sent++;
                    continue;
                } else {
                    log.push_back(name + ": Reserved transmission failed.");
                    release_channel();
                }
            }
            std::string channel = sense_channel();
            log.push_back(name + ": Channel is " + channel);
            if (channel == "idle") {
                if (send_rts()) {
                    if (receive_cts()) {
                        if (send_data()) {
                            if (receive_ack()) {
                                log.push_back(name + ": Transmission successful!\n");
                                reserve_channel();
                                sent++;
                                reset_backoff();
                            } else {
                                log.push_back(name + ": No ACK received.");
                                backoff_wait();
                                release_channel();
                            }
                        } else {
                            log.push_back(name + ": DATA not sent.");
                            backoff_wait();
                            release_channel();
                        }
                    } else {
                        log.push_back(name + ": No CTS received.");
                        backoff_wait();
                        release_channel();
                    }
                } else {
                    log.push_back(name + ": RTS not sent.");
                    backoff_wait();
                    release_channel();
                }
            } else {
                log.push_back(name + ": Channel busy.");
                backoff_wait();
                release_channel();
            }
        }
        save_log();
    }

    void save_log() {
        std::ofstream file(name + "_modified_macaw_log.txt");
        for (const auto& entry : log) {
            file << entry << std::endl;
        }
        file.close();
    }

private:
    std::string name;
    int priority;
    int base_backoff;
    int backoff;
    bool reserved;
    std::vector<std::string> log;
};

int main() {
    srand((unsigned)time(0));
    ModifiedMACAWNode node_high("NodeHigh", 3);
    ModifiedMACAWNode node_low("NodeLow", 1);
    node_high.transmit(2);
    node_low.transmit(2);
    std::cout << "Simulation complete. Logs saved." << std::endl;
    return 0;
}
