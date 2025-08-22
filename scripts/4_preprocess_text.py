import pandas as pd
import re
from konlpy.tag import Okt
import os

# 이 스크립트 파일의 실제 경로를 얻어옴
script_dir = os.path.dirname(os.path.realpath(__file__))
# 프로젝트 루트 경로는 이 스크립트 폴더의 부모 폴더임
project_root = os.path.dirname(script_dir)

# 경로 설정
data_dir = os.path.join(project_root, 'data')
input_data_path = os.path.join(data_dir, 'NCS_translated_data_0_500.csv') # 원본 데이터 경로
result_data_path = os.path.join(data_dir, 'sample_preprocessed_data.csv') # 저장할 경로
stopwords_path = os.path.join(project_root, 'stopwords-ko.txt')

df_raw = pd.read_csv(input_data_path)
df_raw.info()
print(df_raw.head())
df = df_raw[['title', 'tr_reviews', 'id']]
df.columns = ['title', 'reviews', 'id']

df = df.dropna()
df.info()

with open(stopwords_path,  'r', encoding='utf-8') as f:
    stop_words = [line.strip() for line in f if line.strip()]

print(stop_words)

okt = Okt()
cleaned_sentences = []
for reviews in df['reviews']:
    reviews = re.sub('[^가-힣]', ' ', reviews)
    token_reviews = okt.pos(reviews,stem=True)
    # print(token_reviews)
    df_token = pd.DataFrame(token_reviews, columns=['word', 'class'])
    df_token = df_token[(df_token['class'] == 'Noun') |
                        (df_token['class'] == 'Adjective') |
                        (df_token['class'] == 'Verb')]

    print(df_token)
    words = []
    for word in df_token['word']:
        if 1 < len(word):
            if word not in stop_words:
                words.append(word)
    cleaned_sentence = ' '.join(words)
    cleaned_sentences.append(cleaned_sentence)

# df = df_raw
df['reviews'] = cleaned_sentences
df.dropna(inplace=True)
df.info()

df.to_csv(result_data_path, index=False)

df = pd.read_csv(result_data_path)
df.dropna(inplace=True)

df.to_csv(result_data_path, index=False)