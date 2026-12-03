# BASEBALL 365 V1
KBO · MLB 개인 야구 포털. 정적 웹사이트 + GitHub Actions. Node/npm 설치 없이 배포 가능.

## GitHub Pages 배포
1. GitHub에 새 저장소를 만들고 ZIP을 풀어 프로젝트 내부 파일 및 폴더를 저장소 루트에 업로드합니다. `.github` 숨김 폴더를 반드시 포함합니다. GitHub 웹 업로드에서 숨김 폴더가 누락되면 Git 또는 GitHub Desktop을 사용하세요.
2. 기본 브랜치는 `main`으로 설정합니다.
3. Settings → Pages → Build and deployment → Source를 GitHub Actions로 선택합니다.
4. Actions → Deploy Baseball 365 → Run workflow를 실행합니다. 첫 배포가 성공하면 Pages에 표시된 주소로 접속합니다.
5. Actions → Refresh baseball headlines → Run workflow를 실행합니다. 수집에 성공하면 뉴스 파일이 저장되고 배포 작업이 이어집니다. 정기 실행은 2시간마다 설정되어 있으며 GitHub의 실행 지연 및 제한이 적용됩니다.

## Colab에서 미리 확인
ZIP을 업로드하고 압축을 푼 다음 프로젝트 폴더에서 `python -m http.server 8000`으로 로컬 HTTP 서버를 실행할 수 있습니다. Colab은 직접적인 로컬 브라우저 접근이 되지 않으므로 포트 프록시를 이용해야 합니다. GitHub Pages 배포에는 Colab이 필요하지 않습니다.

## 범위 및 한계
- MLB: 공개 조회 API로 경기·순위·팀·선수 기록을 요청합니다. 외부 서버, CORS 및 데이터 이용조건의 영향을 받습니다.
- KBO: 구단 기본 정보 및 공식 기록 링크. 자동 기록 수집은 미연결입니다.
- 뉴스: RSS 기사 제목과 원문 링크만 수집하도록 설계했습니다. 최초 수집 전에는 데이터가 비어 있습니다. RSS 제공 및 이용조건을 확인하세요.
- 루머: 이적 관련 보도 후보를 구분해 표시합니다. 커뮤니티 인사이더 적중 이력/신뢰도 DB는 미구축입니다.
- 사진: Wikimedia Commons 라이선스 메타데이터가 확인되는 관련 검색 사진만 표시합니다. 사건 당일 사진과 정확한 인물 일치가 보장되지 않으며, 개별 사진의 출처·라이선스·내용을 확인해야 합니다.
- WHAT IF: 사용자 입력 변화율에 따른 산술 계산만 제공합니다. 검증된 리그 변환 모델이 아닙니다.
- 외부 API 및 RSS 연결, 실제 배포는 이 환경에서 종단간 검증하지 못했습니다. JavaScript/Python 구문 검사를 통과했습니다.
- 공개 배포 전에 제공처의 콘텐츠/데이터/사진 사용조건을 검토하세요.
