

# #Use the NumPy mean() method to find the average speed:
# import numpy
# speed = [99,86,87,88,111,86,103,87,94,78,77,85,86]
# x = numpy.mean(speed)
# print(x)

# #Use the NumPy median() method to find the middle value:
# import numpy
# speed = [77,78,85,86,86,86,87,87,88,94,99,103,111]
# x = numpy.median(speed)
# print(x)

#Use the SciPy mode() method to find the number that appears the most:
#Code:
from scipy import stats
speed = [99,86,87,88,111,86,103,87,94,78,77,85,86]
x = stats.mode(speed)
print(x)

#Use the NumPy std() method to find the standard deviation:
#Code:
import numpy
speed = [86,87,88,86,87,85,86]
x = numpy.std(speed)
print(x)

#Use the NumPy var() method to find the variance:
#Code:
import numpy
speed = [32,111,138,28,59,77,97]
x = numpy.var(speed)
print(x)

#Use the NumPy percentile() method to find the percentiles:

import numpy
ages = [5,31,43,48,50,41,7,11,15,39,80,82,32,2,8,6,25,36,27,61,31]
x = numpy.percentile(ages, 75)
print(x)

#What is the age that 90% of the people are younger than?

import numpy
ages = [5,31,43,48,50,41,7,11,15,39,80,82,32,2,8,6,25,36,27,61,31]
x = numpy.percentile(ages, 90)
print(x)