#I know it's all broken but I tried my best :) :) :( :( 

#I can understand python concepts separately but struggle putting them altogether

#If someone looked at my code and helped me walk through it, I would love to try again

#syntax and logic together are kicking my butt for real

#I will GLADLY schedule 1:1 sessions asap for the next TLAB

#At least I got Debug problems down from 33 to 16, right? Ha Ha . . . 

#I kept switching from Colab to VScode and back, and I think it messed up my indent formatting badly

#I think I overthink some of the logic and literal syntax, I need more time and practice for the logic to stick in my mind



#-------------------------------------------------------------------------------------------------------------------
#cleaning data confused me bc I know append adds to list, idk how to remove blank spaces. None? 
#Not sure if I should use line, item or value for variable?

def clean_heartrate_data(clean_data: list) -> tuple:
   
    clean_data = []
    missing_values = []

    for line in clean_data:
            if 50 <= line <= 120:
                clean_data.append(line)
            else:
                missing_values.append(line)
        
    return int(clean_data), int(missing_values)

sort.clean_heartrate_data()
#Not sure where to put sort function
print(clean_heartrate_data:.)



#-----------------------------------------------------------------------------------------------------------------
#my indent formatting kept changing when I switched from Colab to VSCode and I couldn't figure it out :/
#should I not use clean_heartrate_data throughout the code? 
#debug said my lens format was wrong and I'm not entirely sure why

def avg_heartrate(data: list) -> float:
    if not clean_heartrate_data: 
        return 0.0

    total = 0.0
    avg_heartrate = total/len(clean_heartrate_data)
    for line in data:
        total += line
    return total/len(clean_heartrate_data)

print(avg_heartrate:.2f)



#-----------------------------------------------------------------------------------------------------------------
#not sure what to define x and y as in the beginning of function
#def used lens wrong again, is it bc I keep using clean_heartrate_data instead of just data?
#I think my math is mostly right but indent formatting is def wrong 

def median_heartrate(data: list) -> float:
    clean_heartrate_data.sort()
    n = len(clean_heartrate_data)

    median_heartrate = (x+y/2)
    if not clean_heartrate_data: return 0.0
    if n%2==1:
      return data[n//2]
      else: 
      x = clean_heartrate_data[n//2-1] 
      y = clean_heartrate_data[n//2]
      return (x+y)/2
    

print(median_heartrate:.2f)



#-----------------------------------------------------------------------------------------------------------------
#I know the range is max - min but I wasn't sure how to format it :/

def heartrate_range(data: list) -> float:
    range(max(clean_heartrate_data))-min(clean_heartrate_data)
    heartrate_range = max(clean_heartrate_data) - min(clean_heartrate_data)
    return heartrate_range
          
print(heartrate_range:.2f)  



#-----------------------------------------------------------------------------------------------------------------
#this honestly confused me, idk why the run function needs to be defined
#It was working for awhile but then I changed the formatting and broke it somehow

def run(file: str):
    data = []
    data = clean_heartrate_data(data)

    data = file_object.readlines()

    with open(file, 'r') as file_object:
            for line in file_object:
                data.append(line.strip())
                print(line.strip())
                return


#I know like everything is broken and wrong but again I really tried!

#This is my first time learning to code and I think I can get better with practice, help and time


#I did the math separately for the writeup portion, and will be using that for my answers, lo siento 
#Not sure how I would print or organize all of these results as descriptive stats
#Should I format these results with BPM attatched to the values?

#Phase 0
#avg_heartrate_0:64.5
#median_heartrate_0:62
#heartrate_range_0:39

#Phase 1
#avg_heartrate_1:87.29
#median_heartrate_1:88.5
#heartrate_range_1:54

#Phase 2
#avg_heartrate_2:85.18
#median_heartrate_2:85
#heartrate_range_2:63

#Phase 3
#avg_heartrate_3:60.65
#median_heartrate_3:56.5
#heartrate_range_3:49

#Overall
#avg_heartrate_overall:74.40
#median_heartrate_overall:73
#heartrate_range_overall:51.25


#do i need a variable to define what main is? I still don't fully understand this, it stopped working for me at some point
if __name__ == "__main__":
    run("data/phase0.txt")
    run("data/phase1.txt")
    run("data/phase2.txt")
    run("data/phase3.txt")


#do I need a file close?