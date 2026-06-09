import serial
import psutil
import time

arduino = serial.Serial('COM3', 9600)  # Change COM port
time.sleep(2)

while True:
    cpu = psutil.cpu_percent()
    disk = psutil.disk_usage('/').percent
    net = psutil.net_io_counters().bytes_sent + psutil.net_io_counters().bytes_recv

    data = f"CPU:{cpu},DISK:{disk},NET:{net}\n"
    arduino.write(data.encode())

    time.sleep(2)