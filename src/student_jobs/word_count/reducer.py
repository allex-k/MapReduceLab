from src.core.job.reducer import Reducer


class WordCountReducer(Reducer):
    def reduce(self, key, values, emit):
        emit(key, sum(values))

class AverageValueReducer(Reducer):
    def reduce(self, key, values, emit):
        #print(f'key: {key}, values: {values}')
        vowelPercentages = list(map(lambda x: x[0], values))
        consonantPercentages = list(map(lambda x: x[1], values))
        emit(key, (sum(vowelPercentages) / len(vowelPercentages), sum(consonantPercentages) / len(consonantPercentages)))