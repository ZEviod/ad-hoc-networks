# Simple MACAW Protocol Simulation in Python
import random
import time

class MACAWNode:
    def __init__(self, name):
        self.name = name
        self.backoff = 1

    def sense_channel(self):
        # Simulate channel sensing (randomly busy or idle)
        return random.choice(['idle', 'busy'])

    def send_rts(self):
        print(f"{self.name}: Sending RTS...")
        return True

    def receive_cts(self):
        # Simulate CTS reception (randomly success or fail)
        return random.choice([True, False])

    def send_data(self):
        print(f"{self.name}: Sending DATA...")
        return True

    def receive_ack(self):
        # Simulate ACK reception (randomly success or fail)
        return random.choice([True, False])

    def backoff_wait(self):
        print(f"{self.name}: Backing off for {self.backoff} seconds...")
        time.sleep(self.backoff)
        self.backoff = min(self.backoff * 2, 16)  # Exponential backoff

    def reset_backoff(self):
        self.backoff = 1

    def transmit(self):
        while True:
            channel = self.sense_channel()
            print(f"{self.name}: Channel is {channel}")
            if channel == 'idle':
                if self.send_rts():
                    if self.receive_cts():
                        if self.send_data():
                            if self.receive_ack():
                                print(f"{self.name}: Transmission successful!\n")
                                self.reset_backoff()
                                break
                            else:
                                print(f"{self.name}: No ACK received.")
                                self.backoff_wait()
                        else:
                            print(f"{self.name}: DATA not sent.")
                            self.backoff_wait()
                    else:
                        print(f"{self.name}: No CTS received.")
                        self.backoff_wait()
                else:
                    print(f"{self.name}: RTS not sent.")
                    self.backoff_wait()
            else:
                print(f"{self.name}: Channel busy.")
                self.backoff_wait()

# Example usage
if __name__ == "__main__":
    node = MACAWNode("NodeA")
    node.transmit()
