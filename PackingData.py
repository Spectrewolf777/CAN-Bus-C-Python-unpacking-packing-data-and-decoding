import cantools
import can

db = cantools.database.load_file('MockDbase.dbc')

# bus information 
bus = can.interface.Bus(bustype='socketcan', channel='vcan0')

print("Connecting")

while True:
    # raw message from bus
    message = bus.recv() 
    
    # make sure DBC has definition for data
    if message.arbitration_id in [msg.frame_id for msg in db.messages]:
        
        # decode data
        decoded_data = db.decode_message(message.arbitration_id, message.data)
        
        # message name 
        msg_name = db.get_message_by_frame_id(message.arbitration_id).name
        
        print(f"Received {msg_name}: {decoded_data}")
        