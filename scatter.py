from nba_api.stats.endpoints import PlayerGameLog
from nba_api.stats.endpoints import playercareerstats
from nba_api.stats.endpoints import CommonTeamRoster
from nba_api.stats.static import players
from nba_api.stats.static import teams
from nba_api.stats.endpoints import LeagueDashPlayerStats
from adjustText import adjust_text
import pandas as pd
import matplotlib.pyplot as plt
import time
import os

basic_stats = ['PLAYER_AGE', 'GP', 'GS', 'MIN', 'FGM', 'FGA', 'FG_PCT', 'FG3M', 'FG3A', 'FG3_PCT', 'FTM', 'FTA', 'FT_PCT', 'OREB', 'DREB', 'REB', 'AST', 'STL', 'BLK', 'TOV', 'PF', 'PTS', 'PPG', 'RPG', 'APG']
advanced_stats = ['AGE', 'GP', 'W', 'L', 'W_PCT', 'MIN', 'E_OFF_RATING', 'OFF_RATING', 'sp_work_OFF_RATING', 'E_DEF_RATING', 'DEF_RATING', 'sp_work_DEF_RATING', 'E_NET_RATING', 'NET_RATING', 'sp_work_NET_RATING', 'AST_PCT', 'AST_TO', 'AST_RATIO', 'OREB_PCT', 'DREB_PCT', 'REB_PCT', 'TM_TOV_PCT', 'E_TOV_PCT', 'EFG_PCT', 'TS_PCT', 'USG_PCT', 'E_USG_PCT', 'E_PACE', 'PACE', 'PACE_PER40', 'sp_work_PACE', 'PIE', 'POSS', 'FGM_PG', 'FGA_PG', 'GP_RANK', 'W_RANK', 'L_RANK', 'W_PCT_RANK', 'MIN_RANK', 'E_OFF_RATING_RANK', 'OFF_RATING_RANK', 'sp_work_OFF_RATING_RANK', 'E_DEF_RATING_RANK', 'DEF_RATING_RANK', 'sp_work_DEF_RATING_RANK', 'E_NET_RATING_RANK', 'NET_RATING_RANK', 'sp_work_NET_RATING_RANK', 'AST_PCT_RANK', 'AST_TO_RANK', 'AST_RATIO_RANK', 'OREB_PCT_RANK', 'DREB_PCT_RANK', 'REB_PCT_RANK', 'TM_TOV_PCT_RANK', 'E_TOV_PCT_RANK', 'EFG_PCT_RANK', 'TS_PCT_RANK', 'USG_PCT_RANK', 'E_USG_PCT_RANK', 'E_PACE_RANK', 'PACE_RANK', 'sp_work_PACE_RANK', 'PIE_RANK', 'FGM_RANK', 'FGA_RANK', 'FGM_PG_RANK', 'FGA_PG_RANK', 'FG_PCT_RANK', 'TEAM_COUNT']

## ------ UNUSED FUNCTIONS -------

def search_player(name):
    player = players.find_players_by_full_name(name)
    if not player:
        return "Player not found"
    return player[0]

## ------ USED FUNCTIONS -------
def search_team(team):
    team = teams.find_teams_by_nickname(team)
    if not team:
        return None
    
    return team[0]

def get_players_teams(team_id, season):
        players = CommonTeamRoster(team_id=team_id, season=season)
        if not players:
            return None
        df = players.get_data_frames()[0]

        df_selected = df[["PLAYER", "POSITION", "PLAYER_ID"]] 

        return df_selected

 
