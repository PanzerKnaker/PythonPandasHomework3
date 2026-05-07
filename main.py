import pandas as pd
import numpy as np
from functools import reduce

def Task1():
    datavisitlog = pd.read_csv('visit_log.csv', sep=';')

    russcond = datavisitlog['region'].str.contains('Russia', case = False)
    # Условия для классификации
    conditions = [
        datavisitlog['traffic_source'].isin(['yandex', 'google']),  # organic
        datavisitlog['traffic_source'].isin(['paid', 'email']) & russcond,  # ad
        datavisitlog['traffic_source'].isin(['paid', 'email']) & ~russcond  # other
    ]

    choices = ['organic', 'ad', 'other']
    datavisitlog['source_type'] = np.select(conditions, choices, default=datavisitlog['traffic_source'])
    print(datavisitlog.head(10))

def Task2():
    dataurl = pd.read_csv('URLs.txt', header=None, names=['url'])
    pattern = r'/\d{8}-'
    news_pages = dataurl[dataurl['url'].str.contains(pattern, na=False, regex=True)]
    print(news_pages)

def Task3():
    dataraiting = pd.read_csv('ml-latest-small/ratings.csv')
    userstats = dataraiting.groupby('userId').agg(
        count=('rating', 'size'),
        min_ts=('timestamp', 'min'),
        max_ts=('timestamp', 'max')
    ).reset_index()

    users100 = userstats[userstats['count'] > 100].copy()
    users100['lifetime'] = users100['max_ts'] - users100['min_ts']
    print(users100)

def Task4():
    rzd = pd.DataFrame(
        {
            'client_id': [111, 112, 113, 114, 115],
            'rzd_revenue': [1093, 2810, 10283, 5774, 981]
        })

    auto = pd.DataFrame(
        {
            'client_id': [113, 114, 115, 116, 117],
            'auto_revenue': [57483, 83, 912, 4834, 98]
        })

    air = pd.DataFrame(
        {
            'client_id': [115, 116, 117, 118],
            'air_revenue': [81, 4, 13, 173]
        })

    client_base = pd.DataFrame(
        {
            'client_id': [111, 112, 113, 114, 115, 116, 117, 118],
            'address': ['Комсомольская 4', 'Энтузиастов 8а', 'Левобережная 1а', 'Мира 14', 'ЗЖБИиДК 1', 'Строителей 18',
                        'Панфиловская 33', 'Мастеркова 4']
        })

    # Последовательное внешнее объединение
    dataunite = [rzd, auto, air]
    revenuetable = reduce(lambda left, right: pd.merge(left, right, on='client_id', how='outer'), dataunite)
    revenuetable = revenuetable.fillna(0)
    #Таблица с указанием адреса клиента
    clientrevenue = pd.merge(revenuetable, client_base, on='client_id', how='left')

    print("Таблица без адреса:")
    print(revenuetable)
    print("\nТаблица с адресом:")
    print(clientrevenue)

while True:
    UserInput = int(input("Введите номер задания: \n"))
    match UserInput:
        case 1:
            Task1()
        case 2:
            Task2()
        case 3:
            Task3()
        case 4:
            Task4()
