import pandas as pd
import glob
import os

# 이 스크립트 파일의 실제 경로를 얻어옴
script_dir = os.path.dirname(os.path.realpath(__file__))
# 프로젝트 루트 경로는 이 스크립트 폴더의 부모 폴더임
project_root = os.path.dirname(script_dir)
# 루트를 기준으로 데이터 폴더의 절대 경로를 생성
data_dir = os.path.join(project_root, 'data')

# 데이터 폴더 내의 모든 csv 파일을 대상으로 함
csv_files = glob.glob(os.path.join(data_dir, "*.csv"))
print(f"Found files: {csv_files}")

df = pd.DataFrame()

for file_path in csv_files:
    df_temp = pd.read_csv(file_path)
    df_temp.dropna(inplace=True)
    df = pd.concat([df, df_temp], ignore_index=True)

df.info()
print(df.head())

output_path = os.path.join(data_dir, 'NCS_Data_Concatenated.csv')
df.to_csv(output_path, index=False)
