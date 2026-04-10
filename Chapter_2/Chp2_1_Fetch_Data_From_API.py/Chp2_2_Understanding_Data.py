#__Day _19 According to Campus Nitesh

# Title of the data Understanding Data

# ______/\______________\/______/\______________\/______/\______________\/


# ______/\______________\/______/\______________\/______/\______________\/
import pandas as pd
import numpy as np

df=pd.read_csv("ign_scores.csv")

#The first operation we are going to perform is to define the data

# print(df.head(5))

# ______/\______________\/______/\______________\/______/\______________\/

# Head also have the similar part for random data
# print(df.sample(5))


# The output of the head

#            Platform    Action  Action, Adventure  Adventure  Fighting  ...    Racing   Shooter  Simulation    Sports  Strategy
# 0         Dreamcast  6.882857           7.511111   6.281818  8.200000  ...  7.042500  7.616667    7.628571  7.272222  6.433333
# 1  Game Boy Advance  6.373077           7.507692   6.057143  6.226316  ...  6.657143  6.444444    6.928571  6.694444  7.175000
# 2    Game Boy Color  6.272727           8.166667   5.307692  4.500000  ...  5.897436  4.500000    5.900000  5.790698  7.400000
# 3          GameCube  6.532584           7.608333   6.753846  7.422222  ...  6.852632  6.981818    8.028571  7.481319  7.116667
# 4      Nintendo 3DS  6.670833           7.481818   7.414286  6.614286  ...  6.900000  7.033333    7.700000  6.388889  7.900000

# The output of the sample

# ______/\______________\/______/\______________\/______/\______________\/

# [5 rows x 13 columns]
#         Platform    Action  Action, Adventure  Adventure  Fighting  ...    Racing   Shooter  Simulation    Sports  Strategy
# 0      Dreamcast  6.882857           7.511111   6.281818  8.200000  ...  7.042500  7.616667    7.628571  7.272222  6.433333
# 6    Nintendo DS  5.903608           7.240000   6.259804  6.320000  ...  6.038636  6.965217    5.874359  5.936667  6.644737
# 18      Xbox 360  6.719048           7.137838   6.857353  7.552239  ...  6.996154  7.338153    7.325000  7.317857  7.112245
# 7   Nintendo DSi  6.827027           8.500000   6.090909  7.500000  ...  6.563636  6.500000    5.195652  5.644444  6.566667
# 15           Wii  6.262718           7.294643   6.234043  6.733333  ...  5.011667  6.479798    6.327027  5.966901  6.975000

# ______/\______________\/______/\______________\/______/\______________\/

# To get information about the data

# print("Information about the data is \|/")
# print(df.info())


'''
The output of the data is 

Information about the data is \|/
<class 'pandas.DataFrame'>
RangeIndex: 21 entries, 0 to 20
Data columns (total 13 columns):
 #   Column             Non-Null Count  Dtype  
---  ------             --------------  -----  
 0   Platform           21 non-null     str    
 1   Action             21 non-null     float64
 2   Action, Adventure  21 non-null     float64
 3   Adventure          21 non-null     float64
 4   Fighting           21 non-null     float64
 5   Platformer         21 non-null     float64
 6   Puzzle             21 non-null     float64
 7   RPG                21 non-null     float64
 8   Racing             21 non-null     float64
 9   Shooter            21 non-null     float64
 10  Simulation         21 non-null     float64
 11  Sports             21 non-null     float64
 12  Strategy           21 non-null     float64
dtypes: float64(12), str(1)
memory usage: 2.3 KB
None

'''

'''
_______|||||____________|||||___________________|||||_____________||||
______To check is there any null value in the data_set
__ also we want to sum all the value

'''
# print(df.isnull().sum())

'''

The output of the data is 

print(df.isnull().sum())

Platform             0
Action               0
Action, Adventure    0
Adventure            0
Fighting             0
Platformer           0
Puzzle               0
RPG                  0
Racing               0
Shooter              0
Simulation           0
Sports               0
Strategy             0
dtype: int64
'''

'___To check the data mathematically'

print(df.describe())


'''
print(df.describe())

Information about the data is \|/
          Action  Action, Adventure  Adventure   Fighting  Platformer  ...     Racing    Shooter  Simulation     Sports   Strategy
count  21.000000          21.000000  21.000000  21.000000   21.000000  ...  21.000000  21.000000   21.000000  21.000000  21.000000
mean    6.707490           7.505402   6.762933   6.864066    7.304406  ...   6.760007   7.010270    6.983722   6.909593   7.215837
std     0.442479           0.495720   0.641049   0.812402    0.592512  ...   0.636959   0.759933    0.951588   0.626141   0.638597
min     5.903608           6.133333   5.307692   4.500000    6.352941  ...   5.011667   4.500000    5.195652   5.644444   6.433333
25%     6.467361           7.294643   6.281818   6.553731    6.889655  ...   6.563636   6.641667    6.327027   6.694444   6.644737
50%     6.719048           7.481818   6.821429   7.029630    7.250000  ...   6.898305   7.033333    7.142857   7.130000   7.175000
75%     6.865445           7.764286   7.136798   7.422222    7.509091  ...   7.021591   7.485417    7.628571   7.331818   7.400000
max     7.702857           8.500000   8.057143   8.200000    8.568750  ...   8.163636   8.042857    9.250000   7.884397   8.900000

'''

'''
_____------_____||||_____-----______
 
 To check out is there any duplicate value
 df.duplicate
'''

# print(df.duplicated())

'''
print(df.duplicated())


1     False
2     False
3     False
4     False
5     False
6     False
7     False
8     False
9     False
10    False
11    False
12    False
13    False
14    False
15    False
16    False
17    False
18    False
19    False
20    False
dtype: bool
'''

'''
The End___!
'''