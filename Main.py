import pandas as pd
import numpy as np
import matplotlib.pyplot as pld
import seaborn as sns

team_data = pd.read_csv("IPL Data/teams_data.csv")
players_data = pd.read_csv("IPL Data/players-data-updated.csv", encoding='latin1')
matches = pd.read_csv("IPL Data/ipl_matches_data.csv")
ball_by_ball = pd.read_csv("IPL Data/ball_by_ball_data.csv")

# Team Data
#print(team_data.info())
#print(team_data.head())

# Players data
#print(players_data.info())
#print(players_data.head())

# matches 
#print(matches.info())
#print(matches.head())

#Ball By Ball
#print(ball_by_ball.info())
#print(ball_by_ball.head())
