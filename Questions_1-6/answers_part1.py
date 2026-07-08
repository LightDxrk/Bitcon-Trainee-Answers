from dotenv import load_dotenv
import numpy as np
import os 
from bs4 import BeautifulSoup
import pandas as pd
from sqlalchemy import create_engine, exc

load_dotenv()

DB_URL = os.getenv("DB_URL")
engine =create_engine(DB_URL)
data_site_html = """
<html>
<head>
<title>Our Python Class exam</title>

<style type="text/css">
	
	body{
		width:1000px;
		margin: auto;
	}
	table,tr,td{
		border:solid;
		padding: 5px;
	}
	table{
		border-collapse: collapse;
		width:100%;
	}
	h3{
		font-size: 25px;
		color:green;
		text-align: center;
		margin-top: 100px;
	}
	p{
		font-size: 18px;
		font-weight: bold;
	}
</style>

</head>
<body>
<h3>TABLE SHOWING COLOURS OF DRESS BY WORKERS AT BINCOM ICT FOR THE WEEK</h3>
<table>
	
	<thead>
		<th>DAY</th><th>COLOURS</th>
	</thead>
	<tbody>
	<tr>
		<td>MONDAY</td>
		<td>GREEN, YELLOW, GREEN, BROWN, BLUE, PINK, BLUE, YELLOW, ORANGE, CREAM, ORANGE, RED, WHITE, BLUE, WHITE, BLUE, BLUE, BLUE, GREEN</td>
	</tr>
	<tr>
		<td>TUESDAY</td>
		<td>ARSH, BROWN, GREEN, BROWN, BLUE, BLUE, BLEW, PINK, PINK, ORANGE, ORANGE, RED, WHITE, BLUE, WHITE, WHITE, BLUE, BLUE, BLUE</td>
	</tr>
	<tr>
		<td>WEDNESDAY</td>
		<td>GREEN, YELLOW, GREEN, BROWN, BLUE, PINK, RED, YELLOW, ORANGE, RED, ORANGE, RED, BLUE, BLUE, WHITE, BLUE, BLUE, WHITE, WHITE</td>
	</tr>
	<tr>
		<td>THURSDAY</td>
		<td>BLUE, BLUE, GREEN, WHITE, BLUE, BROWN, PINK, YELLOW, ORANGE, CREAM, ORANGE, RED, WHITE, BLUE, WHITE, BLUE, BLUE, BLUE, GREEN</td>
	</tr>
	<tr>
		<td>FRIDAY</td>
		<td>GREEN, WHITE, GREEN, BROWN, BLUE, BLUE, BLACK, WHITE, ORANGE, RED, RED, RED, WHITE, BLUE, WHITE, BLUE, BLUE, BLUE, WHITE</td>
	</tr>

	</tbody>
</table>

<p>Examine the sequence below very well, you will discover that for every 1s that appear 3 times, the output will be one, otherwise the output will be 0.</p>
<p>0101101011101011011101101000111 <span style="color:orange;">Input</span></p>
<p>0000000000100000000100000000001 <span style="color:orange;">Output</span></p>
<p>
</body>
</html>


"""

soup = BeautifulSoup(data_site_html,"html.parser")
table = soup.find_all("td")
#as we can see from the result we have the day of the week then the actual data, there are 5 days
#first day title = 0, first day data=1,  using that pattern the data is at 1,3,5,7,9
for i,p in enumerate(table):
    if i==1:
        monday = np.array(p.get_text().split(","))
    elif i ==3:
        tuesday = np.array(p.get_text().split(","))
    elif i==5:
        wednesday = np.array(p.get_text().split(","))
    elif i==7:
        thursday = np.array(p.get_text().split(","))
    elif i==9:
        friday = np.array(p.get_text().split(","))


everything_added = [*monday,*tuesday,*wednesday,*thursday,*friday]
everything_cleaned = [(x.removeprefix("np.str_")).lstrip() for x in everything_added]
colours = list(dict.fromkeys(everything_cleaned))

frequencies = np.zeros(len(colours))

#This for loop ensures that each item in the frequencies corresponds to the exact colour in the colours list on the same index
for i in everything_cleaned:
    if i in colours:
        frequencies[(colours.index(i))] += 1


df = pd.DataFrame({"Colours":colours,"Frequency":frequencies})
df["CumFreq"]=df["Frequency"].cumsum()
total_frequencies = df["Frequency"].sum()
print(df)

print(f"The Colour that appears the most in the week is {df.loc[df['Frequency'].idxmax(),"Colours"]}")


print(f"The mean is {df["Frequency"].mean()}")



middle_value=total_frequencies/2
for a,i,d,v in df.itertuples():
        if v>=middle_value:
            median_colour = i
            break
print(f"The median colour is {median_colour}")



print(f"The variance of the distribution is {df['Frequency'].var()}")

red_frequency= df.loc[df["Colours"]=="RED","Frequency"]
probability_of_red = (red_frequency/total_frequencies).item()
print(f"The Probability of getting RED alone is {probability_of_red}")

try:
    df.to_sql(
    name='Colours Frequency Db',          
    con=engine,            
    if_exists='replace',   
    index=False            
)
except exc.OperationalError:
    print("Database Doesnt Exist")
else:
     print("Database Updated")
"""
  Colours  Frequency  CumFreq
0    GREEN       10.0     10.0
1   YELLOW        5.0     15.0
2    BROWN        6.0     21.0
3     BLUE       30.0     51.0
4     PINK        5.0     56.0
5   ORANGE        9.0     65.0
6    CREAM        2.0     67.0
7      RED        9.0     76.0
8    WHITE       16.0     92.0
9     ARSH        1.0     93.0
10    BLEW        1.0     94.0
11   BLACK        1.0     95.0
The Colour that appears the most in the week is BLUE
The mean is 7.916666666666667
The median colour is BLUE
The variance of the distribution is 68.99242424242425
The Probability of getting RED alone is 0.09473684210526316
Database Updated
"""