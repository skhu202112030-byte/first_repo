# Todo List Project

간단한 할 일 관리를 위한 Django 기반 웹 프로젝트입니다.  
사용자는 회원가입과 로그인 후 할 일을 생성하고, 상세 내용을 확인하고, 수정 및 삭제할 수 있습니다. 각 할 일에는 제목, 내용, 완료 여부, 이미지 업로드를 함께 저장할 수 있습니다.

## 주요 기능

- 회원가입, 로그인, 로그아웃
- 회원정보 수정 및 비밀번호 변경
- 회원 탈퇴
- 할 일 목록 조회
- 할 일 생성, 상세 조회, 수정, 삭제
- 할 일 이미지 업로드
- 완료 여부 체크

## 기술 스택

- Python
- Django 5.2.13
- SQLite3
- HTML Template
- CSS

## 프로젝트 구조

```text
first_repo/
├─ README.md
├─ todo_list_pjt/
│  ├─ manage.py
│  ├─ requirements.txt
│  ├─ accounts/          # 사용자 인증/회원관리 앱
│  ├─ todos/             # 할 일 관리 앱
│  ├─ templates/         # 공통 템플릿
│  ├─ static/            # 공통 정적 파일
│  └─ todo_list_pjt/     # 프로젝트 설정
└─ venv_one_to_four/     # 로컬 가상환경
```

## 데이터 모델

`Todo` 모델은 아래 정보를 저장합니다.

- `work`: 할 일 제목
- `content`: 상세 내용
- `is_completed`: 완료 여부
- `image`: 첨부 이미지
- `created_at`: 생성 시각
- `updated_at`: 수정 시각

또한 사용자 모델은 Django `AbstractUser`를 상속한 커스텀 유저 모델을 사용합니다.

## 실행 방법

1. 가상환경을 활성화합니다.
2. 패키지를 설치합니다.
3. 마이그레이션을 적용합니다.
4. 개발 서버를 실행합니다.

```powershell
cd todo_list_pjt
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

기존에 저장소의 `venv_one_to_four` 가상환경을 사용 중이라면 새 가상환경 대신 해당 환경을 활성화해서 실행해도 됩니다.

## 접속 경로

- 할 일 목록: `http://127.0.0.1:8000/todos/`
- 회원 기능: `http://127.0.0.1:8000/accounts/login/`
- 관리자 페이지: `http://127.0.0.1:8000/admin/`

현재 URL 설정상 기본 루트(`/`) 페이지는 별도로 연결되어 있지 않으므로 `/todos/`로 접속하면 됩니다.

## 앱 구성

### `accounts`

사용자 인증과 계정 관리를 담당합니다.

- 로그인
- 로그아웃
- 회원가입
- 회원정보 수정
- 비밀번호 변경
- 회원 탈퇴

### `todos`

할 일 CRUD 기능을 담당합니다.

- 목록 조회
- 생성
- 상세 조회
- 수정
- 삭제

## 참고 사항

- 개발용 설정 기준으로 `DEBUG = True`입니다.
- 데이터베이스는 `SQLite`를 사용합니다.
- 이미지 업로드를 위해 `MEDIA_URL`, `MEDIA_ROOT`가 설정되어 있습니다.
- 정적 파일은 `static/` 디렉터리에서 관리합니다.

## 개선해볼 만한 부분

- 비로그인 사용자의 할 일 접근 제한
- 사용자별 할 일 소유권 연결
- 루트 URL(`/`) 리다이렉트 추가
- 테스트 코드 보강
- 배포 환경용 설정 분리
