import json

from fangyu_profit_define import Record
class filereader:
    def readfile(self):
        pass


class jan_file(filereader):
    def __init__(self,path):
        self.path = path

    def read_data(self):
        with open(self.path,'r',encoding='utf-8') as f:
            record_list = []
            for line in f.readlines():
                line = line.strip()
                if not line:
                    continue
                data_list = line.split(',')
                record = Record(data_list[0],data_list[1],int(data_list[2]),data_list[3])
                record_list.append(record)
        return record_list

class feb_file(filereader):
    def __init__(self,path):
        self.path = path

    def read_data(self):
        with open(self.path,'r',encoding='utf-8') as t:
            record_list = []
            for line in t.readlines():
                if not line:
                    continue
                text = json.loads(line)
                record = Record(text['date'],text['order_id'],text['money'],text['province'])
                record_list.append(record)
        return record_list