def get_stats_player(player_id, season, x, y):

    ## -------  2 BASIC STATS -------
    if x in basic_stats and y in basic_stats:
        print('1')
        stats = playercareerstats.PlayerCareerStats(player_id=player_id)
        df = stats.get_data_frames()[0] ##PlayerCarrerStats na regular season (0)

        df["PPG"] = round(df["PTS"] / df["GP"], 1)
        df["RPG"] = round(df["REB"] / df["GP"], 1)
        df["APG"] = round(df["AST"] / df["GP"], 1)

        df_selected = df[['SEASON_ID', f'{ x }', f'{ y }']] ## Avaliable Metrics: ['PLAYER_ID', 'SEASON_ID', 'LEAGUE_ID', 'TEAM_ID', 'TEAM_ABBREVIATION', 'PLAYER_AGE', 'GP', 'GS', 'MIN', 'FGM', 'FGA', 'FG_PCT', 'FG3M', 'FG3A', 'FG3_PCT', 'FTM', 'FTA', 'FT_PCT', 'OREB', 'DREB', 'REB', 'AST', 'STL', 'BLK', 'TOV', 'PF', 'PTS']
        player_season_series = df_selected[(df_selected['SEASON_ID'] == season)].iloc[0]
    

    ## ------- 2 ADVANCED STATS -------
    elif x in advanced_stats and y in advanced_stats:
        print('2')
        stats = LeagueDashPlayerStats(season=season, measure_type_detailed_defense='Advanced')
        df = stats.get_data_frames()[0] ##LeagueDashPlayerStats Advanced na regular season (0)

        df_selected = df[['PLAYER_ID', f'{ x }', f'{ y }']] ## Avaliable Metrics: ['PLAYER_ID', 'PLAYER_NAME', 'NICKNAME', 'TEAM_ID', 'TEAM_ABBREVIATION', 'AGE', 'GP', 'W', 'L', 'W_PCT', 'MIN', 'E_OFF_RATING', 'OFF_RATING', 'sp_work_OFF_RATING', 'E_DEF_RATING', 'DEF_RATING', 'sp_work_DEF_RATING', 'E_NET_RATING', 'NET_RATING', 'sp_work_NET_RATING', 'AST_PCT', 'AST_TO', 'AST_RATIO', 'OREB_PCT', 'DREB_PCT', 'REB_PCT', 'TM_TOV_PCT', 'E_TOV_PCT', 'EFG_PCT', 'TS_PCT', 'USG_PCT', 'E_USG_PCT', 'E_PACE', 'PACE', 'PACE_PER40', 'sp_work_PACE', 'PIE', 'POSS', 'FGM', 'FGA', 'FGM_PG', 'FGA_PG', 'FG_PCT', 'GP_RANK', 'W_RANK', 'L_RANK', 'W_PCT_RANK', 'MIN_RANK', 'E_OFF_RATING_RANK', 'OFF_RATING_RANK', 'sp_work_OFF_RATING_RANK', 'E_DEF_RATING_RANK', 'DEF_RATING_RANK', 'sp_work_DEF_RATING_RANK', 'E_NET_RATING_RANK', 'NET_RATING_RANK', 'sp_work_NET_RATING_RANK', 'AST_PCT_RANK', 'AST_TO_RANK', 'AST_RATIO_RANK', 'OREB_PCT_RANK', 'DREB_PCT_RANK', 'REB_PCT_RANK', 'TM_TOV_PCT_RANK', 'E_TOV_PCT_RANK', 'EFG_PCT_RANK', 'TS_PCT_RANK', 'USG_PCT_RANK', 'E_USG_PCT_RANK', 'E_PACE_RANK', 'PACE_RANK', 'sp_work_PACE_RANK', 'PIE_RANK', 'FGM_RANK', 'FGA_RANK', 'FGM_PG_RANK', 'FGA_PG_RANK', 'FG_PCT_RANK', 'TEAM_COUNT']
        player_season_series = df_selected[df_selected['PLAYER_ID'] == player_id].iloc[0]
    
    ## ------- ONE OF EACH -------
    elif x in basic_stats and y in advanced_stats:
        print('3')
        stats = playercareerstats.PlayerCareerStats(player_id=player_id)
        df = stats.get_data_frames()[0]

        df["PPG"] = round(df["PTS"] / df["GP"], 1)
        df["RPG"] = round(df["REB"] / df["GP"], 1)
        df["APG"] = round(df["AST"] / df["GP"], 1)

        df_selected = df[['SEASON_ID', f'{ x }']] 
        
        stats = LeagueDashPlayerStats(season=season, measure_type_detailed_defense='Advanced')
        df = stats.get_data_frames()[0]

        df_player = df[df['PLAYER_ID'] == player_id]
        df_selected[f'{ y }'] = df_player[f'{ y }'].values[0] ## .values é necessario para alinhamento de indices
        
        player_season_series = df_selected[(df_selected['SEASON_ID'] == season)].iloc[0]

    elif x in advanced_stats and y in basic_stats:
        print('4')
        stats = LeagueDashPlayerStats(season=season, measure_type_detailed_defense='Advanced')
        df = stats.get_data_frames()[0] ##LeagueDashPlayerStats Advanced na regular season (0)

        df_player = df[df['PLAYER_ID'] == player_id]
        df_selected = df_player[[f'{ x }']]

        stats = playercareerstats.PlayerCareerStats(player_id=player_id)
        df = stats.get_data_frames()[0] 

        df["PPG"] = round(df["PTS"] / df["GP"], 1)
        df["RPG"] = round(df["REB"] / df["GP"], 1)
        df["APG"] = round(df["AST"] / df["GP"], 1)

        df_player = df[['SEASON_ID', f'{ y }']]
        
        df_selected[f'{ y }'] = df_player[(df_player['SEASON_ID'] == season)][f'{y}'].values[0] ## [condicional] [valor] 
        df_selected['SEASON_ID'] = season
        print(df_selected)

        player_season_series = df_selected.iloc[0]

    return player_season_series


