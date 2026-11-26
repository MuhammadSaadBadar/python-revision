class StandardScaler:
    def __init__(self):
        self._mean = None
        self._std = None
        self._fitted = None

    def fit(self,X):
        self._mean = sum(X)  /len(X)
        variance = sum((x - self._mean) ** 2 for x in X) / len(X)
        self._std = variance ** 0.5
        self._fitted =True
        return self

    def transform(self , X):
        if not self._fitted:
            raise RuntimeError("Call fit() before transform()")
        return [(x - self._mean) / self._std for x in X]

    def fit_transform(self, X):
        return self.fit(X).transform(X)


scaler =StandardScaler()
print(scaler.fit_transform([1,2,3,4,5]))
