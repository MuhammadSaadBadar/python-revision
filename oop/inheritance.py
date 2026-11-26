class Dataset:
    def __len__(self):
        raise NotImplementedError
    def __getiem__(self , idx):
        raise NotImplementedError

class ListDataset(Dataset):
    def __init__(self ,data):
        self.data =data
    def __len__(self):
        return len(self.data)
    def __getitem__(self , idx):
        return self.data[idx]     

ds = ListDataset([10,20,30])
print(len(ds) , ds[1])
