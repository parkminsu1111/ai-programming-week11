import pandas as pd


#################
#################
def 정제(df):
	정제_df = df.copy()

	# 점수가 비어 있는 행을 삭제한다.
	정제_df = 정제_df.dropna(subset=["점수"])
	print(len(정제_df))

	# 모든 열이 완전히 같은 중복 행을 삭제한다.
	정제_df = 정제_df.drop_duplicates()
	print(len(정제_df))

	# 반과 과목의 앞뒤 공백을 제거한다.
	정제_df["반"] = 정제_df["반"].str.strip()
	정제_df["과목"] = 정제_df["과목"].str.strip()
	print(len(정제_df))

	# 점수가 0 이상 100 이하인 행만 남긴다.
	정제_df = 정제_df[정제_df["점수"].between(0, 100)].copy()
	정제_df["점수"] = 정제_df["점수"].astype(int)
	print(len(정제_df))

	return 정제_df

import pandas as pd
df = pd.read_csv("scores_2026.csv")
df = 정제(df)
정제_df = df
print(sorted(df["반"].unique()))      # ['1반', '2반']       ← 세 개에서 두 개로
print(sorted(df["과목"].unique()))     # ['수학','영어','프로그래밍'] ← 네 개에서 세 개로

# 시작        114
# 빈 칸 제거  108      ← 114 - 108 = 6    진단표의 「빈 칸」과 같은가?
# 중복 제거   104      ← 108 - 104 = 4    진단표의 「중복」과 같은가?
# 범위 밖 제거 100     ← 104 - 100 = 4    999 세 개 + 음수 하나






df = pd.read_csv("scores_2026.csv")
print(df.shape)                     # (114, 5)
print(df["점수"].isna().sum())      # 6      ← 빈 칸이 몇 개인가
print(df.duplicated().sum())        # 4      ← 완전히 같은 행이 몇 개인가
print(df["반"].unique())            # ['2반' '1반' '1반 ']      ← 세 개?
print(df["과목"].unique())          # ['수학' '프로그래밍' '영어' '프로그래밍 ']
print(df["점수"].describe())        # max 999.0  min -5.0   ← 점수인데?df = pd.read_csv("scores_2026_cp949.csv")

# 과목이 수학인 행만 남긴다.
수학_df = 정제_df[정제_df["과목"] == "수학"]
print(len(수학_df))

# 반별 점수 평균을 계산한다.
반별_평균 = 정제_df.groupby("반")["점수"].mean()
print(반별_평균)

# 과목과 반별 점수 평균을 계산한다.
과목_반별_평균 = 정제_df.groupby(["과목", "반"])["점수"].mean()
print(과목_반별_평균)

# 반별 점수 개수, 평균, 중앙값, 최댓값을 표로 계산한다.
반별_통계 = 정제_df.groupby("반")["점수"].agg(
	["count", "mean", "median", "max"]
).round(2)
반별_통계.columns = ["개수", "평균", "중앙값", "최댓값"]
print(반별_통계)

