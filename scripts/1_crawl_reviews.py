import pandas as pd
from crawler import Crawler
import os

# 이 스크립트 파일의 실제 경로를 얻어옴
script_dir = os.path.dirname(os.path.realpath(__file__))
# 프로젝트 루트 경로는 이 스크립트 폴더의 부모 폴더임
project_root = os.path.dirname(script_dir)
# 루트를 기준으로 데이터 파일의 절대 경로를 생성
data_dir = os.path.join(project_root, 'data')
# data 폴더가 없으면 생성
os.makedirs(data_dir, exist_ok=True)

# start_index와 end_index 조절만 하면 됩니다.
start_index = 0
end_index = 500
crawler = Crawler()
crawler.start_driver()
titles, reviews, ids = crawler.musics(start_index=start_index, end_index=end_index)
crawler.quit_driver()
df = pd.DataFrame({'title':titles, 'reviews':reviews, 'id':ids})

df.info()
print(df.head())

output_path = os.path.join(data_dir, f'NCS_Crawling_{start_index}_{end_index if not None else "end"}.csv')
df.to_csv(output_path, index=False)