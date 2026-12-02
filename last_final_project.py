import network
import socket
import machine
import ujson
import time
from machine import Pin
import _thread
from machine import Pin
from keypad import Keypad
from time import sleep
import esp32



# Set up LED on GPIO 25

button_reset = Pin(3, Pin.IN)
kundi = Pin(36, machine.Pin.IN,Pin.PULL_DOWN)
pir_sensor = Pin(13, Pin.IN)
gas_sensor = Pin(34, Pin.IN)
bell = Pin(3, Pin.OUT)
indoor_button = Pin(12,Pin.IN)
solonoid = Pin(15, Pin.OUT)
reset_led=Pin(2,Pin.OUT)

#pin 32 33 25  26 27 14 gpio are password status led -





ed_s1 = Pin(32, Pin.OUT)
led_s2 = Pin(33, Pin.OUT)
led_s3 = Pin(25, Pin.OUT)
led_s4 = Pin(26, Pin.OUT)
led_s5 = Pin(27, Pin.OUT)
led_s6 = Pin(14, Pin.OUT)





def deep_sleep_with_wakeup(wake_pin):
    # Configure the wake-up pin as an input with a pull-up resistor
    pin = machine.Pin(wake_pin, machine.Pin.IN)
    
    # Set the wake-up trigger using esp32 module
    esp32.wake_on_ext0(wake_pin  , esp32.WAKEUP_ANY_HIGH) # Wake on HIGH signal (button press)
    
    print("Going to deep sleep...")
    time.sleep(1)
    machine.deepsleep()






def lock_on():
    solonoid.on()
    time.sleep(1)
    solonoid.off()
    
    
if indoor_button.value()==1:
    lock_on()

def beep():
    bell.on()
    time.sleep(0.1)
    bell.off()
    

def led_control(pin, state):
    led_s = Pin(pin, Pin.OUT)
    if state == "on":
        led_s.on()
    if state=="0ff":
        led_s.off()

    else:
        return 0
    




#column_pins = [Pin(2), Pin(4), Pin(16), Pin(17)]
led_entry = Pin(14, Pin.OUT)
# Define GPIO pins for columns
#row_pins = [Pin(5), Pin(18), Pin(19), Pin(21)]

column_pins = [Pin(2, Pin.OUT), Pin(4, Pin.OUT), Pin(16, Pin.OUT), Pin(17, Pin.OUT)]
row_pins = [Pin(5, Pin.IN, Pin.PULL_UP), Pin(18, Pin.IN, Pin.PULL_UP), Pin(19, Pin.IN, Pin.PULL_UP), Pin(21, Pin.IN, Pin.PULL_UP)]



# Define keypad layout
keys = [['1', '4', '7', '*'],
        ['2', '5', '8', '0'],
        ['3', '6', '9', '#'],
        ['A', 'B', 'C', 'D']]
# Initialize keypad
keypad = Keypad(row_pins, column_pins, keys)


import ujson

SETTINGS_FILE = "settings.json"  # Default file name

def append_to_settings(key, value):
    try:
        # Open the file in read mode if it exists, otherwise create an empty dictionary
        try:
            with open(SETTINGS_FILE, 'r') as f:
                settings = ujson.load(f)
        except (OSError, ValueError):
            settings = {}
        
        # Add the new key-value pair
        settings[key] = value
        
        # Save the updated settings back to the file
        with open(SETTINGS_FILE, 'w') as f:
            ujson.dump(settings, f)
        
        print(f"Key '{key}' with value '{value}' added to {SETTINGS_FILE}")
    
    except Exception as e:
        print(f"Error appending to settings file: {e}")


default_settings = {
    "wifi_ssid": "HOme_sweet_home",
    "wifi_password": "123456789",
    "admin_username": "admin",
    "admin_password": "admin",
    "lock"          : "12345"}

def save_settings(settings, filename=SETTINGS_FILE):
    """Saves dictionary to a JSON file."""
    try:
        with open(filename, "w") as f:
            ujson.dump(settings, f)
        print("Settings saved successfully.")
    except Exception as e:
        print("Error saving settings:", e)

#save_settings(default_settings, filename=SETTINGS_FILE)


 
# Default settings

led_pins = [ 32, 33, 25, 26, 27, 14]
leds = [machine.Pin(pin, machine.Pin.OUT) for pin in led_pins]

def blink_all(delay=0.5, cycles=2):
    for _ in range(cycles):
        for led in leds:
            led.value(1)  # Turn on
        time.sleep(delay)
        for led in leds:
            led.value(0)  # Turnsolonoid off
        time.sleep(delay)


