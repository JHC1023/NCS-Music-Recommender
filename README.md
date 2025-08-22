# 🎵 RE:PLAY - NCS Music Recommender
> **NLP-based Music Recommendation System using YouTube Comments**

<div align="center">

![Python](https://img.shields.io/badge/python-v3.9+-blue.svg)
![PyQt5](https://img.shields.io/badge/PyQt5-5.15+-green.svg)
![Selenium](https://img.shields.io/badge/Selenium-4.0+-yellowgreen.svg)
![NLP](https://img.shields.io/badge/NLP-Gensim_&_Scikit--learn-orange.svg)
![License](https://img.shields.io/badge/license-MIT-yellow.svg)

</div>

---

## 📌 개요 (Overview)

**RE:PLAY**는 YouTube NCS(NoCopyrightSounds) 채널의 음악 댓글 데이터를 자연어 처리(NLP) 기술로 분석하여, 사용자의 키워드나 분위기에 맞는 음악을 추천하고 재생해주는 PyQt 기반의 데스크톱 뮤직 플레이어입니다. 사용자가 원하는 분위기나 용도에 맞는 BGM을 손쉽게 찾을 수 있도록 돕는 것을 목표로 합니다.

### ✨ 주요 기능 (Key Features)

<div align="center">
<table>
<tr>
<td width="50%">

#### 🎶 **지능형 음악 추천**
- TF-IDF & Word2Vec 기반 키워드 추천
- 음악 제목 직접 검색 및 자동완성
- '잔잔한', '에너지' 등 분위기 키워드 검색

</td>
<td width="50%">

#### ⏯️ **플레이어 기능**
- VLC 연동 실시간 YouTube 음악 스트리밍
- 재생/일시정지, 이전/다음곡, 반복/랜덤 재생
- 재생목록 관리 (추가, 삭제, 자동 저장/불러오기)

</td>
</tr>
</table>
</div>

---

## 📁 프로젝트 구조 (Project Structure)

```
NCS-Music-Recommender/
│
├── .gitignore
├── main.py                 # 애플리케이션 실행 파일
├── requirements.txt        # 의존성 패키지 목록
├── stopwords-ko.txt        # 한국어 불용어 사전
│
├── scripts/                # 데이터 처리 및 모델 학습 스크립트
│   ├── crawler.py
│   ├── 1_crawl_reviews.py
│   ├── 2_translate_reviews.py
│   ├── 3_concat_data.py
│   ├── 4_preprocess_text.py
│   ├── 5_build_tfidf.py
│   ├── 6_train_word2vec.py
│   └── fetch_playlist_data.py
│
├── ui/                       # UI 관련 파일 (.ui, .qrc, 리소스)
│   ├── replay.ui
│   ├── replay.qrc
│   ├── replay_rc.py
│   └── img/
│
├── data/                     # (생성됨) 크롤링 및 전처리 데이터
└── models/                   # (생성됨) 학습된 NLP 모델
```

---

## 🚀 설치 및 실행 (Quick Start)

### 사전 요구사항 (Prerequisites)
- **Python**: 3.9 이상
- **VLC Player**: 시스템에 설치 필요 ([다운로드](https://www.videolan.org/))
  - **중요**: 설치된 Python의 아키텍처(32/64bit)와 VLC Player의 아키텍처를 일치시켜야 합니다.
- **Java**: KoNLPy 사용을 위해 JDK 설치 필요 ([설치 가이드](https://konlpy.org/ko/latest/install/))

### 설치 (Installation)

#### 1️⃣ 저장소 복제
```bash
git clone https://github.com/JHC1023/NCS-Music-Recommender.git
cd NCS-Music-Recommender
```

#### 2️⃣ 가상환경 생성 및 활성화
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

#### 3️⃣ 필수 패키지 설치
```bash
pip install -r requirements.txt
```

### 데이터 및 모델 생성
애플리케이션을 실행하기 전에, 음악 추천에 필요한 데이터와 모델을 생성해야 합니다.

```bash
# scripts 폴더의 스크립트를 1번부터 6번까지 순서대로 실행합니다.
python scripts/1_crawl_reviews.py
python scripts/2_translate_reviews.py
# ...이하 생략...
```
**⚠️ 주의:** 현재 스크립트들은 이전 스크립트의 출력 파일 이름과 다음 스크립트의 입력 파일 이름이 다르게 하드코딩되어 있을 수 있습니다. 실행 전, 각 스크립트의 입출력 파일 경로를 확인하고 일치시켜야 합니다.

---

## 💻 사용 방법 (Usage)

### 프로그램 실행
모든 데이터와 모델이 준비되었다면, 메인 애플리케이션을 실행합니다.
```bash
python main.py
```

### 주요 기능 사용법
1.  **음악 검색**: 상단 검색창에 원하는 음악의 제목이나 분위기 키워드(예: `신나는`, `몽환적인`)를 입력하고 Enter 키를 누릅니다.
2.  **추천 목록**: 검색 결과가 왼쪽 목록에 나타납니다.
3.  **재생 및 목록 추가**: 추천 목록의 노래를 더블클릭하면 바로 재생되며, 오른쪽 플레이리스트에 자동으로 추가됩니다.
4.  **플레이리스트**: 재생목록의 노래를 더블클릭하여 재생할 수 있으며, 우클릭으로 삭제할 수 있습니다. 프로그램 종료 시 현재 재생목록은 자동으로 저장됩니다.

---

## 📜 라이선스 (License)

This project is licensed under the MIT License.

---

## 👥 팀 구성

| 이름 | 역할 | 담당 업무 |
|:---:|:---:|:---:|
| **김경민** | 팀장 | • 데이터 수집 및 웹 크롤링<br>• 전반적인 시스템 코드 구현 |
| **김현빈** | 팀원 | • 데이터 수집 및 웹 크롤링<br>• UI 인터페이스 및 결과 시각화 |
| **조해찬** | 팀원 | • 데이터 수집 및 웹 크롤링<br>• 발표 자료 기획 및 시각 구성 |

---

## 🙏 감사의 말 (Acknowledgments)
- [NCS(NoCopyrightSounds)](https://www.youtube.com/c/NoCopyrightSounds) for the music.
- [KoNLPy](https://konlpy.org/ko/latest/) for the Korean NLP toolkit.
- All the open-source libraries that made this project possible.
