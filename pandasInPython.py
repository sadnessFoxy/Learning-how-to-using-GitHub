import pandas as pd
import numpy as np 
import matplotlib.pyplot as plt

# testing with pandas_data frame 
# structure : pd.DataFrame(data, index,columns, dtype, copy)
print("DataFrame with list_________________________________")
FC = ["Chelsea","Arsenal","Manchester United","Manchester City","Totenham Hospurt"]
epl_dataframe = pd.DataFrame(FC,index=range(1,6))
print(epl_dataframe)
print("Dataframe with dictionary___________________________")
crimes_rates = {
"Year":[1960,1961,1962,1963,1964],
"Population":[179323175,182992000,185771000,188483000,191141000],
"Total":[3384200,3488000,3752200,4109500,4564600],
"Violent":[288460,289390,301510,316970,364220] }
crimes_dataframe = pd.DataFrame(crimes_rates)
print(crimes_dataframe)
print("DataFrame with series_______________________________")
fc = pd.Series(["Chelsea","Arsenal","Manchester City","Totenham Hospurt","Manchester United"],name="Club")
scores = pd.Series([58,51,48,42,39],name="scores")
goal_difference=pd.Series([72,12,3,1,-100], name="GD")
total = pd.concat([fc,scores,goal_difference],axis=1)
epl_dataframe = pd.DataFrame(total)
print(epl_dataframe)



# Create some sample data
x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.cos(x)

# Create a figure with 2 rows and 1 column of subplots
fig, axs = plt.subplots(2, 1, figsize=(8, 6))

# Plot on the first subplot
axs[0].plot(x, y1, color='blue')
axs[0].set_title('Sine Wave')
axs[0].set_xlabel('X-axis')
axs[0].set_ylabel('Y-axis')

# Plot on the second subplot
axs[1].plot(x, y2, color='red')
axs[1].set_title('Cosine Wave')
axs[1].set_xlabel('X-axis')
axs[1].set_ylabel('Y-axis')

# Adjust layout to prevent overlapping titles/labels
plt.tight_layout()

# Display the plot
plt.show()