def chase_effect(delay=0.1):
    for _ in range(1):  # Repeat effect 3 times
        for led in leds:
            led.value(1)
            time.sleep(delay)
            led.value(0)
def password_detect(keypad, correct_password, led_entry, entered_password):
    sleep(0.005)
    key_pressed = keypad.read_keypad()  # Read key press
    mac_check(ap)
    print(len(entered_password))
    no_pass = len(entered_password)
    
   
    if pir_sensor.value()==1 :
        
        
        if indoor_button.value()==1:
            lock_on()
        pass
         
          
    
     
    else:
        if indoor_button.value()==1:
            lock_on()
        
        deep_sleep_with_wakeup(13) 

    if button_reset.value()==1 :
        save_settings(default_settings, filename=SETTINGS_FILE)
        reset_led.on()
        time.sleep(1)
        reset_led.off()
        time.sleep(1)
        reset_led.on()
        time.sleep(1)
        reset_led.off()
  
    
    if no_pass<6:
        led_control(led_pins[int(no_pass)], "on")
    
    
            
    
    
    if key_pressed:
        print("Key pressed:", key_pressed)
        beep()
        
        
        
        

        # Handle special keys
        if key_pressed == "C":
            print("Password entry cleared.")
            chase_effect()
            for led in leds:
                led.value(0)  # Set to 0 to turn off
         
            
            return ""  # Clear the entered password
            
        
     
        
        elif key_pressed == "B":
            beep()
      
        
        
        elif key_pressed == "A" or len(entered_password) == 6:
            # Check the entered password
            if entered_password == correct_password:
                
                
                
                
                
                
                
                lock_on()
                beep()
                blink_all()
                    
                
                
                    
                    
                    
                    
                
                
                
                
                for led in leds:
                    led.value(0)  # Set to 0 to turn off
         
               
            
                
                print("Password correct! Access granted.")
                
                
                # Add any action for correct password here
            else:
                print("Incorrect password! Try again.")
                for led in leds:
                    led.value(0)  # Set to 0 to turn off
         
              
            
           
            return ""  # Reset the entered password after checking
        else:
            # Append the pressed key to the entered password
            entered_password += key_pressed
            print("Current password entry:", entered_password)
    
    sleep(0.15)  # Debounce delay
    
    return entered_password


# Example usage
def read_lock():
    try:
        with open(SETTINGS_FILE, "r") as f:
            settings = ujson.load(f)
            #lock_pass = settings["lock"]
            return settings["lock"]
    except OSError:
        print("Error: Could not read settings file.")
        return None

correct_password = read_lock()
entered_password = ""

print("theis is correct password")
print(correct_password)
def password_access():
    entered_password = ""
    while True:
        
        entered_password = password_detect(keypad, correct_password, led_entry, entered_password)
  




SETTINGS_FILE = "settings.json"







def read_wifi_settings(settings_file=SETTINGS_FILE):
    try:
        with open(settings_file, "r") as file:
            settings = ujson.load(file)  # Load the JSON file
            return settings
    except OSError:
        print(f"Error: Unable to open {settings_file}")
        return {}  # Return an empty dictionary if the file doesn't exist
    except ValueError:
        print(f"Error: Invalid JSON format in {settings_file}")
        return {}  # Return an empty dictionary if there's a parsing er
# Set up Access Point
ap = network.WLAN(network.AP_IF)
ap.active(True)

credential = read_wifi_settings(settings_file=SETTINGS_FILE)

ap.config(ssid=credential["wifi_ssid"],authmode=network.AUTH_WPA_WPA2_PSK, password=credential["wifi_password"])
print('Access Point Created, IP:', ap.ifconfig()[0])

# File to store MAC addresses
MAC_FILE = 'mac_addresses.json'
MAC_FILE_LIST ='mac_addresses_list.json'
# Load existing MAC addresses (or create an empty list if the file doesn't exist)
try:
    with open(MAC_FILE_LIST, 'r') as f:
        mac_addresses = ujson.load(f)
except OSError:
    mac_addresses = []

# Function to save MAC addresses to the file
def save_mac_address(mac_address):
    try:
        # Try to read the existing MAC addresses from the file
        with open(MAC_FILE_LIST, 'r') as f:
            mac_addresses = ujson.load(f)  # Load the list of MAC addresses
    except (OSError, ValueError):  # Handle file errors or invalid JSON
        # If file does not exist or JSON is invalid, create an empty list
        mac_addresses = []

    # Append the new MAC address to the list
    mac_addresses.append(mac_address)

    # Save the updated list back to the file
    with open(MAC_FILE_LIST, 'w') as f:
        ujson.dump(mac_addresses, f)


