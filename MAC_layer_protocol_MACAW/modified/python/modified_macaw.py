# Modified MACAW Protocol Simulation with Priority and Channel Reservation
# This version adds node priority and channel reservation features.
import random
import time

class ModifiedMACAWNode:
    def __init__(self, name, priority=1):
        self.name = name
        self.priority = priority  # Lower value = higher priority
        self.base_backoff = max(1, 5 - priority)  # Higher priority, shorter backoff
        self.backoff = self.base_backoff
        self.reserved = False
        self.log = []

    def sense_channel(self):
        # Simulate channel sensing (randomly busy or idle)
        return random.choice(['idle', 'busy'])

    def send_rts(self):
        self.log.append(f"{self.name}: Sending RTS...")
        return True

    def receive_cts(self):
        # Simulate CTS reception (randomly success or fail)
        return random.choice([True, False])

    def send_data(self):
        self.log.append(f"{self.name}: Sending DATA...")
        return True

    def receive_ack(self):
        # Simulate ACK reception (randomly success or fail)
        return random.choice([True, False])

    def backoff_wait(self):
        self.log.append(f"{self.name}: Backing off for {self.backoff} seconds...")
        time.sleep(self.backoff)
        self.backoff = min(self.backoff * 2, 16)

    def reset_backoff(self):
        self.backoff = self.base_backoff

    def reserve_channel(self):
        self.reserved = True
        self.log.append(f"{self.name}: Channel reserved for next transmission!")

    def release_channel(self):
        self.reserved = False
        self.log.append(f"{self.name}: Channel released.")

    def transmit(self, packets=3):
        sent = 0
        while sent < packets:
            if self.reserved:
                self.log.append(f"{self.name}: Using reserved channel.")
                if self.send_data() and self.receive_ack():
                    self.log.append(f"{self.name}: Reserved transmission successful!\n")
                    sent += 1
                    continue
                else:
                    self.log.append(f"{self.name}: Reserved transmission failed.")
                    self.release_channel()
            channel = self.sense_channel()
            self.log.append(f"{self.name}: Channel is {channel}")
            if channel == 'idle':
                if self.send_rts():
                    if self.receive_cts():
                        if self.send_data():
                            if self.receive_ack():
                                self.log.append(f"{self.name}: Transmission successful!\n")
                                self.reserve_channel()  # Reserve channel for next packet
                                sent += 1
                                self.reset_backoff()
                            else:
                                self.log.append(f"{self.name}: No ACK received.")
                                self.backoff_wait()
                                self.release_channel()
                        else:
                            self.log.append(f"{self.name}: DATA not sent.")
                            self.backoff_wait()
                            self.release_channel()
                    else:
                        self.log.append(f"{self.name}: No CTS received.")
                        self.backoff_wait()
                        self.release_channel()
                else:
                    self.log.append(f"{self.name}: RTS not sent.")
                    self.backoff_wait()
                    self.release_channel()
            else:
                self.log.append(f"{self.name}: Channel busy.")
                self.backoff_wait()
                self.release_channel()
        self.save_log()

    def save_log(self):
        with open(f"{self.name}_modified_macaw_log.txt", "w") as f:
            for entry in self.log:
                f.write(entry + "\n")

# Example usage
if __name__ == "__main__":
    node_high = ModifiedMACAWNode("NodeHigh", priority=3)
    node_low = ModifiedMACAWNode("NodeLow", priority=1)
    node_high.transmit(packets=2)
    node_low.transmit(packets=2)
    print("Simulation complete. Logs saved.")
