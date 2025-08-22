import pickle
import subprocess
import json
import os

# 이 스크립트 파일의 실제 경로를 얻어옴
script_dir = os.path.dirname(os.path.realpath(__file__))
# 프로젝트 루트 경로는 이 스크립트 폴더의 부모 폴더임
project_root = os.path.dirname(script_dir)

# 경로 설정
data_dir = os.path.join(project_root, 'data')
os.makedirs(data_dir, exist_ok=True) # data 폴더 없으면 생성

# 유튜브 플레이리스트 주소
playlist_url = "https://www.youtube.com/playlist?list=PLteBrxdKu3I-mPYty6ZSWxrKTCcOGqIkv"

# yt-dlp로 JSON 데이터 추출
cmd = [
    "yt-dlp",
    "--flat-playlist",
    "-J",
    playlist_url
]
result = subprocess.run(cmd, stdout=subprocess.PIPE, text=True, encoding="utf-8")
data = json.loads(result.stdout)

songs = []
for entry in data.get("entries", []):
    title = entry.get("title")
    video_id = entry.get("id")
    if title and video_id:
        songs.append({"title": title, "id": video_id})

# 저장
output_path = os.path.join(data_dir, 'playlist.pkl')
with open(output_path, "wb") as f:
    pickle.dump(songs, f)

print("✅ 저장 완료! 총 곡 수:", len(songs))