def remove_mac_address(target_mac):
    mac_list = load_mac_addresses()
    
    if target_mac in mac_list:
        mac_list.remove(target_mac)
        save_mac_addresses(mac_list)
        print(f"MAC address {target_mac} removed successfully.")
    else:
        print(f"MAC address {target_mac} not found.")


# Function to add a new MAC address
def show_mac_addresses():
    try:
        # Open and read the MAC addresses from the file
        with open(MAC_FILE_LIST, 'r') as f:
            mac_addresses = ujson.load(f)
        
        # If there are MAC addresses, return them as a formatted string
        if mac_addresses:
            return "\n".join(mac_addresses)  # Join the addresses with a newline
        else:
            return "No MAC addresses stored."  # If the list is empty
        
    except (OSError, ValueError):
        # If file doesn't exist or JSON is invalid, return an empty list message
        return "No MAC addresses stored."




def save_mac_addresses(mac_addresses):
    with open(MAC_FILE_LIST, 'w') as f:
        ujson.dump(mac_addresses, f)

def delete_all_mac_addresses():
    global mac_addresses
    mac_addresses = []  # Clear the list of MAC addresses
    
    # Save the empty list to the file
    save_mac_addresses(mac_addresses)
    
    print("All MAC addresses have been deleted.")

# Function to remove a MAC address
def remove_mac_address(target_mac):
    try:
        with open(MAC_FILE_LIST, 'r') as f:
            mac_list = ujson.load(f)
    except (OSError, ValueError):
        print("Error loading MAC address file or file is empty.")
        return
    
    if target_mac in mac_list:
        mac_list.remove(target_mac)
        with open(MAC_FILE_LIST, 'w') as f:
            ujson.dump(mac_list, f)
        print(f"MAC address {target_mac} deleted successfully.")
    else:
        print(f"MAC address {target_mac} not found.")



# Function to display all stored MAC addressesdef show_mac_addresses():
    try:
        # Open and read the MAC addresses from the file
        with open(MAC_FILE_LIST, 'r') as f:
            mac_addresses = ujson.load(f)
        
        # If there are MAC addresses, return them as a formatted string
        if mac_addresses:
            return "\n".join(mac_addresses)  # Join the addresses with a newline
        else:
            return "No MAC addresses stored."  # If the list is empty
        
    except (OSError, ValueError):
        # If file doesn't exist or JSON is invalid, return an empty list message
        return "No MAC addresses stored."
#File to store settings




# Load or create settings
try:
    with open(SETTINGS_FILE, "r") as f:
        settings = ujson.load(f)
except OSError:
    settings = default_settings
    with open(SETTINGS_FILE, "w") as f:
        ujson.dump(settings, f)

