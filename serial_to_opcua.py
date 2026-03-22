import serial
from opcua import Server
import time

# Configuration
COM_PORT = 'COM3'
BAUD_RATE = 9600
OPC_SERVER_URL = 'opc.tcp://localhost:4840'

# Set up serial port
ser = serial.Serial(COM_PORT, BAUD_RATE)
ser.flushInput()

# Set up OPC UA server
server = Server()
server.set_endpoint(OPC_SERVER_URL)

# Setup a node (variable) for OPC UA
my_var = server.nodes.objects.add_variable('urn:example:serialData', 'SerialData', 0)
my_var.set_writable()

# Start the server
server.start()
print('OPC UA Server started at {}'.format(OPC_SERVER_URL))

try:
    while True:
        if ser.in_waiting > 0:
            data = ser.readline().decode('utf-8').rstrip()  # Read data from the serial port
            print('Received from serial:', data)
            my_var.set_value(data)  # Update OPC UA variable with the received data
        time.sleep(1)
except KeyboardInterrupt:
    print('Server stopped')
finally:
    server.stop()  # Stop the server on exit
    ser.close()  # Close the serial port
