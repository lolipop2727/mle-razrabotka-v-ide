import pandas as pd

class DataFrameReporter:
    def __init__(self, float_format='0.05f', percent_format='0.02%', include_all=False):
        self.float_format = float_format
        self.percent_format = percent_format
        self.include_all = include_all

    # добавьте в класс метод show_report
    def show_report(self, df, title=None):
        self.title=title
        info = f"""Количество столбцов: {df.shape[1]}
Количество строк: {df.shape[0]}
Количество дубликатов: {df.duplicated().sum()}
Доля дубликатов: {format(df.duplicated().sum() / df.shape[0], self.percent_format)}"""
        if self.title is None:
            print(info)
        else:
            print(self.title + '\n' + info)
 
reporter = DataFrameReporter()

import pandas as pd

data = pd.read_csv('data\\payments.csv')

# вызовите метод show_report для reporter, передав в него датафрейм
reporter.show_report(data)