# HTML Content for login page
login_page = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Smart Door Lock - Admin Login</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background-color: #f0f8ff;
            color: #333;
            margin: 0;
            padding: 0;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
        }
        .container {
            background: #fff;
            padding: 2rem;
            border-radius: 10px;
            box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);
            text-align: center;
            max-width: 400px;
            width: 100%;
        }
        h1 {
            color: #0077cc;
            margin-bottom: 1.5rem;
        }
        .form-group {
            margin-bottom: 1rem;
        }
        label {
            display: block;
            font-size: 14px;
            margin-bottom: 0.5rem;
            text-align: left;
        }
        input[type="text"], input[type="password"] {
            width: 100%;
            padding: 0.8rem;
            border: 1px solid #ccc;
            border-radius: 5px;
            font-size: 16px;
            box-sizing: border-box;
        }
        button {
            margin-top: 1rem;
            padding: 0.8rem 2rem;
            border: none;
            border-radius: 5px;
            background-color: #0077cc;
            color: #fff;
            font-size: 16px;
            cursor: pointer;
        }
        button:hover {
            background-color: #005fa3;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>Smart Door Lock</h1>
        <div class="form-group">
            <label for="username">Username</label>
            <input type="text" id="username" placeholder="Enter Username">
        </div>
        <div class="form-group">
            <label for="password">Password</label>
            <input type="password" id="password" placeholder="Enter Password">
        </div>
        <button onclick="login()">LOGIN</button>
    </div>
    <script>
        function login() {
            const username = document.getElementById("username").value;
            const password = document.getElementById("password").value;
            const xhr = new XMLHttpRequest();
            xhr.open("POST", "/login", true);
            xhr.setRequestHeader("Content-Type", "application/x-www-form-urlencoded");
            xhr.onreadystatechange = function() {
                if (xhr.readyState == 4 && xhr.status == 200) {
                    if (xhr.responseText === "Success") {
                        window.location.href = "/welcome";
                    } else {
                        alert("Incorrect Username or Password");
                    }
                }
            };
            xhr.send(`username=${username}&password=${password}`);
        }
    </script>
</body>
</html>

"""


#for to scan and detect mac address


def mac_check(ap):
    # Function to check for connected devices
    devices = []
    result = ap.status('stations')
    #time.sleep(2)
    key_pressed = keypad.read_keypad()
    if result:
        for device in result:
            # Each device is a tuple (MAC address, IP address)
            mac = device[0] if len(device) > 0 else b''
            mac_str = ':'.join(['{:02x}'.format(b) for b in mac])
            devices.append(mac_str)
    
    #print('Connected devices:', devices)
    #print(type(devices))
   
    mac_address_list = show_mac_addresses()
    #decoded_mac_list = [ mac.replace("%253A", ":") for mac_id in mac_address_list]
 
    new = mac_address_list.replace('%3A', ':').lower()
   
    print(new)
    print(devices)
    
  
    for mac_id in devices:
        
        
        
        
        for mac_address in new:
            
            
            
            
            
            
           
            
            if new in devices:
                
                
           
                print("chinako")
                
                if key_pressed=='A':
                    
                    
                    lock_on()
                    chase_effect(delay=0.1)
                    print("door opened","chinako")
                    
                return 1
            else:
                
                print("koho")
               
                return 0


    


# HTML Content for welcome page
welcome_page = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Home Sweet Home</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background-color: #eaf7ff;
            color: #333;
            margin: 0;
            padding: 0;
        }
        .container {
            max-width: 700px;
            margin: 2rem auto;
            padding: 2rem;
            background: #fff;
            border-radius: 10px;
            box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
        }
        h1 {
            text-align: center;
            color: #0077cc;
        }
        label {
            display: block;
            margin-top: 1rem;pir_sensor.value()==0 or gas_sensor==0 or indoor_button.value()==1
            font-size: 14px;
        }
        input[type="text"], input[type="password"], textarea {
            width: 100%;
            padding: 0.8rem;
            margin-top: 0.5rem;
            border: 1px solid #ccc;
            border-radius: 5px;
            font-size: 14px;
            box-sizing: border-box;
        }
        textarea {
            resize: none;
            height: 120px;
        }
        button {
            padding: 0.8rem 1.5rem;
            margin: 1rem 0.5rem 0;
            border: none;
            border-radius: 5px;
            background-color: #0077cc;
            color: white;
            font-size: 14px;
            cursor: pointer;
        }
        button:hover {
            background-color: #005fa3;
        }
        .btn.add {
            background-color: #4caf50;
        }
        .btn.destroy_macs {
            background-color: #e74c3c;
        }
        .btn.remove {
            background-color: #f39c12;
        }
        .btn.update {
            background-color: #2980b9;
        }
        .btn:hover {
            opacity: 0.9;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>Welcome!</h1>
        <p>Update WiFi and Admin Settings:</p>

        <!-- Display Current MAC Addresses -->
        <label for="mac_list">Current MAC Addresses:</label>
        <textarea id="mac_list" readonly>{{mac_addresses}}</textarea>
    
        <!-- MAC Address Input Form -->
        <form method="POST">
            <label for="lock">LOCK PIN:</label>
            <input name="lock" type="text" placeholder="Enter LOCK PIN"><br>
            
            <label for="wifi_ssid">WiFi SSID:</label>
            <input name="wifi_ssid" type="text" placeholder="Enter WiFi SSID"><br>

password_access            <label for="wifi_password">WiFi Password:</label>
            <input name="wifi_password" type="password" placeholder="Enter WiFi Password"><br>

            <label for="admin_username">Admin Username:</label>
            <input name="admin_username" type="text" placeholder="Enter Admin Username"><br>

            <label for="admin_password">Admin Password:</label>
            <input name="admin_password" type="password" placeholder="Enter Admin Password"><br>

            <label for="Mac_Address">MAC Address:</label>
            <input name="Mac_Address" type="text" placeholder="Enter MAC Address"><br>

            <!-- Action Buttons -->button_reset
            <button type="submit" class="btn add" formaction="/add">ADD</button>
            <button type="submit" class="btn destroy_macs" formaction="/destroy_mac">Destroy MACs</button>
            <button type="submit" class="btn setpin" formaction="/setpin">SET_PIN</button><br>
            <button type="submit" class="btn remove" formaction="/remove">REMOVE</button><br><br>
            
            <button type="submit" class="btn reset" formaction="/reset">RESET SETTINGS</button><br><br>

            <button type="submit" class="btn update" formaction="/update">UPDATE SETTINGS</button><br><br>
            
        </form>
    </div>
</body>
</html>

"""

# Create a socket and listen for connections
addr = socket.getaddrinfo('0.0.0.0', 80)[0][-1]
s = socket.socket()
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)  # Reuse address
s.bind(addr)
s.listen(1)
print('Listening on', addr)



