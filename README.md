# 로또 6/45 자동 업데이트 PWA

GitHub Pages와 GitHub Actions를 이용해 매주 토요일 추첨 번호를 자동으로 수집하고 모든 기기에 반영하는 개인용 PWA입니다.

## 설치 및 자동화 설정 방법 (3단계)

1. **GitHub 저장소 생성 및 업로드**
   - GitHub에서 새 저장소(Public 권장)를 만들고 이 폴더의 모든 파일(`.github` 폴더 포함)을 업로드합니다.
2. **GitHub Pages 켜기**
   - 저장소 `Settings > Pages`에서 Source를 `Deploy from a branch`, Branch를 `main` / `/ (root)`로 설정하고 Save를 누릅니다.
3. **최초 1회 전체 데이터 수집 실행**
   - 저장소 상단 `Actions` 탭 > 왼쪽 `Update Lotto Data` 클릭 > **Run workflow** 버튼을 누릅니다.
   - 약 1~2분 뒤 1회차부터 최신 회차까지의 데이터가 `lotto-data.json`에 자동으로 채워지며, 이후 매주 토요일 밤(21:15 KST)마다 자동 실행됩니다.
