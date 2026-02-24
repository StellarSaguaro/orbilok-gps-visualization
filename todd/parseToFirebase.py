import datetime
import serial
from firebase import firebase

def writeFirebase(writeData):
    snapshot = firebase.post('/active-drones', writeData)
    print(snapshot['name'])

if __name__ == '__main__':
    SECRET = 'JCxpPoZU8GnxQablhHoRAIacR4uJ8MAsSKih5X1V'
    DSN = 'https://orbilok-dev.firebaseio.com/'
    EMAIL = 'aaa@aaa.aaa'
    authentication = firebase.FirebaseAuthentication(SECRET, EMAIL, True, True)
    firebase = firebase.FirebaseApplication(DSN, authentication)
    ser = serial.Serial("COM3", 9600)

    data = {
        'name': 'Ozgur Vatansever',
        'age': 26,
        'created_at': datetime.datetime.now()
    }

    gps_data = {
        'ID': '',
        'VALID': '',
        'UTC_TIME': '',
        'UTC_DATE': '',
        'lat': '',
        'lng': '',
        'alt': '',
        'speed': '',
        'heading': ''
    }

    print(type(gps_data))

    gps_raw = '';
    while 1:
        char = ser.read().decode("utf-8")

        if char != '\n':
            gps_raw += char
        else:
            gps_split = gps_raw.split(',')
            gps_data['ID'] = gps_split[0]
            gps_data['VALID'] = gps_split[1]
            gps_data['UTC_TIME'] = gps_split[2]
            gps_data['UTC_DATE'] = gps_split[3]
            gps_data['lat'] = gps_split[4]
            gps_data['lng'] = gps_split[5]
            gps_data['alt'] = gps_split[6]
            gps_data['speed'] = gps_split[7]
            gps_data['heading'] = gps_split[8]
            writeFirebase(gps_data);
            gps_raw = '';


    #writeFirebase(data);

# def callback_get(response):
#     with open('/dev/null', 'w') as f:
#         f.write(response)
# firebase.get_async('/users', snapshot['name'], callback = callback_get)