# Function to parse form data
def parse_form_data(data):
    items = data.split('&')
    parsed_data = {}
    for item in items:
        key, value = item.split('=')
        parsed_data[key] = value
    return parsed_data


_thread.start_new_thread(password_access, ())
   
    

while True:
    time.sleep(0.2)
   
   
    
 


   
    
    if indoor_button.value()==1:
        lock_on()
    
    '''
    if button_reset()==1:
        
        save_settings(default_settings, filename=SETTINGS_FILE)
        
        delete_all_mac_addresses()
        print("settings_resetted123")
        time.sleep(1)
        reset_led.on()
        time.sleep(1)
        reset_led.off()
        time.sleep(1)
        reset_led.on()
        time.sleep(1)
        reset_led.off()
    
   '''
   
    cl, addr = s.accept()
    print('Client connected from', addr)
    request = cl.recv(1024).decode()
    print('Request:', request)
    SETTINGS_FILE = "settings.json"
    imp = read_wifi_settings(settings_file=SETTINGS_FILE)
    print(imp)

    if "POST /login " in request:  # Check for login POST request
        form_data = request.split('\r\n\r\n')[1]  # Extract body data
        parsed_data = parse_form_data(form_data)
        print(f"Received login data: {parsed_data}")

        username = parsed_data.get('username', '').strip()
        password = parsed_data.get('password', '').strip()
        

        if username == settings['admin_username'] and password == settings['admin_password']:
            response = "HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\nSuccess"
        else:
            response = "HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\nIncorrect Username or Password"

    elif "POST /update " in request:
        form_data = request.split('\r\n\r\n')[1]
        updated_settings = parse_form_data(form_data)
        settings.update(updated_settings)
        add_mac_address(updated_settings.get("Mac_Address", ""))
        print(updated_settings)
        if (
           len(updated_settings["admin_password"]) > 4 and
           len(updated_settings["admin_username"]) > 4 and
           len(updated_settings["wifi_password"]) > 4 and
           len(updated_settings["wifi_ssid"]) > 4
          ):
            
            

            with open(SETTINGS_FILE, "w") as f:
                ujson.dump(settings, f)
                response = "HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\nSettings Updated"
                time.sleep(2)
                
        else:
             response = "HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\nfill the blanks"

    elif "POST /add " in request:
        form_data = request.split('\r\n\r\n')[1]
        updated_settings = parse_form_data(form_data)
        mac_retrive = updated_settings.get("Mac_Address", "")
        
        
        save_mac_address(mac_retrive)
        response = "HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\nMAC Address Added"
        
    
    elif "POST /remove " in request:
        form_data = request.split('\r\n\r\n')[1]
        updated_settings = parse_form_data(form_data)
        mac_removing = updated_settings.get("Mac_Address", "")
        remove_mac_address(mac_removing)
        
        indoor_button
        
        response = "HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\nMAC Address REMOVED"
    
    elif "POST /setpin " in request:
        
        
        
            
        # Extract the form data from the request body
            form_data = request.split('\r\n\r\n')[1]
        
        # Parse the form data into a dictionary
            updated_settings = parse_form_data(form_data)
            SETTINGS_FILE = "settings.json"
        
        # Append the "lock" key value to the settings file
            append_to_settings("lock", updated_settings["lock"])
        
        # Send response back to the client
            response = "HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\npin added"
           
    
    
    
    
    
    
    elif "POST /destroy_mac " in request:
        form_data = request.split('\r\n\r\n')[1]
        delete_all_mac_addresses()
       
        response = "HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\nMAC Address Destroyed"
        
        
        
    elif "POST /reset " in request:
        response = "HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\nEVERY THING RESETTED TO DEFULT"
        default_settings = {
        "wifi_ssid"     : "HOme_sweet_home",
        "wifi_password" : "123456789",
        "admin_username": "admin",
        "admin_password": "admin",
        "lock"          : "123456"
          }
        
        with open(SETTINGS_FILE, "w") as f:
                ujson.dump(default_settings, f)
                time.sleep(2)
               
        
   
    elif "GET /welcome " in request:
        response = "HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\n" + welcome_page.replace("{{mac_addresses}}", show_mac_addresses())
    
    elif "GET /" in request:
        response = "HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\n" + login_page

    
    
    cl.send(response)
    cl.close()



