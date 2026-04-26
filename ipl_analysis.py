import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
matches = pd.read_csv('matches.csv')

# Basic exploration
print("Matches dataset shape:", matches.shape)
print("\nFirst 5 rows:")
print(matches.head())

print("\nMissing values:")
print(matches.isnull().sum())

# Drop rows with missing match_winner (your dataset uses 'match_winner' not 'winner')
matches.dropna(subset=['match_winner'], inplace=True)

print("\nTotal matches after cleaning:", len(matches))

# ── Analysis 1: Which team won the most matches? ──
team_wins = matches['match_winner'].value_counts()
print("\nTop 5 teams by wins:")
print(team_wins.head())

# ── Analysis 2: Which player won most Player of the Match awards? ──
top_players = matches['player_of_the_match'].value_counts().head(10)
print("\nTop 10 Player of the Match:")
print(top_players)

# ── Analysis 3: Which venue hosted the most matches? ──
top_venues = matches['venue'].value_counts().head(10)
print("\nTop 10 Venues:")
print(top_venues)

# ── Analysis 4: Does winning the toss help? ──
toss_win_match_win = matches[matches['toss_winner'] == matches['match_winner']]
toss_impact = round((len(toss_win_match_win) / len(matches)) * 100, 2)
print(f"\nToss winner also won the match: {toss_impact}% of the time")

# ── Analysis 5: Toss decision preference ──
toss_decision = matches['toss_decision'].value_counts()
print("\nToss decisions:")
print(toss_decision)

# Set visual style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (10, 6)

# ── Chart 1: Top 10 Teams by Wins ──
plt.figure()
team_wins.head(10).plot(kind='bar', color='steelblue', edgecolor='black')
plt.title('Top 10 IPL Teams by Total Wins', fontsize=14, fontweight='bold')
plt.xlabel('Team')
plt.ylabel('Number of Wins')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('top_teams.png', dpi=150)
plt.show()

# ── Chart 2: Top 10 Players of the Match ──
plt.figure()
top_players.plot(kind='barh', color='coral', edgecolor='black')
plt.title('Top 10 Player of the Match Winners', fontsize=14, fontweight='bold')
plt.xlabel('Number of Awards')
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig('top_players.png', dpi=150)
plt.show()

# ── Chart 3: Top 10 Venues ──
plt.figure()
top_venues.plot(kind='bar', color='mediumseagreen', edgecolor='black')
plt.title('Top 10 IPL Venues by Matches Hosted', fontsize=14, fontweight='bold')
plt.xlabel('Venue')
plt.ylabel('Number of Matches')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('top_venues.png', dpi=150)
plt.show()

# ── Chart 4: Toss Decision Pie Chart ──
plt.figure(figsize=(6, 6))
toss_decision.plot(kind='pie', autopct='%1.1f%%', startangle=90,
                   colors=['#66b3ff','#ff9999'])
plt.title('Toss Decision: Bowl vs Bat', fontsize=14, fontweight='bold')
plt.ylabel('')
plt.tight_layout()
plt.savefig('toss_decision.png', dpi=150)
plt.show()

print("\nAll 4 charts saved successfully!")