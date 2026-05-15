'''
This code analyzes a csv file about flights, defining 6 functions to be implemented into a main function to:
parse flight data into a dictionary, calculate the average ticket price, calculate the total passengers per airline,
get a list of all overnight flights, get the aircrafts with the most travel time (in descending order), and 
get the total duration of flights per airport. Each code does this using the parsed data from the first defined function.
In speciifc:
Function 1 eliminates all the empty rows and separates them into a dictionary,
Function 2 calculates the average ticket price per airline while accounting for calculation errors
Function 3 counts the total number of passengers while accounting of KeyErrors (missing file/info)
Function 4 collects the overnight flights into a list while taking account of KeyErrors (missing file/info)
Function 5 collects the top "n" airlines while taking into account the ValueErrors 
Function 6 gets the total flight time between airports

In conjunction, this code is very useful when it comes to analyzing the necessary aspects of a flight and
can be used by travelers who want to either know the ticket price, most used airplanes for safety, or the amount
of people who have used each airline. :)

'''

def parse_flight_data(file_path):
    #Try and except statement for if the file does not exist
    try:
        #Initialize the value
        flight_information = {}
        #Open the file and read it as a comma separated list
        with open(file_path, 'r') as csvfile:text= csvfile.readlines()
        #Set the first row to headers and split values over the commas
        headers=text[0].strip().split(",")
        #Initialize the value
        flight_data=[]
        #Iterate over every line, except the header, and split the list by the commas
        for i in text[1:]:
            line=i.strip().lower().split(",")
            #Add any lines with more than two letters (so not blank spaces) to flight data list 
            if len(line)>2:flight_data.append(line)

        #for every row in flight data, split row 6 (flight duration) over ":"  
        for row in flight_data:
            str_time= row[6].split(":")
            #Define the list as hour and minutes
            hr, mins =int(str_time[0]), int(str_time[1])
            #Assign the flight number from the current row to the variable
            FlightNumber = row[0]
            # Create a dictionary for every flight number, with its information listed
            all_flights = {
                "Aircraft": row[8],
                "Airline": row[5],
                "ArrivalAirport": row[2],
                "ArrivalTime": row[4],  
                "AvgTicketPrice": int(row[7]),
                "DepartureAirport": row[1],
                "DepartureTime": row[3],  
                "FlightDuration": hr*60+mins, #Transform from hours to minutes
                "PassengerCount": int(row[9])
            }
            #Add the flight information to the flight information dictionary with the flight number as the key
            flight_information[FlightNumber] = all_flights

        return flight_information #Return the dictionary
    except:
        return -1 #Return -1 if file does not exist



def calculate_average_ticket_price(all_flights, airline):
    #Initialize the variables
    flight_count = 0
    total_ticket_price = 0
    #Try exception for issues during the calculation
    try:
        #Iterate through every flight in the csv file
        for FlightNumber, flight_information in all_flights.items():
            #Check if the current airline matches the specified airline
            if flight_information["Airline"].lower() == airline.lower():
                #For every flight within the airline, add the ticket prices together
                total_ticket_price += flight_information["AvgTicketPrice"]
                flight_count += 1
            #If the airline has flown at least once, get the average  price by dividing the combined ticket price by the amount of flights the airline took
        if flight_count > 0:
            avg_ticket_price = (total_ticket_price / flight_count)
            return avg_ticket_price
        else:
            #If the airline hasn't flown, it's 0
            return 0 
    except:
        return -1
    


def get_total_passengers_by_airline(all_flights):
    #Initialize the variable
    total_passengers_by_airline = {}
    #Try and except statement for missing file/information
    try:
        #Iterate through every flight in the csv file
        for flight_information in all_flights.values():
            #Set values to the dictionary values in "all_flights"
            airline = flight_information["Airline"]
            passengers  = flight_information["PassengerCount"]
            #If the flight's airline is already in the total passengers dictionary, add the amount of passengers for that flight
            if airline in total_passengers_by_airline:
                total_passengers_by_airline[airline] += passengers
            #If not, add the airline to the total passengers dictionary, and add the flight's passengers under the airline
            else:
                total_passengers_by_airline[airline] = passengers
            
        return total_passengers_by_airline #Return the complete dictionary
    except KeyError:
        return {} #Return as empty dictionary
    

def get_overnight_flights(all_flights):
    #Initialize variable
    overnight_flights = []
    #Try and except statement for missing file/information
    try:
        #Iterate through every flight in the csv file
        for flight_number, flight_information in all_flights.items():
            #Separate the date and time for both flight departure and flight arrival 
            #into two separate lists, and then take only the date because that's all that's needed
            departure_date = flight_information["DepartureTime"].split(" ")[0]
            arrival_date = flight_information["ArrivalTime"].split(" ")[0]
            #If the departure date is not the same as the arrival date, add it to the previously initialized list
            if departure_date != arrival_date:
                overnight_flights.append(flight_number)
                
        return overnight_flights #Return the complete list
    except KeyError:
        return [] #Return as empty list
    

def get_top_n_aircraft(all_flights, n=3):
    #Initialize the variable 
    aircraft_count = {}
    #Iterate through every flight in the csv file
    for flight_information in all_flights.values():
        #Set value to the dictonary value in all_flights
        aircraft = flight_information["Aircraft"]
        #Check if the aircraft model is already in the count, and if it is, count it again
        if aircraft in aircraft_count:
            aircraft_count[aircraft] += 1
        #if it isn't, add it and then count it
        else:
            aircraft_count[aircraft] = 1
    #Sort into list, from highest count to lowest count
    sorted_aircraft_count = sorted(aircraft_count.items(), key=lambda aircrafts: aircrafts[1], reverse=True)
    #Count the number of unique aircrafts
    unique_aircraft = len(aircraft_count)
    #If the wanted ranking (n) is more than the existing aircrafts, raise a ValueError
    if n > unique_aircraft:
        raise ValueError("Invalid n value!")
    top_n_aircraft = [aircrafts[0] for aircrafts in sorted_aircraft_count[:n]]
    return top_n_aircraft #Return the dictionary

def get_total_duration(all_flights, airports):
    #Initialize the variable
    airline_durations = {}
    #Convert all airport codes to lowercase 
    airports=[i.lower() for i in airports]
    #Iterate through every flight in the csv file
    for flight_information in all_flights.values():
        #Set value to the corresponding dictionary value in all_flights
        airline = flight_information["Airline"]
        #Initialize the duration for every airline to 0
        airline_durations[airline]=0
    for flight_information in all_flights.values():
        #Set value to the corresponding dictionary value in all_flights
        airline = flight_information["Airline"]
        departure_airport = flight_information["DepartureAirport"]
        arrival_airport = flight_information["ArrivalAirport"]
        #Check if the departure_airport and arrival airport are in the airport list
        if departure_airport in airports and arrival_airport in airports:
            #Set value to the dictionary value in all_flights
            flight_duration = flight_information["FlightDuration"]
            #If both airports are in the list, add the flight duration to the specific airline 
            airline_durations[airline] += flight_duration
    return airline_durations #Return the dictionary
        

