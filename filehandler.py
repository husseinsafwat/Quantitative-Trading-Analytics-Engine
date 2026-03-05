import csv 
import numpy as np 
import matplotlib.pyplot as plt 
def load_market_data(filepath) : 
  try : 
    with open(filepath , mode = 'r' ) as file : 
      reader = csv.DictReader(file)
      attributes = {key : [] for key in reader.fieldnames}
      for row in reader : 
        for key , value in row.items() : 
          attributes[key].append(value)
  except FileNotFoundError as error : 
    raise(error)
  return attributes


def export_trade_log(file_path, logs) : 
  try : 
    with open(file_path , mode = 'w') as file: 
      writer = csv.DictWriter(file , fieldnames=logs[0].keys())
      writer.writeheader()
      writer.writerows(logs)
  except : 
    raise('there is an erorr ')