def main():

    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        team = input("BUILD YOUR NBA SCATTER GRAPH\n\nEnter the team's name: ")

        time.sleep(0.6)
        print("Pesquisando time...")
        team = search_team(team)
        if team is None:
            print('Please submit a valid team')
            time.sleep(1)
            continue
        break
    
    while True:
        season = input("Enter the season (Example: 2025-26, 2014-15...): ")
        time.sleep(0.6)
        print("Resgatando jogadores...")
        df_players = get_players_teams(team['id'], season)
        if df_players is None:
            print('Please submit a valid season')
            continue
        break

    while True:
   
        print(
            "------- BASIC STATS -------\n"
            "PLAYER_AGE  GP  GS  MIN  FGM\n"
            "FGA  FG_PCT  FG3M  FG3A  FG3_PCT\n"
            "FTM  FTA  FT_PCT  OREB  DREB\n"
            "REB  AST  STL  BLK  TOV\n"
            "PF  PTS  PPG  RPG  APG\n\n"

            "------- ADVANCED STATS -------\n"
            "AGE  W  L  W_PCT\n"
            "E_OFF_RATING  OFF_RATING  sp_work_OFF_RATING  E_DEF_RATING\n"
            "DEF_RATING  sp_work_DEF_RATING  E_NET_RATING  NET_RATING  sp_work_NET_RATING\n"
            "AST_PCT  AST_TO  AST_RATIO  OREB_PCT  DREB_PCT\n"
            "REB_PCT  TM_TOV_PCT  E_TOV_PCT  EFG_PCT  TS_PCT\n"
            "USG_PCT  E_USG_PCT  E_PACE  PACE  PACE_PER40\n"
            "sp_work_PACE  PIE  POSS  FGM_PG  FGA_PG\n"
            "GP_RANK  W_RANK  L_RANK  W_PCT_RANK  MIN_RANK\n"
            "E_OFF_RATING_RANK  OFF_RATING_RANK  sp_work_OFF_RATING_RANK  E_DEF_RATING_RANK  DEF_RATING_RANK\n"
            "sp_work_DEF_RATING_RANK  E_NET_RATING_RANK  NET_RATING_RANK  sp_work_NET_RATING_RANK  AST_PCT_RANK\n"
            "AST_TO_RANK  AST_RATIO_RANK  OREB_PCT_RANK  DREB_PCT_RANK  REB_PCT_RANK\n"
            "TM_TOV_PCT_RANK  E_TOV_PCT_RANK  EFG_PCT_RANK  TS_PCT_RANK  USG_PCT_RANK\n"
            "E_USG_PCT_RANK  E_PACE_RANK  PACE_RANK  sp_work_PACE_RANK  PIE_RANK\n"
            "FGM_RANK  FGA_RANK  FGM_PG_RANK  FGA_PG_RANK  FG_PCT_RANK  TEAM_COUNT\n\n"
        )
        x = input("Type in the X factor: ")
        y = input("Type in the Y factor: ")
        break

    results = []
    
    for index, row in df_players.iterrows():
        try:
            print("Resgatando estatisticas...")
            time.sleep(0.6)
            df = get_stats_player(row['PLAYER_ID'], season, x, y)
            results.append({
                'PLAYER': row['PLAYER'],
                'POSITION': row['POSITION'],
                f'{ x }': df[f'{ x }'], ##series de linha ---> value (df.iloc[0][PPG])
                f'{ y }': df[f'{ y }'],
            })
         
        except Exception as e:
            print(f"Error retrieving data of {row['PLAYER']}: {e}")

    df_players_stats = pd.DataFrame(results) ##Sorted Dataframe
    df_players_stats['%'] = round(df_players_stats[f'{ x }'] / df_players_stats[f'{ y }'], 1)
    df_players_stats = df_players_stats.sort_values('%', ascending=False)
    graf = df_players_stats.plot(x=f'{ x }', y=f'{ y }', kind='scatter') ##plotagem do grafico usando MatPlotLib

    top5 = df_players_stats.head(5).index ## top5 = [9, 4, 5, 1, 2]
    text = []

    for index, row in df_players_stats.iterrows():
        label = row['PLAYER'] ## anota o nome em todos pontos
        if index in top5:
            label += f"\n{row['%']}" ## anota porcentagem no top 5
        text.append(graf.annotate(label, (row[f'{x}'], row[f'{y}']), fontsize=7, alpha=0.85))

    adjust_text(text, arrowprops=dict(arrowstyle='->', color='gray', lw=0.5)) ##Adjust_text, arrows 
        
    print(df_players_stats)
    plt.show()


if __name__ == "__main__":
    main()