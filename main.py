#####Syntax and data structure are where I struggle most
###Biggest issue with formatting was uncertainty re: variable names and placement
# #I think i finally got my functions working, now I need to work on modules 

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

# function calling should not be printed here!!!!
# formatted printing should be done where function is called

#-----------------------------------------------------------------------

def avg_heartrate(data: list) -> float:
    if not data:
        return 0.0

    total = 0.0
    for line in data:
        total += line
    return total / len(data)

# function calling should not be printed here!!!!
# formatted printing should be done where function is called


#-------------------------------------------------------------------------

def median_heartrate(data: list) -> float:
    if not data:
        return 0.0

    sorted_data = sorted(data)
    n = len(sorted_data)

    if n % 2 == 1:
        return sorted_data[n // 2]
    else:
        x = sorted_data[n // 2 - 1]
        y = sorted_data[n // 2]
        return (x + y) / 2

# function calling should not be printed here!!!!
# formatted printing should be done where function is called


#-----------------------------------------------------------------------------------------------------------------

def heartrate_range(data: list) -> float:
    if not data:
        return 0.0
    return max(data) - min(data)

# function calling should not be printed here!!!!
# formatted printing should be done where function is called

#-----------------------------------------------------------------------------------------------------------------

def run (file: str):
   
    with open(file, 'r') as file_object:
        lines = file_object.readlines()

    cleaned, missing = clean_heartrate_data(lines)
    avg = avg_heartrate(cleaned)
    med = median_heartrate(cleaned)
    rng = heartrate_range(cleaned)

    print(f"File: {file}")
    print(f"Average: {avg:.2f}")
    print(f"Median: {med:.2f}")
    print(f"Range: {rng:.2f}")


if __name__ == "__main__":
    run("data/phase0.txt")
    run("data/phase1.txt")
    run("data/phase2.txt")
    run("data/phase3.txt")

    ###### Challenge // Future functions : Standard Deviation and Variance###########