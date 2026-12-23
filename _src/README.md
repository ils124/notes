# 피부 논문 노트 — 원본 (_src)

notes.mymeclinic.com 을 만드는 원본이에요. 밑줄(_)로 시작하는 폴더라 사이트에는 보이지 않아요.

## 파일
- `notes_data.py` — 논문 노트(블로그 논문 글) 내용. `EXTRA[slug]['src']`는 블로그 그림 폴더(없으면 `figs/` 저장본 사용)
- `videos_data.py` — 영상 노트(닥터마이미 유튜브) 내용, `caps` = 영상 캡처
- `boards.py` — 홈페이지 시술 페이지(bo_table)별로 아래쪽 상자에 붙일 노트 목록 → `boards.json`
- `gen.py` — 위 내용으로 사이트(build/)를 만드는 프로그램. `CNT_JS` = 방문·버튼 세기(12/23, 결과는 오너 페이지 「AI 검색」 탭)
- `preview.html` — 처음 만든 미리보기(일부 본문을 여기서 읽음)
- `style.css`, `mark_*.png` — 디자인
- `caps/` — 영상 캡처(원장 얼굴이 어색한 장면은 쓰지 않기)
- `figs/` — 블로그 그림 저장본(사진2·사진3)

## 새 노트 올리는 순서
1. `notes_data.py` 또는 `videos_data.py`에 노트 추가, 관련 시술 페이지가 있으면 `boards.py`에 slug 추가
2. `python3 gen.py` → `build/` 생성
3. 저장소 루트를 `build/` 내용으로 바꾸되 `.git`, `_src`는 그대로 두고, 원본은 `_src/`에 다시 복사 → commit, push
   - `deploy.sh` 가 이 과정을 한 번에 해요: `bash _src/deploy.sh /path/to/notes-repo`
4. 1~2분 뒤 사이트 반영, 홈페이지 시술 페이지 상자는 6시간 안에 반영

## 질문 쓰는 규칙 (2026-12-24 원장님)
- 자주 묻는 질문(faq·qa)에는 항상 시술 이름을 넣기: 「많이 아파요?」(X) → 「리쥬란은 많이 아파요?」(O)
- 새 영상 노트는 질문 10개 이상, 근거는 그 영상·논문·병원 안내에서 확인된 것만
- 「선릉역에서 ○○」 질문은 시술마다 한 노트에 하나만 (loc_qa.py), 노트 제목에는 넣지 않기
