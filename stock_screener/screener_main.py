from screeners.undervalued import screen_undervalued
import csv
import logging
from datetime import date
import pandas as pd
import sqlite3 as sql

from config import PEER_BENCHMARKS, SCREENER_RESULTS

# Connect to data source
current_year = date.today().year
current_month = date.today().month

def connect_to_benchmarks(year, month):
    sql_conn = sql.connect(PEER_BENCHMARKS / f"peer_benchmarks_{year}_{month}.db")
    sql_cur = sql_conn.cursor()

    return sql_conn, sql_cur,

conn, cur = connect_to_benchmarks(year=current_year, month=current_month)

sector_or_ind = input("Select sector or industry: ").lower()
query_results = None
target = None
while query_results is None and target is None:
    if sector_or_ind == "sector":
        sectors_query = pd.read_sql_query("SELECT Sector FROM sector", conn)
        sectors_list = sectors_query['Sector'].tolist()
        print_sectors = [print(s) for s in sectors_list]
        target = input("Please choose from one of the sectors above: ").title()
        ratios_query = f'SELECT * FROM {sector_or_ind} WHERE Sector == "{target}";'
        query_results = pd.read_sql_query(ratios_query, conn)

    elif sector_or_ind == "industry":
        industries_query = pd.read_sql_query("SELECT Industry FROM industry", conn)
        industries_list = industries_query['Industry'].tolist()
        print_industries = [print(i) for i in industries_list]
        target = input("Please choose from one of the industries above: ").title()
        ratios_query = f'SELECT * FROM {sector_or_ind} WHERE Industry == "{target}";'
        query_results = pd.read_sql_query(ratios_query, conn)

    else:
        query_results = None
        target = None
        print("Please try again and type 'sector' or 'industry'")


def get_names(ticker):
    # Use for retrieving company names from results
    name = (ticker.get('shortName') or
            ticker.get('longName') or
            ticker.get('displayName'))
    return name

screener_results = screen_undervalued(df_data=query_results, si=sector_or_ind, target_group=target, names=get_names)

if not screener_results:
    logging.warning(f"No screener results for {target}")

path = f"{SCREENER_RESULTS}/{target}_{current_year}_{current_month}.csv"

with open(path, "w", newline='') as csvfile:
    csvwriter = csv.writer(csvfile)
    csvwriter.writerow(['Name', 'Symbol'])
    csvwriter.writerows(screener_results.items())

conn.close()
