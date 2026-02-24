import serial
text = "b'MID001,OK,080927.000,191217,33.320470,-111.815722,372.8,0.11,112.13;\r\n'";
ser = serial.Serial("COM2", 9600)
ser.write(text.encode())
