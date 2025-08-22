import pandas as pd
from gensim.models import Word2Vec
import os

# 이 스크립트 파일의 실제 경로를 얻어옴
script_dir = os.path.dirname(os.path.realpath(__file__))
# 프로젝트 루트 경로는 이 스크립트 폴더의 부모 폴더임
project_root = os.path.dirname(script_dir)

# 경로 설정
data_dir = os.path.join(project_root, 'data')
models_dir = os.path.join(project_root, 'models')
os.makedirs(models_dir, exist_ok=True) # models 폴더 없으면 생성

input_path = os.path.join(data_dir, 'sample_preprocessed_data.csv')
df_review = pd.read_csv(input_path)
df_review.info()

reviews = list(df_review['reviews'])
print(df_review.iloc[0,0], reviews[0])

tokens = []
for sentence in reviews:
    token = sentence.split()
    tokens.append(token)
print(tokens[0:2])

embedding_model = Word2Vec(tokens, vector_size=100, window=4,
                           min_count=15, workers=4, epochs=100, sg=1)

model_path = os.path.join(models_dir, 'word2vec_music_review.model')
embedding_model.save(model_path)

print(list(embedding_model.wv.index_to_key))
print(len(embedding_model.wv.index_to_key))