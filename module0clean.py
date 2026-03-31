## Module 0 - Clean Heart Rate Data
import statistics as stats
data = []

## are we defining the functions here as well, or just using statistics functions? 
## where are we calling the functions, in main.py or in the modules?


## Is there a function in statistics that can clean the data instead?

def clean_heartrate_data(data: list):
    clean_data = []
    missing_values = []

    for val in data:
        new_val = val.strip()
        if new_val.isdigit():
            clean_data.append(int(new_val))
        else:
            missing_values.append(new_val)

    return clean_data, missing_values


#is this correct formatting? again, i get confused w labeling the variables/locations

# how do I call and print the function now?

# clean_heartrate_data = (data: list) ?
