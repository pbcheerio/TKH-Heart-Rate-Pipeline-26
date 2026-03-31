1) Which file appears to represent the most active period? Explain using at least two metrics. Consider that this is a 30 year old participant and compare your output to the column titled "Target HR Zone 50-85%" within this link: https://www.heart.org/en/healthy-living/fitness/fitness-basics/target-heart-rates

Most active period is Phase 1, which had the highest data points in Avg(87.29), Median(88.5) and Range(54).  

2) Which file had the **poorest** data quality? How do you know?

Phase 0 had the poorest data quality, with multiple missing values (NO DATA) and blank spaces left.

3) Suppose one heart-rate file contains the following cleaned values: `68, 70, 71, 72, 72, 73, 74, 75, 180`. The value 180 was recorded during a sensor glitch.

a) Calculate the range of this dataset.

The range is 112.


b) Explain how the extreme value affects the range.

The highest range value of 112 is an extreme outlier, which is vastly higher than all of the rest of the data points. 180 is over 100 values higher than each other data point. Since range is calculated by max-min, the value will be skewed by such a high outlier.

c) Identify a different statistic that would better represent the typical variability of the dataset. Why would this measure be better?

Median would probably be a lot better, since that's the mid point of the value set. Median values are not as influenced by extreme outliers like range is. 



MAIN DATA STATISTICS/CALCULATIONS

Phase 0

avg_heartrate: 64.5
median_heartrate: 62
heartrate_range: 39


Phase 1

avg_heartrate: 87.29
median_heartrate: 88.5
heartrate_range: 54


#Phase 2

#avg_heartrate: 85.18
#median_heartrate: 85
#heartrate_range: 63


#Phase 3

#avg_heartrate: 60.65
#median_heartrate: 56.5
#heartrate_range: 49


#Overall

#avg_heartrate: 74.40
#median_heartrate: 73
#heartrate_range: 51.25