import unicodedata

from src.core.job.mapper import Mapper


class WordCountMapper(Mapper):
    def map(self, record, emit):
        for token in str(record).split():
            emit(token.lower(), 1)


class AdvancedWordCountMapper(WordCountMapper):
    def _clean_word(self, token):
        return "".join(character for character in token if character.isalpha())

    def map(self, record, emit):
        for token in str(record).split():
            word = self._clean_word(token)
            if word:
                emit(word.lower(), 1)

class WordCountMapper_5Characters(AdvancedWordCountMapper): #приймає слова довжиною більше 5 символів
    def map(self, record, emit):
        for token in str(record).split():
            word = self._clean_word(token)
            if word and len(word) > 5:
                emit(word.lower(), 1)


class VowelRatioMapper(Mapper):
    VOWELS = set("aeiouаеёиоуыэюяєії")

    def map(self, record, emit):
        for token in str(record).split():
            letters = [character.lower() for character in token if character.isalpha()]
            if not letters:
                continue

            total_letters = len(letters)
            vowel_count = sum(character in self.VOWELS for character in letters)
            vowel_percentage = vowel_count * 100 / total_letters
            consonant_percentage = 100 - vowel_percentage
            emit(total_letters, (vowel_percentage, consonant_percentage))


