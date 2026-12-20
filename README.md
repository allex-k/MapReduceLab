MapReduce Python Simulator

Quickstart
- Create venv and install requirements if needed.
- Run a sample job after scaffolding is complete:
  - python -m src.cli.main run --workers 4 --input data/input --output data/output/wordcount --job student_jobs.word_count.mapper:WordCountMapper,student_jobs.word_count.reducer:WordCountReducer --reducers 4

Підрахунок слів з очищенням від розділових знаків (пунктуацію не рахувати як частину слова):
  AdvancedWordCountMapper

Підрахунок слів, довжина яких більша за 5 символів:
  WordCountMapper_5Characters

Підрахунок голосних і приголосних у словах. Для кожної довжини слова виведіть співвідношення середньої кількості приголосних до голосних. Наприклад: слова з 5 символів — 40% голосних, 60% приголосних:

  VowelRatioMapper
  AverageValueReducer

