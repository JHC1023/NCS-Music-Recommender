import pickle
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from scipy.io import mmwrite, mmread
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
df_reviews = pd.read_csv(input_path)
df_reviews.dropna(inplace=True)
df_reviews.info()

tfidf = TfidfVectorizer(sublinear_tf=True)
tfidf_matrix = tfidf.fit_transform(df_reviews['reviews'])
print(tfidf_matrix.shape)
print(tfidf_matrix[0])

# 모델 저장
pickle_path = os.path.join(models_dir, 'tfidf.pickle')
with open(pickle_path, 'wb') as f:
    pickle.dump(tfidf, f)

mtx_path = os.path.join(models_dir, 'tfidf_music_review.mtx')
mmwrite(mtx_path, tfidf_matrix)